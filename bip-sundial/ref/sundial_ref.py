"""Sundial (P2SD) reference code: D40 hash-path and fallback validation, plus a small wallet helper.

This file follows the draft BIP in ../bip-sundial.md. It is a reference for readers and test vectors, not a
node or a wallet: it uses the Python standard library only, makes no attempt at constant-time code or key
erasure, and must only ever be used with test roots. Run it with `python3 -I sundial_ref.py` to replay the
worked example of the BIP's Overview.

What it covers:
  - the encodings (SH framing, Leaf40, Branch40, pcode, witness layouts, intent template, record commitment);
  - the chain steps with SHAKE256 at n_v = 40;
  - validation rules V1 to V8 for D40 hash-path inputs, and FV1 to FV3 for the F3 fallback leaf, taking the
    spend height and the commitments of the last 288 blocks as inputs (no block, UTXO or header handling);
  - the record carrier (annex TLV) and block ordinals;
  - reorganisations: the fixed spend window of a record and the mempool recheck after a disconnect (rules R1 to
    R3: validity at the inclusion height, on that block's own branch);
  - a wallet helper: QW1 root, backup encoding, derivation (with birth binding, rule RC0), address creation,
    record, release-window check (rule W2's tip window only), spend witnesses and F3 signatures.

Values marked "placeholder" (witness version, leaf versions, annex TLV type) are not assigned by any BIP.
"""

import hashlib

# --------------------------------------------------------------------------------------------- encodings

N_V = 40                      # value profile: chain values, keys and address secrets are 40 bytes
WITNESS_VERSION_D = 3         # placeholder witness version for P2SD (D40) outputs
LEAF_HASH = 0xC6              # placeholder leaf version of the hash-path leaf
CONTROL_HASH = 0xC7           # control byte of a hash-path spend
LEAF_FB = 0xC8                # placeholder leaf version of the F3 fallback leaf
CONTROL_FB = 0xC9             # control byte of a fallback spend (by analogy with 0xC7; proposal of the draft)
ANNEX_TAG = 0x50              # BIP-341 annex marker
RECORD_TLV_TYPE = 0x51        # placeholder annex TLV type of Sundial records

MAX_MONEY = 21_000_000 * 100_000_000


def SH(d, m, n):
    """The leading n bytes of SHAKE256(byte(len(d)) || d || m), d an ASCII domain string."""
    d = d.encode("ascii") if isinstance(d, str) else d
    assert len(d) < 256
    return hashlib.shake_256(bytes([len(d)]) + d + m).digest(n)


def le(x, n):
    return x.to_bytes(n, "little")


def be(x, n):
    return x.to_bytes(n, "big")


def compact_size(n):
    if n < 0xFD:
        return bytes([n])
    if n <= 0xFFFF:
        return b"\xfd" + le(n, 2)
    if n <= 0xFFFFFFFF:
        return b"\xfe" + le(n, 4)
    return b"\xff" + le(n, 8)


def read_compact_size(buf, off):
    """Returns (value, new offset); raises ValueError on truncation or non-minimal encoding."""
    if off >= len(buf):
        raise ValueError("truncated compact_size")
    lead = buf[off]
    if lead < 0xFD:
        return lead, off + 1
    width = {0xFD: 2, 0xFE: 4, 0xFF: 8}[lead]
    if off + 1 + width > len(buf):
        raise ValueError("truncated compact_size")
    value = int.from_bytes(buf[off + 1:off + 1 + width], "little")
    if value < {2: 0xFD, 4: 0x10000, 8: 0x100000000}[width]:
        raise ValueError("non-minimal compact_size")
    return value, off + 1 + width


def leaf40(version, script):
    return SH("SE2D/leaf", bytes([version]) + compact_size(len(script)) + script, 40)


def branch40(a, b):
    return SH("SE2D/branch", min(a, b) + max(a, b), 40)


def script_pubkey_d40(program):
    """OP_n <40-byte program>, n = the placeholder witness version."""
    assert len(program) == 40
    return bytes([0x50 + WITNESS_VERSION_D, 40]) + program


def program_of(script_pubkey):
    """The 40-byte program of a P2SD scriptPubKey, or None."""
    if len(script_pubkey) == 42 and script_pubkey[0] == 0x50 + WITNESS_VERSION_D and script_pubkey[1] == 40:
        return script_pubkey[2:]
    return None


# --------------------------------------------------------------------------------------------- parameters

P_VALUES = (6, 12, 36, 144)                                    # pcode bits 0-1
M_VALUES = (3, 6, 20, 50, 100)                                 # wait M_T of tier T, pcode bits 3-5
VALUE_CAPS = (80_000, 290_000, 13_800_000, 12_800_000_000, None)   # V_T in satoshis; None: no cap
RETENTION = 288                                                # oldest record a spend may point to
R_MAX = 262_144                                                # record bytes per block
MAX_RECORDS = R_MAX // 40                                      # 6,553 ordinals per block
MAX_MEMBERS = 64                                               # members per record
S_MAX = 1024                                                   # chain steps per input, worst case


def epochs_per_address(lam):
    """L: 1,023 epochs with Lambda = 1, 255 with Lambda = 4."""
    return 1023 if lam == 1 else 255


def pcode_encode(p, lam, tier):
    return P_VALUES.index(p) | ((1 if lam == 4 else 0) << 2) | (tier << 3)


def pcode_decode(pc):
    """(P, Lambda, tier, M_T) for a valid pcode, else None."""
    if not 0 <= pc < 256 or pc >> 6:
        return None
    tier = (pc >> 3) & 7
    if tier > 4:
        return None
    p = P_VALUES[pc & 3]
    lam = 4 if (pc >> 2) & 1 else 1
    m = M_VALUES[tier]
    if m > p - 3:
        return None
    return p, lam, tier, m


VALID_PCODES = [pc for pc in range(256) if pcode_decode(pc) is not None]     # 22 values


def wait_for_value(val):
    """M(val): the smallest M_T whose cap V_T holds val."""
    for tier, cap in enumerate(VALUE_CAPS):
        if cap is None or val <= cap:
            return M_VALUES[tier]
    raise AssertionError("unreachable")


def g_position(lam, i, j):
    """q(i, j) = Lambda i + j + 1."""
    return lam * i + j + 1


# --------------------------------------------------------------------------------------------- hash chains

def step(tag, x, sigma, pos):
    """Step_t(x, sigma, pos) = SH(t, x || sigma || be32(pos), 40): 66-byte input, one Keccak-f call."""
    return SH(tag, x + sigma + be(pos, 4), 40)


def f_forward(f_i, sigma, i, L):
    """From f_i, step forward at positions i .. L-1; returns f_L."""
    x = f_i
    for pos in range(i, L):
        x = step("SE2/f", x, sigma, pos)
    return x


def g_backward(g_q, sigma, q, stop):
    """From g_q, step backward at positions q .. stop+1; returns g_stop."""
    x = g_q
    for pos in range(q, stop, -1):
        x = step("SE2/g", x, sigma, pos)
    return x


def epoch_key(sigma, e, f_i, g_key):
    """kappa = SH("SE2/key", sigma || le24(e) || [f_i] || g_{q(i,0)}, 40); f_i is None for one chain."""
    return SH("SE2/key", sigma + le(e, 3) + (f_i if f_i is not None else b"") + g_key, 40)


def leaf_script(F, G, e0, pc):
    """S = [F] || G || le24(e_0) || pcode: 84 bytes with two chains, 44 with one."""
    return (F if F is not None else b"") + G + le(e0, 3) + bytes([pc])


# --------------------------------------------------------------------------------------------- intent and records

def outpoint(txid, vout):
    """op = txid (32 bytes, internal byte order) || le32(vout)."""
    assert len(txid) == 32
    return txid + le(vout, 4)


def split_annex(stack):
    """BIP-341 rule: with at least two elements and a last one starting with 0x50, that element is the annex."""
    if len(stack) >= 2 and len(stack[-1]) > 0 and stack[-1][0] == ANNEX_TAG:
        return stack[:-1], stack[-1]
    return stack, None


def intent_template(tx, spent, witnesses, ladder=None):
    """The template T. ladder = (j, u, s) in ladder mode, else None. Output u carries value[u] + j s."""
    t = le(tx["version"], 4) + le(tx["locktime"], 4)
    if ladder is None:
        t += b"\x00"
    else:
        j, u, s = ladder
        t += b"\x01" + bytes([u]) + le(s, 4)
    t += compact_size(len(tx["inputs"]))
    for k, txin in enumerate(tx["inputs"]):
        _, annex = split_annex(witnesses[k])
        t += outpoint(txin["txid"], txin["vout"]) + le(txin["sequence"], 4) + le(spent[k]["amount"], 8)
        t += compact_size(len(spent[k]["script_pubkey"])) + spent[k]["script_pubkey"]
        if annex is None:
            t += b"\x00"
        else:
            t += b"\x01" + hashlib.sha256(compact_size(len(annex)) + annex).digest()
    t += compact_size(len(tx["outputs"]))
    for u_idx, out in enumerate(tx["outputs"]):
        value = out["value"]
        if ladder is not None and u_idx == ladder[1]:
            value += ladder[0] * ladder[2]
        t += le(value, 8) + compact_size(len(out["script_pubkey"])) + out["script_pubkey"]
    return t


def intent(template):
    return SH("SE2/intent", template, 64)


def record_commitment(members, I):
    """c = SH("SE2/rec", byte(n) || [kappa || sigma || le24(e) || op] || I, 40); members in input order."""
    assert 1 <= len(members) <= MAX_MEMBERS
    body = bytes([len(members)])
    for kappa, sigma, e, op in members:
        assert len(kappa) == 40 and len(sigma) == 16 and len(op) == 36
        body += kappa + sigma + le(e, 3) + op
    return SH("SE2/rec", body + I, 40)


def encode_record_annex(commitments):
    """annex = 0x50 || TLV(type 0x51, value = the 40-byte commitments)."""
    assert commitments and all(len(c) == 40 for c in commitments)
    value = b"".join(commitments)
    return bytes([ANNEX_TAG]) + compact_size(RECORD_TLV_TYPE) + compact_size(len(value)) + value


def parse_record_annex(annex):
    """The commitments carried by one annex (possibly none). Raises ValueError if a record TLV does not parse."""
    if not annex or annex[0] != ANNEX_TAG:
        raise ValueError("not an annex")
    off, found = 1, []
    while off < len(annex):
        typ, off = read_compact_size(annex, off)
        length, off = read_compact_size(annex, off)
        if off + length > len(annex):
            raise ValueError("truncated TLV")
        value = annex[off:off + length]
        off += length
        if typ == RECORD_TLV_TYPE:
            if length == 0 or length % 40:
                raise ValueError("record TLV is not a nonempty list of 40-byte commitments")
            found += [value[k:k + 40] for k in range(0, length, 40)]
    return found


CARRIER_PREFIXES = (bytes([0x51, 32]), bytes([0x52, 32]), bytes([0x50 + WITNESS_VERSION_D, 40]))


def block_records(block):
    """Commitments of one block in ordinal order (transaction, then input, then position).

    block: list of transactions, each a list of (spent scriptPubKey, witness stack) per input. Inputs spending
    Taproot (v1), P2MR (v2) or P2SD outputs can carry records. Raises ValueError if the block exceeds R_MAX.
    """
    out = []
    for tx in block:
        for spk, stack in tx:
            if not any(spk.startswith(p) and len(spk) == 2 + p[1] for p in CARRIER_PREFIXES):
                continue
            _, annex = split_annex(stack)
            if annex is not None:
                out += parse_record_annex(annex)
    if 40 * len(out) > R_MAX:
        raise ValueError("record bytes above R_MAX")
    return out


# --------------------------------------------------------------------------------------------- witnesses

def hash_witness(f, g, e0, pc, h_r, ordinal, ladder=None):
    """W = [f] || g || le24(e_0) || pcode || le24(h_r) || le16(ord) [|| j || u || le32(s)]."""
    w = (f if f is not None else b"") + g + le(e0, 3) + bytes([pc]) + le(h_r, 3) + le(ordinal, 2)
    if ladder is not None:
        j, u, s = ladder
        w += bytes([j, u]) + le(s, 4)
    return w


WITNESS_SHAPES = {49: (False, False), 55: (False, True), 89: (True, False), 95: (True, True)}


def parse_hash_witness(w):
    """Dict of fields, or None. The length selects the chain variant and ladder fields (proposal of the draft)."""
    shape = WITNESS_SHAPES.get(len(w))
    if shape is None:
        return None
    two, lad = shape
    off = 0
    f = None
    if two:
        f, off = w[:40], 40
    g = w[off:off + 40]
    off += 40
    e0 = int.from_bytes(w[off:off + 3], "little")
    pc = w[off + 3]
    h_r = int.from_bytes(w[off + 4:off + 7], "little")
    ordinal = int.from_bytes(w[off + 7:off + 9], "little")
    off += 9
    ladder = None
    if lad:
        ladder = (w[off], w[off + 1], int.from_bytes(w[off + 2:off + 6], "little"))
    return {"f": f, "g": g, "e0": e0, "pcode": pc, "h_r": h_r, "ord": ordinal, "ladder": ladder}


# --------------------------------------------------------------------------------------------- F3 fallback

FB_W = 16             # Winternitz parameter
FB_LEN1 = 80          # base-16 digits of the 40-byte digest
FB_LEN2 = 3           # checksum digits
FB_CHAINS = FB_LEN1 + FB_LEN2      # 83
FB_KEYS = 4           # one-time keys, a height-2 tree
FB_SIG_LEN = 1 + 40 + 40 * FB_CHAINS + 40 * 2      # 3,441 bytes


def fb_chain(P, o, k, j, v):
    """F(o, k, j, v) = SH("QFB/chain", P || byte(o) || le16(k) || byte(j) || v, 40): step j -> j + 1."""
    return SH("QFB/chain", P + bytes([o]) + le(k, 2) + bytes([j]) + v, 40)


def fb_walk(P, o, k, j0, v, j1):
    for j in range(j0, j1):
        v = fb_chain(P, o, k, j, v)
    return v


def fb_key_commitment(P, o, ends):
    return SH("QFB/pk", P + bytes([o]) + b"".join(ends), 40)


def fb_node(P, level, index, left, right):
    return SH("QFB/node", P + bytes([level, index]) + left + right, 40)


def fb_digest(P, o, R_fb, R_o, I):
    return SH("QFB/msg", P + bytes([o]) + R_fb + R_o + I, 40)


def fb_digits(digest):
    """80 base-16 digits (high nibble before low nibble), then 3 base-16 digits of sum(15 - digit), as RFC 8391."""
    v = int.from_bytes(digest, "big")
    msg = [(v >> (4 * (FB_LEN1 - 1 - k))) & 15 for k in range(FB_LEN1)]
    csum = sum(15 - d for d in msg)
    return msg + [(csum >> (4 * (FB_LEN2 - 1 - k))) & 15 for k in range(FB_LEN2)]


def fb_verify(sig, S_fb, I):
    """Recomputes R_fb from a signature; returns (ok, rule)."""
    if len(sig) != FB_SIG_LEN or len(S_fb) != 72:
        return False, "FV1"
    o = sig[0]
    if o >= FB_KEYS:                                   # index rule: checked before any hashing
        return False, "FV1"
    P, R_fb = S_fb[:32], S_fb[32:]
    R_o = sig[1:41]
    vals = [sig[41 + 40 * k:81 + 40 * k] for k in range(FB_CHAINS)]
    path = [sig[41 + 40 * FB_CHAINS + 40 * i:41 + 40 * FB_CHAINS + 40 * (i + 1)] for i in range(2)]
    dg = fb_digits(fb_digest(P, o, R_fb, R_o, I))
    ends = [fb_walk(P, o, k, dg[k], vals[k], FB_W - 1) for k in range(FB_CHAINS)]
    cur, idx = fb_key_commitment(P, o, ends), o
    for level in range(2):
        a, b = (cur, path[level]) if idx % 2 == 0 else (path[level], cur)
        cur = fb_node(P, level + 1, idx >> 1, a, b)
        idx >>= 1
    if cur != R_fb:
        return False, "FV2"
    return True, "ok"


# --------------------------------------------------------------------------------------------- validation

class Invalid(Exception):
    def __init__(self, rule, why):
        super().__init__(f"{rule}: {why}")
        self.rule = rule
        self.why = why


def _hash_path_checks(k, parsed, program, control, val, height, records, ladder_j):
    """V2 to V6 for one parsed hash-path input. Returns (kappa, sigma, e, P)."""
    p, lam, tier, m_t = pcode_decode(parsed["pcode"])
    L = epochs_per_address(lam)
    # V2 tier
    if wait_for_value(val) > m_t:
        raise Invalid("V2", f"input {k}: value {val} needs a wait above M_T = {m_t}")
    # V3 pointer
    h_r, ordinal = parsed["h_r"], parsed["ord"]
    if not (h_r < height and height - h_r <= RETENTION):
        raise Invalid("V3", f"input {k}: record height {h_r} outside the window of height {height}")
    if records.get((h_r, ordinal)) is None:
        raise Invalid("V3", f"input {k}: no commitment at ({h_r}, {ordinal})")
    # V4 epoch
    e = h_r // p
    i = e - parsed["e0"]
    if not (0 <= i < L):
        raise Invalid("V4", f"input {k}: epoch index {i} outside [0, {L})")
    if height // p != e + 1 or height - (e + 1) * p < m_t:
        raise Invalid("V4", f"input {k}: height {height} outside the spend window of epoch {e}")
    # V5-D chains and reconstruction
    node = control[1:]
    sigma = node[:16]
    q = g_position(lam, i, ladder_j)
    q0 = g_position(lam, i, 0)
    g_key = g_backward(parsed["g"], sigma, q, q0)
    G = g_backward(g_key, sigma, q0, 0)
    F = f_forward(parsed["f"], sigma, i, L) if parsed["f"] is not None else None
    S = leaf_script(F, G, parsed["e0"], parsed["pcode"])
    if branch40(leaf40(LEAF_HASH, S), node) != program:
        raise Invalid("V5", f"input {k}: reconstructed program does not match")
    # V6 key
    kappa = epoch_key(sigma, e, parsed["f"], g_key)
    return kappa, sigma, e, p


def validate_transaction(tx, spent, witnesses, height, records):
    """Applies V1 to V8 (and FV1 to FV3) to every P2SD input of tx, as included at `height`.

    tx: {"version", "locktime", "inputs": [{"txid", "vout", "sequence"}], "outputs": [{"value", "script_pubkey"}]}
    spent: per input {"amount", "script_pubkey"}; witnesses: per input a list of byte strings.
    records: {(height, ordinal): 40-byte commitment} for the blocks of this chain below `height`.
    Returns "valid" or the name of the earliest rule that fails. Other input types are not checked here.
    """
    try:
        _validate(tx, spent, witnesses, height, records)
    except Invalid as exc:
        return exc.rule
    return "valid"


def explain_transaction(tx, spent, witnesses, height, records):
    try:
        _validate(tx, spent, witnesses, height, records)
    except Invalid as exc:
        return f"{exc.rule} ({exc.why})"
    return "valid"


def _validate(tx, spent, witnesses, height, records):
    n_out = len(tx["outputs"])
    hash_inputs, fb_inputs = [], []
    for k, stack in enumerate(witnesses):
        program = program_of(spent[k]["script_pubkey"])
        if program is None:
            continue
        stack, _ = split_annex(stack)
        if len(stack) == 2 and len(stack[1]) == 41 and stack[1][0] == CONTROL_HASH:
            parsed = parse_hash_witness(stack[0])
            if parsed is None:
                raise Invalid("V1", f"input {k}: hash-path witness of {len(stack[0])} bytes")
            hash_inputs.append((k, parsed, program, stack[1]))
        elif len(stack) == 3 and len(stack[2]) == 41 and stack[2][0] == CONTROL_FB:
            fb_inputs.append((k, stack, program))
        else:
            raise Invalid("V1", f"input {k}: unknown P2SD witness shape or control byte")

    # V1 format, and ladder mode from the lowest-index hash-path input
    ladder = hash_inputs[0][1]["ladder"] if hash_inputs else None
    for n, (k, parsed, _, _) in enumerate(hash_inputs):
        dec = pcode_decode(parsed["pcode"])
        if dec is None:
            raise Invalid("V1", f"input {k}: invalid pcode {parsed['pcode']:#04x}")
        if n > 0 and parsed["ladder"] is not None:
            raise Invalid("V1", f"input {k}: ladder fields outside the lowest-index hash-path input")
        if ladder is not None:
            j, u, s = ladder
            if dec[1] != 4:
                raise Invalid("V1", f"input {k}: ladder mode needs Lambda = 4")
            if not (j < 4 and u < n_out and tx["outputs"][u]["value"] + j * s <= MAX_MONEY):
                raise Invalid("V1", f"input {k}: ladder fields out of range")
    j = ladder[0] if ladder is not None else 0

    # V2 to V6 per input
    members = {}
    for k, parsed, program, control in hash_inputs:
        kappa, sigma, e, p = _hash_path_checks(k, parsed, program, control, spent[k]["amount"], height, records, j)
        op = outpoint(tx["inputs"][k]["txid"], tx["inputs"][k]["vout"])
        members.setdefault((parsed["h_r"], parsed["ord"]), []).append((k, kappa, sigma, e, op, p))

    # V7 group and V8 ladder: one intent for the transaction, built with the level-0 template value of output u
    if hash_inputs:
        I = intent(intent_template(tx, spent, witnesses, ladder))
        for (h_r, ordinal), group in members.items():
            if len(group) > MAX_MEMBERS:
                raise Invalid("V7", f"group at ({h_r}, {ordinal}) has {len(group)} members")
            if len({m[5] for m in group}) != 1:
                raise Invalid("V7", f"group at ({h_r}, {ordinal}) mixes epoch lengths")
            c = record_commitment([(m[1], m[2], m[3], m[4]) for m in group], I)
            if c != records[(h_r, ordinal)]:
                raise Invalid("V7", f"group at ({h_r}, {ordinal}): commitment does not match the record")

    # Fallback inputs: FV1 format, FV2 signature, FV3 program
    if fb_inputs:
        I_fb = intent(intent_template(tx, spent, witnesses, None))
        for k, stack, program in fb_inputs:
            sig, S_fb, control = stack
            ok, rule = fb_verify(sig, S_fb, I_fb)
            if not ok:
                raise Invalid(rule, f"input {k}: fallback signature rejected")
            if branch40(leaf40(LEAF_FB, S_fb), control[1:]) != program:
                raise Invalid("FV3", f"input {k}: fallback leaf does not match the program")


# --------------------------------------------------------------------------------------------- reorganisations

def spend_window(pc, h_r):
    """Heights (lo, hi) at which a hash-path spend of a record at height h_r may be included (rule V4):
    lo = (e + 1) P + M_T and hi = (e + 2) P - 1 with e = floor(h_r / P). The window never moves (rule R1)."""
    p, _, _, m_t = pcode_decode(pc)
    e = h_r // p
    return (e + 1) * p + m_t, (e + 2) * p - 1


def _hash_path_pointers(spent, witnesses):
    """(h_r, ord, pcode) of every P2SD input whose witness parses as a hash-path spend with a valid pcode."""
    out = []
    for k, stack in enumerate(witnesses):
        if program_of(spent[k]["script_pubkey"]) is None:
            continue
        stack, _ = split_annex(stack)
        if len(stack) == 2 and len(stack[1]) == 41 and stack[1][0] == CONTROL_HASH:
            parsed = parse_hash_witness(stack[0])
            if parsed is not None and pcode_decode(parsed["pcode"]) is not None:
                out.append((parsed["h_r"], parsed["ord"], parsed["pcode"]))
    return out


def mempool_recheck(tx, spent, witnesses, next_height, records):
    """Rule R3 (proposal of the draft): the recheck of a hash-path spend that is in the mempool, or returns to it
    after its block was disconnected, against the active branch.

    next_height: the height of the next block on the active branch; records: the commitments of that branch.
    Returns "keep" (valid at next_height), "hold" (valid at a later height of its window with its record present,
    which happens only after a reorganisation to a lower tip), or "evict:<rule>": the record is not on the branch
    (V3), the window has passed (V4), or the spend fails another rule at the first height it could still use.
    An eviction is a verdict about the active branch only: a later reorganisation can bring the record back or move
    the next height into the window again, so a wallet re-evaluates the spend after every disconnect and registers
    a later epoch only once the attempt has expired on the active branch.
    """
    lo = hi = None
    for h_r, ordinal, pc in _hash_path_pointers(spent, witnesses):
        if records.get((h_r, ordinal)) is None:
            return "evict:V3"
        a, b = spend_window(pc, h_r)
        lo = a if lo is None else max(lo, a)
        hi = b if hi is None else min(hi, b)
    if hi is not None and next_height > hi:
        return "evict:V4"
    at = next_height if lo is None else max(next_height, lo)
    verdict = validate_transaction(tx, spent, witnesses, at, records)
    if verdict != "valid":
        return "evict:" + verdict
    return "keep" if at == next_height else "hold"


# --------------------------------------------------------------------------------------------- bech32m

_CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
_BECH32M_CONST = 0x2BC830A3


def _polymod(values):
    gen = (0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3)
    chk = 1
    for v in values:
        top = chk >> 25
        chk = ((chk & 0x1FFFFFF) << 5) ^ v
        for i in range(5):
            if (top >> i) & 1:
                chk ^= gen[i]
    return chk


def _hrp_expand(hrp):
    return [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]


def _convertbits(data, frombits, tobits, pad=True):
    acc, bits, out, maxv = 0, 0, [], (1 << tobits) - 1
    for value in data:
        acc = (acc << frombits) | value
        bits += frombits
        while bits >= tobits:
            bits -= tobits
            out.append((acc >> bits) & maxv)
    if pad and bits:
        out.append((acc << (tobits - bits)) & maxv)
    elif not pad and (bits >= frombits or ((acc << (tobits - bits)) & maxv)):
        raise ValueError("invalid padding")
    return out


def bech32m_encode(hrp, data5):
    values = _hrp_expand(hrp) + data5
    pm = _polymod(values + [0] * 6) ^ _BECH32M_CONST
    checksum = [(pm >> 5 * (5 - i)) & 31 for i in range(6)]
    return hrp + "1" + "".join(_CHARSET[d] for d in data5 + checksum)


def bech32m_decode(s):
    s = s.lower()
    pos = s.rfind("1")
    hrp, data = s[:pos], [_CHARSET.index(c) for c in s[pos + 1:]]
    if _polymod(_hrp_expand(hrp) + data) != _BECH32M_CONST:
        raise ValueError("bad checksum")
    return hrp, data[:-6]


def segwit_address(hrp, version, program):
    return bech32m_encode(hrp, [version] + _convertbits(program, 8, 5))


# --------------------------------------------------------------------------------------------- wallet helper

def root_from_entropy(entropy, tweak=bytes(16)):
    """R = SH("QW1/root", u || e, 40); e is at least 128 bytes from independent sources (rule K0: use once)."""
    assert len(entropy) >= 128 and len(tweak) == 16
    return SH("QW1/root", tweak + entropy, 40)


def backup_words(root):
    """QW1-32: version 1 (4 bits) || R (320 bits) || checksum (28 bits), as 32 indices of 11 bits."""
    checksum = int.from_bytes(SH("QW1/backup", b"\x01" + bytes(16) + root, 4), "big") >> 4
    bits = (1 << 348) | (int.from_bytes(root, "big") << 28) | checksum
    return [(bits >> (11 * (31 - k))) & 0x7FF for k in range(32)]


def backup_restore(words):
    bits = 0
    for w in words:
        bits = (bits << 11) | w
    if len(words) != 32 or bits >> 348 != 1:
        raise ValueError("not a QW1-32 backup")
    root = ((bits >> 28) & ((1 << 320) - 1)).to_bytes(40, "big")
    if backup_words(root) != list(words):
        raise ValueError("checksum mismatch")
    return root


def backup_machine_form(root):
    """bech32m, human-readable part "qw", data = byte(1) || R: 75 characters."""
    return bech32m_encode("qw", _convertbits(b"\x01" + root, 8, 5))


class FallbackLeaf:
    """The F3 leaf of one address candidate: four one-time keys under a height-2 tree, all values 40 bytes."""

    def __init__(self, wallet, idx, cand):
        lab = le(wallet.account, 4) + bytes([wallet.branch]) + le(idx, 4) + le(cand, 4)
        self.P = wallet.der("QW1/fbpub", lab, 32)
        self.x = [[wallet.der("QW1/fbsk", lab + bytes([o]) + le(k, 2), 40) for k in range(FB_CHAINS)]
                  for o in range(FB_KEYS)]
        self.R = [wallet.der("QW1/fbrnd", lab + bytes([o]), 40) for o in range(FB_KEYS)]
        ends = [[fb_walk(self.P, o, k, 0, self.x[o][k], FB_W - 1) for k in range(FB_CHAINS)] for o in range(FB_KEYS)]
        pkc = [fb_key_commitment(self.P, o, ends[o]) for o in range(FB_KEYS)]
        level1 = [fb_node(self.P, 1, 0, pkc[0], pkc[1]), fb_node(self.P, 1, 1, pkc[2], pkc[3])]
        self.levels = [pkc, level1]
        self.R_fb = fb_node(self.P, 2, 0, level1[0], level1[1])
        self.S_fb = self.P + self.R_fb
        self.B = leaf40(LEAF_FB, self.S_fb)
        self.used = set()          # stands in for the durable, non-rollback state of rule RC5

    def sign(self, o, I):
        """Signs intent I with one-time key o; refuses a second use (rules RC5, FB-R)."""
        assert 0 <= o < FB_KEYS and o not in self.used, "one signature per one-time key"
        self.used.add(o)
        dg = fb_digits(fb_digest(self.P, o, self.R_fb, self.R[o], I))
        vals = [fb_walk(self.P, o, k, 0, self.x[o][k], dg[k]) for k in range(FB_CHAINS)]
        path = [self.levels[0][o ^ 1], self.levels[1][(o >> 1) ^ 1]]
        return bytes([o]) + self.R[o] + b"".join(vals) + b"".join(path)


class Address:
    """One P2SD (D40) address: hash-path leaf plus F3 fallback leaf, tree of depth one."""

    def __init__(self, wallet, idx, e0, pc, two_chains, fallback):
        dec = pcode_decode(pc)
        assert dec is not None, "invalid pcode"
        self.idx, self.e0, self.pcode, self.two_chains = idx, e0, pc, two_chains
        self.P, self.Lam, self.tier, self.M = dec
        self.L = epochs_per_address(self.Lam)
        self.fallback = fallback
        self.B = fallback.B
        self.sigma = self.B[:16]
        vf = 0x02 if two_chains else 0x01
        birth = le(e0, 3) + bytes([pc, vf])                                   # rule RC0: birth in the label
        label = le(wallet.account, 4) + bytes([wallet.branch]) + le(idx, 4) + birth
        t = wallet.der("QW1/e2addr", label, 40)
        N = self.Lam * self.L
        self.g = [b""] * (N + 1)
        self.g[N] = SH("SE2/gtop", t + self.sigma, 40)
        for q in range(N, 0, -1):
            self.g[q - 1] = step("SE2/g", self.g[q], self.sigma, q)
        self.f = None
        F = None
        if two_chains:
            self.f = [SH("SE2/ftop", t + self.sigma, 40)]
            for i in range(self.L):
                self.f.append(step("SE2/f", self.f[i], self.sigma, i))
            F = self.f[self.L]
        self.G = self.g[0]
        self.F = F
        self.S = leaf_script(F, self.G, e0, pc)
        self.leaf = leaf40(LEAF_HASH, self.S)
        self.program = branch40(self.leaf, self.B)
        self.script_pubkey = script_pubkey_d40(self.program)

    def address(self, hrp="bcrt"):
        return segwit_address(hrp, WITNESS_VERSION_D, self.program)

    def index_of(self, e):
        i = e - self.e0
        assert 0 <= i < self.L, "epoch outside the address's lifetime"
        return i

    def key(self, e):
        i = self.index_of(e)
        return epoch_key(self.sigma, e, self.f[i] if self.two_chains else None, self.g[g_position(self.Lam, i, 0)])

    def release(self, e, j=0):
        """The released pair (f_i, g_{q(i, j)}); f_i is None with one chain."""
        i = self.index_of(e)
        assert j < self.Lam
        return (self.f[i] if self.two_chains else None), self.g[g_position(self.Lam, i, j)]

    def hash_spend_witness(self, e, h_r, ordinal, j=0, ladder_fields=None):
        """[W, control] for a hash-path spend of epoch e's record at (h_r, ordinal)."""
        f, g = self.release(e, j)
        ladder = None if ladder_fields is None else (j,) + tuple(ladder_fields)
        return [hash_witness(f, g, self.e0, self.pcode, h_r, ordinal, ladder), bytes([CONTROL_HASH]) + self.B]

    def fallback_witness(self, o, I_fb):
        return [self.fallback.sign(o, I_fb), self.fallback.S_fb, bytes([CONTROL_FB]) + self.leaf]


class Wallet:
    """QW1 derivation: Der(d, lambda) = SH(d, byte(ver) || u (16) || R (40) || lambda, out_len), version 1."""

    def __init__(self, root, account=0, branch=0, tweak=bytes(16)):
        assert len(root) == 40
        self.root, self.account, self.branch, self.tweak = root, account, branch, tweak
        self.salts = set()

    def der(self, domain, label, n):
        return SH(domain, b"\x01" + self.tweak + self.root + label, n)

    def new_address(self, idx, e0, pc, two_chains=False):
        """Creates the address of label idx with birth (e0, pc, variant). Rule W9: the earliest candidate whose salt
        is new to this wallet is kept (no other reason to discard)."""
        cand = 0
        while True:
            fb = FallbackLeaf(self, idx, cand)
            if fb.B[:16] not in self.salts:
                break
            cand += 1
        self.salts.add(fb.B[:16])
        return Address(self, idx, e0, pc, two_chains, fb)


def release_allowed(addr, e, h_r, tip):
    """Rule W2's tip window, given that the signer has checked the record at h_r in a header chain with tip `tip`:
    floor(h_r / P) = e and (e + 1) P + M_T - 1 <= tip <= (e + 2) P - 2. Header and inclusion checks are not here."""
    return h_r // addr.P == e and (e + 1) * addr.P + addr.M - 1 <= tip <= (e + 2) * addr.P - 2


def fake_txid(label):
    """Deterministic stand-in for a funding txid in examples and vectors."""
    return SH("Sundial/test/txid", label.encode(), 32)


# --------------------------------------------------------------------------------------------- worked example

TEST_ROOT = bytes(range(1, 41))          # a public test root: never fund an address derived from it


def worked_example():
    """The Overview timeline of the BIP: P = 6, tier 0, one chain, birth epoch 155,000."""
    w = Wallet(TEST_ROOT)
    pc = pcode_encode(6, 1, 0)
    a = w.new_address(idx=0, e0=155_000, pc=pc)
    print(f"address (regtest prefix, placeholder version {WITNESS_VERSION_D}): {a.address()}")
    print(f"program {a.program.hex()}")
    fund = outpoint(fake_txid("funding of the worked example"), 0)
    value = 50_000
    e = 155_010                                        # heights 930,060 .. 930,065
    tx = {"version": 2, "locktime": 0,
          "inputs": [{"txid": fund[:32], "vout": 0, "sequence": 0xFFFFFFFD}],
          "outputs": [{"value": 30_000, "script_pubkey": bytes([0x51, 32]) + bytes(32)},
                      {"value": 19_000, "script_pubkey": a.script_pubkey}]}
    spent = [{"amount": value, "script_pubkey": a.script_pubkey}]
    I = intent(intent_template(tx, spent, [[b"", b""]]))
    c = record_commitment([(a.key(e), a.sigma, e, fund)], I)
    h_r, ordinal = 930_061, 17
    print(f"record {c.hex()} mined at height {h_r}, ordinal {ordinal} (epoch {h_r // 6})")
    for tip in (930_065, 930_067, 930_068, 930_070, 930_071):
        print(f"  signer tip {tip}: release allowed = {release_allowed(a, e, h_r, tip)}")
    witnesses = [a.hash_spend_witness(e, h_r, ordinal)]
    records = {(h_r, ordinal): c}
    for s in (930_066, 930_068, 930_069, 930_071, 930_072):
        print(f"  spend included at height {s}: {explain_transaction(tx, spent, witnesses, s, records)}")


if __name__ == "__main__":
    worked_example()
