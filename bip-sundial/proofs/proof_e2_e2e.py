"""Numbers and checks for PROOF-E2-E2E.md (end-to-end items for E2: wallet derivation, fallback, ledger).

Run with `python3 -I proof_e2_e2e.py` (standard library only). Output saved as proof_e2_e2e.out.

  E1  Theorem 1-Q / 1-Q' (PROOF-E2-QROM.md revision 4) recomputed from the printed formulas in 60-digit decimals:
      the D40, n_v = 40 rows the composition uses (single chain under AC, plus SP and two chains for reference).
  E2  Lemma W composition: B_comb(Q) = (sqrt(B_E2(Q)) + 2 Q sqrt(eps_seed))^2 + delta, for s = 256 and 320 bits of
      root entropy, N_W = 2^32 and 2^40 wallets, untweaked and with a 16-byte public wallet tweak; value at
      Q = 2^128, crossover of the displayed bound, the per-query criterion (endpoints, after a log-convexity check).
  E3  The seed criterion s >= 258 + log2 N_W, and the seed term's own crossovers.
  E4  Classical counterpart of Lemma W (q N_W 2^-s + delta) at q = 2^128; premise R of PROOF-E2.md 4.2 item 1.
  E5  Backup encodings QW1-32 (v1) and QW1-44 (v2): bit budgets, round trips with real SHAKE256, error detection on
      a sample (a sample is not a guarantee), and that neither length is a BIP-39 length.
  E6  KDF framing: SH(d, m) inputs are prefix-free across domain strings, derivation inputs have fixed lengths per
      domain, and no derivation input length equals ML-DSA's 34-byte key-generation input.
  E7  Fallback: ML-DSA KeyGen's 32-byte seed (generic bound 8 (Q+1)^2 N_pk 2^-256), the 40-byte keygen variant,
      and the hash-based fallback WOTS+ with n = 40: parameters, sizes, vB, validation hash counts, and the sketched
      generic bound for Adv_fb.
  E8  Ledger: Nakamoto's catch-up estimate (white paper section 11) at the wait tiers, and the generic quantum
      second-preimage crossover of Bitcoin's 256-bit block-content binding.
  E9  End-to-end composition (E2 + seed + sketched fallback) at both budgets, with the per-query criterion.
"""
import hashlib
import math
import random
from decimal import Decimal, getcontext

getcontext().prec = 60
RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


D = Decimal
TWO = D(2)
LN2 = TWO.ln()


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


# ---------------------------------------------------------------- constants from PROOF-E2.md / PROOF-E2-QROM.md
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553          # 943,632
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}   # N_A, N_T', N_I
N_W_OF = {"I": p2(32), "II": p2(40)}                                       # wallets paired with each budget


def b_e2(model, chains, bud, nv=40, b=320):
    """Theorem 1-Q (SP) or 1-Q' (AC) as printed, Adv_fb excluded. Returns B(Q) on Decimals."""
    n = 8 * nv
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    if model == "SP":
        eS = 64 * m * p2(-n)
    else:
        leaf = NA * p2(-2 * n) if chains == 2 else NA * p2(-n)
        eS = max(64 * m * L_MAX * p2(-n), leaf)
    inner = NT ** 2 * p2(-(b + 1)) if model == "AC" else D(0)
    consts = NA ** 3 * p2(-257)
    if model == "SP":
        consts += (NA * K_ADDR) ** 2 * p2(-(n + 1)) + NT ** 2 * p2(-(b + 1))
    else:
        J = NA * p2(24) * L_MAX + NA * K_ADDR
        consts += J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * p2(-n) + 64 * N_E * p2(-320) + NT * p2(-b))
              + 216 * (Q + NI + 2) ** 3 * p2(-512) + inner)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def crossover(B, lo=0.0, hi=400.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        if B(p2(mid)) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def per_query_max(B):
    """max over 1 <= Q <= 2^128 of log2(B(Q)/Q): endpoints, after a convexity check on a 1/2 grid."""
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys[0], ys[-1]), convex, max(ys)


# ---------------------------------------------------------------- E1
def e1():
    print("E1  Theorem 1-Q / 1-Q' recomputed (D40, n_v = 40, Adv_fb excluded)")
    ref = {("SP", 2, "I"): (140.4993, -24.9986), ("SP", 2, "II"): (136.5000, -17.0000),
           ("AC", 2, "I"): (140.4980, -24.9959), ("AC", 2, "II"): (136.4999, -16.9998),
           ("AC", 1, "I"): (140.2646, -24.5292), ("AC", 1, "II"): (136.2652, -16.5303)}
    ok = True
    for (mo, ch, bud), (rc, rb) in ref.items():
        B = b_e2(mo, ch, bud)
        c, v = crossover(B), lg(B(p2(128)))
        ok &= abs(c - rc) < 0.00051 and abs(v - rb) < 0.00051
        print(f"    {mo} {ch} chain{'s' if ch == 2 else ' '} budget {bud:2}: crossover 2^{c:.4f}, bound at 2^128 2^{v:.4f}")
    check("the six D40 rows equal the published table to four decimals (the single-chain AC row is the one used below)", ok)


# ---------------------------------------------------------------- E2
def eps_seed(s, NW, tweak_bits=None):
    """P_guess bound per adversary query: N_W 2^-s untweaked; E[max tweak multiplicity] 2^-s with a tweak."""
    if tweak_bits is None:
        return D(NW) * p2(-s)
    return (1 + D(NW) ** 2 * p2(-(tweak_bits + 1))) * p2(-s)


def delta_seed(s, NW, tweak_bits=None):
    extra = 0 if tweak_bits is None else tweak_bits
    return D(NW) ** 2 * p2(-(s + extra + 1))


def combined(B_e2, s, NW, tweak_bits=None, adv_fb=None):
    es = eps_seed(s, NW, tweak_bits)
    de = delta_seed(s, NW, tweak_bits)

    def B(Q):
        inner = B_e2(Q) + (adv_fb(Q) if adv_fb else 0)
        return (inner.sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def e2():
    print("E2  Lemma W composition with the single-chain D40 bound (AC), B_comb = (sqrt(B_E2) + 2Q sqrt(eps_seed))^2 + delta")
    rows = {}
    for s in (256, 320):
        for bud in ("I", "II"):
            for tw in (None, 128):
                NW = N_W_OF[bud]
                B = combined(b_e2("AC", 1, bud), s, NW, tw)
                at = lg(B(p2(128)))
                cr = crossover(B)
                mx, convex, gmax = per_query_max(B)
                rows[(s, bud, tw)] = (at, cr, mx, convex, gmax)
                print(f"    s = {s}, N_W = 2^{lg(NW):.0f} (budget {bud:2}), {'untweaked' if tw is None else 'tweak 16 B'}: "
                      f"at 2^128 2^{at:.4f}; crossover 2^{cr:.4f}; max log2(B/Q) {mx:.3f} -> "
                      f"{'met' if mx <= -128 else 'NOT met'}")
    check("s = 320 untweaked: log2 B_comb(2^128) = -24.13 (N_W = 2^32) and -16.13 (N_W = 2^40), the published "
          "illustration, to 0.01", abs(rows[(320, "I", None)][0] + 24.13) < 0.01 and abs(rows[(320, "II", None)][0] + 16.13) < 0.01)
    check("log2(B_comb/Q) is convex in log2 Q on every row (second differences on a 1/2 grid), so endpoints decide",
          all(v[3] for v in rows.values()) and all(abs(v[2] - v[4]) < 1e-9 for v in rows.values()))
    check("s = 320: per-query criterion met at both budgets, tweaked or not",
          all(rows[(320, b, t)][2] <= -128 for b in ("I", "II") for t in (None, 128)))
    check("s = 256: not met at either budget, even with a 16-byte public tweak (seed term alone is 4 at 2^128)",
          all(rows[(256, b, t)][2] > -128 for b in ("I", "II") for t in (None, 128)))
    return rows


# ---------------------------------------------------------------- E3
def e3():
    print("E3  seed criterion and the seed term alone")
    for s in (256, 320):
        for NW in (32, 40):
            alone = s / 2 - NW / 2 - 1         # (2 Q sqrt(N_W 2^-s))^2 = 1
            print(f"    s = {s}, N_W = 2^{NW}: sqrt(2^s / N_W) = 2^{(s - NW) / 2:.0f}; displayed seed term reaches one at 2^{alone:.0f}; "
                  f"value at 2^128: 2^{2 + 256 + NW - s}")
    # per-query on the seed term alone: 4 Q^2 N_W 2^-s <= Q 2^-128 for all Q <= 2^128  <=>  s >= 258 + log2 N_W
    ok = True
    for NW in (32, 40):
        smin = 258 + NW
        for s in (smin - 1, smin, smin + 1):
            val = 4 * p2(256) * p2(NW) * p2(-s)          # at Q = 2^128 the ratio B/Q is largest for this monomial
            ok &= (val <= 1) == (s >= smin)
        print(f"    N_W = 2^{NW}: seed term alone meets the per-query criterion iff s >= {smin}; margin at s = 320: {320 - smin} bits")
    check("seed criterion s >= 258 + log2 N_W (298 at 2^40 wallets; 320 leaves 22 bits)", ok)
    tw = 4 * p2(256) * (1 + p2(80) * p2(-129)) * p2(-256)
    print(f"    with a 16-byte tweak at s = 256 the seed term at 2^128 is 2^{lg(tw):.4f} (> 1): a tweak alone does not rescue 256 bits")
    check("tweaked 256-bit seed term exceeds one at Q = 2^128", tw > 1)


# ---------------------------------------------------------------- E4
def e4():
    print("E4  classical counterpart and premise R")
    q = p2(128)
    for s in (256, 320):
        for NW in (32, 40):
            v = q * p2(NW) * p2(-s) + p2(2 * NW) * p2(-(s + 1))
            print(f"    s = {s}, N_W = 2^{NW}: q N_W 2^-s + N_W^2 2^-(s+1) at q = 2^128: 2^{lg(v):.2f}")
    # Premise R in the ideal experiment: equal root inputs across the population, or a non-owner evaluation first.
    for bud in ("I", "II"):
        NT = BUDGETS[bud][1]
        eq = NT ** 2 * p2(-257)                  # equal root inputs need equal 32-byte public seeds (independent uniform)
        first = NT * p2(-256)                    # per classical non-owner call: guesses one of N_T' unpublished public seeds
        print(f"    premise R, budget {bud}: equal candidate root inputs <= N_T'^2 2^-257 = 2^{lg(eq):.1f}; "
              f"a classical non-owner call evaluating a candidate root input first: <= N_T' 2^-256 = 2^{lg(first):.1f} per call")
    check("premise R failure terms are below 2^-128 (constant) and 2^-128 per call at budget II",
          lg(BUDGETS["II"][1] ** 2 * p2(-257)) < -128 and lg(BUDGETS["II"][1] * p2(-256)) < -128)


# ---------------------------------------------------------------- E5
def SH(d, m, n):
    d = d.encode()
    return hashlib.shake_256(bytes([len(d)]) + d + m).digest(n)


def bits_to_words(bits, nwords):
    return [(bits >> (11 * (nwords - 1 - i))) & 0x7FF for i in range(nwords)]


def words_to_bits(words):
    v = 0
    for w in words:
        v = (v << 11) | w
    return v


def encode_backup(version, R, u=b""):
    assert version in (1, 2) and len(R) == 40 and len(u) == (16 if version == 2 else 0)
    ubytes = u if version == 2 else bytes(16)
    chk_bits = 28 if version == 1 else 32
    chk = int.from_bytes(SH("QW1/backup", bytes([version]) + ubytes + R, 4), "big") >> (32 - chk_bits)
    payload = int.from_bytes(R + (u if version == 2 else b""), "big")
    plen = 320 + (128 if version == 2 else 0)
    total = 4 + plen + chk_bits
    bits = (version << (plen + chk_bits)) | (payload << chk_bits) | chk
    assert total % 11 == 0
    return bits_to_words(bits, total // 11)


def decode_backup(words):
    nw = len(words)
    if nw not in (32, 44):
        return None
    total = 11 * nw
    bits = words_to_bits(words)
    version = bits >> (total - 4)
    if (nw, version) not in ((32, 1), (44, 2)):
        return None
    chk_bits = 28 if version == 1 else 32
    plen = total - 4 - chk_bits
    payload = (bits >> chk_bits) & ((1 << plen) - 1)
    chk = bits & ((1 << chk_bits) - 1)
    raw = payload.to_bytes(plen // 8, "big")
    R, u = raw[:40], raw[40:]
    ubytes = u if version == 2 else bytes(16)
    want = int.from_bytes(SH("QW1/backup", bytes([version]) + ubytes + R, 4), "big") >> (32 - chk_bits)
    return (version, R, u) if want == chk else None


def e5():
    print("E5  backup encodings QW1-32 (v1: 4-bit version, 320-bit root, 28-bit checksum) and QW1-44 (v2: + 128-bit tweak, 32-bit checksum)")
    check("bit budgets: 4 + 320 + 28 = 352 = 32 x 11 and 4 + 320 + 128 + 32 = 484 = 44 x 11",
          4 + 320 + 28 == 32 * 11 and 4 + 320 + 128 + 32 == 44 * 11)
    check("neither 32 nor 44 words is a BIP-39 length (12, 15, 18, 21, 24), so a BIP-39 tool rejects both",
          all(n not in (12, 15, 18, 21, 24) for n in (32, 44)))
    rng = random.Random(20261205)
    rt = True
    undetected = 0
    tried = 0
    for _ in range(300):
        R = bytes(rng.randrange(256) for _ in range(40))
        u = bytes(rng.randrange(256) for _ in range(16))
        for ver, uu in ((1, b""), (2, u)):
            w = encode_backup(ver, R, uu)
            rt &= decode_backup(w) == (ver, R, uu)
            for pos in range(len(w)):
                for _ in range(3):
                    w2 = list(w)
                    w2[pos] = (w2[pos] + rng.randrange(1, 2048)) % 2048
                    tried += 1
                    if decode_backup(w2) is not None:
                        undetected += 1
            for pos in range(len(w) - 1):
                if w[pos] != w[pos + 1]:
                    w2 = list(w)
                    w2[pos], w2[pos + 1] = w2[pos + 1], w2[pos]
                    tried += 1
                    if decode_backup(w2) is not None:
                        undetected += 1
    check("600 random roots round-trip through both encodings (real SHAKE256)", rt)
    print(f"    sample of {tried} single-word substitutions and adjacent swaps: {undetected} undetected "
          f"(expected about {tried * 2.0 ** -28:.1e}; a hash checksum gives no guarantee, only 2^-28 / 2^-32 per error)")
    check("no undetected error in the sample", undetected == 0)


# ---------------------------------------------------------------- E6
DERIV_DOMAINS = {   # domain: label length in bytes (fixed per domain)
    "QW1/e2addr": 4 + 1 + 4,           # le32(account) || byte(c) || le32(idx)
    "QW1/fbpub": 4 + 1 + 4 + 4,        # || le32(candidate)
    "QW1/fbsk": 4 + 1 + 4 + 4 + 1 + 2,  # || byte(ots) || le16(chain)
    "QW1/mldsa": 4 + 1 + 4 + 4,
    "QW1/backup": 0,
}
OTHER_DOMAINS = ["SE2/addr", "SE2/ftop", "SE2/gtop", "SE2/f", "SE2/g", "SE2/key", "SE2/rec", "SE2/intent",
                 "SE2D/leaf", "SE2D/branch", "QFB/chain", "QFB/pk", "QFB/node", "QFB/msg",
                 "QFB/mldsa/rho", "QFB/mldsa/rhop", "QFB/mldsa/K", "QW1/root"]


def e6():
    print("E6  derivation framing and domain separation")
    allp = [bytes([len(d)]) + d.encode() for d in list(DERIV_DOMAINS) + OTHER_DOMAINS]
    prefix_free = all(not (a != b and b.startswith(a)) for a in allp for b in allp)
    check("framings byte(len(d)) || d are pairwise distinct and prefix-free over every domain used", prefix_free and len(set(allp)) == len(allp))
    lens = {}
    for d, lab in DERIV_DOMAINS.items():
        mlen = 1 + 16 + 40 + lab                      # byte(version) || u (16) || R (40) || label
        lens[d] = 1 + len(d) + mlen
        print(f"    {d:11s}: input {lens[d]} bytes (label {lab} bytes), one Keccak-f: {lens[d] <= 135}")
    check("every derivation input fits one SHAKE256 block (<= 135 bytes) and has a fixed length per domain",
          all(v <= 135 for v in lens.values()))
    check("no derivation input has ML-DSA KeyGen_internal's 34-byte SHAKE256 input length", 34 not in lens.values())
    # one concrete derivation, to pin the encoding
    R = bytes(range(40))
    t = SH("QW1/e2addr", bytes([1]) + bytes(16) + R + (0).to_bytes(4, "little") + b"\x00" + (0).to_bytes(4, "little"), 40)
    print(f"    test vector: R = 00..27, v1, account 0, c 0, idx 0 -> t_alpha = {t.hex()}")


# ---------------------------------------------------------------- E7
def wots_params(n_bytes, w):
    lw = int(math.log2(w))
    len1 = (8 * n_bytes + lw - 1) // lw
    len2 = int(math.floor(math.log2(len1 * (w - 1)) / lw)) + 1
    return len1, len2, len1 + len2


def item(nbytes):
    return (1 if nbytes < 253 else 3) + nbytes


def vb_input(elements):
    return 41 + (1 + sum(item(e) for e in elements)) / 4


def keccak_blocks(nbytes):
    return nbytes // 136 + 1                      # SHAKE256 rate 136, at least one padding byte


def fb_adv(Q, NF):
    """Sketched generic bound for the WOTS+ fallback: 3 hash properties x 8 (Q+1)^2 2^-320 per tweak, pubseed pairs."""
    Q = D(Q)
    return 24 * (Q + 1) ** 2 * p2(-320) + D(NF) ** 2 * p2(-257)


def e7():
    print("E7  fallback leaves")
    # (a) ML-DSA KeyGen, 32-byte xi, rho public
    for lnpk in (0, 20, 32, 40):
        cr = (256 - lnpk - 3) / 2
        at = 3 + 256 + lnpk - 256
        print(f"    ML-DSA stock keygen, N_pk = 2^{lnpk} exposed keys: 8 (Q+1)^2 N_pk 2^-256 reaches one at 2^{cr:.1f}; at 2^128: 2^{at}")
    check("stock ML-DSA keygen misses the per-query criterion even for one exposed key (8 > 1 at 2^128)", 8 * p2(256) * p2(-256) > 1)
    for lnpk in (32, 40):
        print(f"    ML-DSA with 40-byte keygen seed, N_pk = 2^{lnpk}: crossover 2^{(320 - lnpk - 3) / 2:.1f}")
    # (b) WOTS+ n = 40
    rows = {}
    for w in (16, 256):
        len1, len2, ln = wots_params(40, w)
        ok_ck = (len1 * (w - 1)) < w ** len2
        for h in (0, 2):
            sig = ln * 40 + (1 + 40 * h if h else 0)
            script = 32 + 40                         # pubseed || root (or pkc when h = 0)
            ctrl = 1 + 40
            vin = vb_input([sig, script, ctrl])
            pay = vin + 2 * 51 + 10.5
            chain_in = 1 + len("QFB/chain") + 32 + 1 + 2 + 1 + 40
            pk_in = 1 + len("QFB/pk") + 32 + 1 + 40 * ln
            node_in = 1 + len("QFB/node") + 32 + 1 + 1 + 80
            msg_in = 1 + len("QFB/msg") + 32 + 1 + 40 + 64
            leaf_in = 1 + len("SE2D/leaf") + 1 + 1 + script
            perms = ln * (w - 1) * keccak_blocks(chain_in) + keccak_blocks(pk_in) + h * keccak_blocks(node_in) \
                + keccak_blocks(msg_in) + keccak_blocks(leaf_in) + 1
            rows[(w, h)] = (ln, sig, vin, pay, perms)
            print(f"    WOTS+ n = 40, w = {w:3d}, h = {h}: len1 {len1}, len2 {len2}, len {ln}; signature {sig} B; input {vin:.2f} vB; "
                  f"1-in/2-out (D40 outputs) {pay:.2f} vB; verification <= {perms} Keccak-f (chain input {chain_in} B)")
        check(f"w = {w}: checksum fits len2 digits ({len1 * (w - 1)} < {w}^{len2})", ok_ck)
    check("recommended w = 16, h = 2: 83 chains, 921.00 vB per input, 1,033.50 vB for 1 input and 2 D40 outputs",
          rows[(16, 2)][0] == 83 and abs(rows[(16, 2)][2] - 921.0) < 1e-9 and abs(rows[(16, 2)][3] - 1033.5) < 1e-9)
    check("w = 256, h = 2 alternative: 511.00 vB per input, 623.50 vB per payment",
          abs(rows[(256, 2)][2] - 511.0) < 1e-9 and abs(rows[(256, 2)][3] - 623.5) < 1e-9)
    check("w = 16 verification stays near the E2 hash path's own worst case (S_max = 1,024 steps): under 1,300 Keccak-f",
          rows[(16, 2)][4] < 1300)
    anchor = 1864.5 + 2 + 2                          # project figure + 8-byte wider commitment + 8-byte wider node
    print(f"    ML-DSA-87 leaf (project figure 1,864.5 vB) widened to 40-byte commitment and node: about {anchor:.1f} vB per input")
    for bud, NF in (("I", p2(36)), ("II", p2(44))):
        print(f"    sketched Adv_fb (24 (Q+1)^2 2^-320 + N_fb^2 2^-257), N_fb = 2^{lg(NF):.0f}: at 2^128 2^{lg(fb_adv(p2(128), NF)):.2f}; "
              f"at Q = 1 2^{lg(fb_adv(1, NF)):.2f}")
    check("sketched fallback term meets the per-query criterion at budget II (endpoints; the term is log-convex)",
          lg(fb_adv(p2(128), p2(44))) <= 0 and lg(fb_adv(1, p2(44))) <= -128)


# ---------------------------------------------------------------- E8
def nakamoto(qf, z):
    """Probability an attacker with fraction qf catches up from z blocks behind (white paper section 11)."""
    pf = 1 - qf
    lam = z * qf / pf
    total = 0.0
    for k in range(0, z + 1):
        pois = math.exp(k * math.log(lam) - lam - math.lgamma(k + 1)) if lam > 0 else (1.0 if k == 0 else 0.0)
        total += pois * (qf / pf) ** (z - k)
    tail = 0.0
    for k in range(z + 1, z + 4000):
        tail += math.exp(k * math.log(lam) - lam - math.lgamma(k + 1))
    return total + tail


def e8():
    print("E8  ledger: Nakamoto catch-up estimate at depth z = M_T + 1 (an estimate in his model, not a bound)")
    tiers = (3, 6, 20, 50, 100)
    vals = {}
    for qf in (0.10, 0.25, 0.30):
        row = []
        for M in tiers:
            v = nakamoto(qf, M + 1)
            vals[(qf, M)] = v
            row.append(f"M_T = {M:3d}: 2^{math.log2(v):7.1f}")
        print(f"    attacker share {qf:.2f}: " + "; ".join(row))
    check("no wait tier reaches 2^-128 against a 25 % attacker in this estimate", all(math.log2(vals[(0.25, M)]) > -128 for M in tiers))
    for lnn in (16, 24):
        print(f"    256-bit block-content binding, N = 2^{lnn} tree nodes as targets: 8 (Q+1)^2 N 2^-256 reaches one at 2^{(256 - lnn - 3) / 2:.1f}")
    check("Bitcoin's 256-bit content binding misses the per-query criterion with 2^16 target nodes", (256 - 16 - 3) / 2 < 128)


# ---------------------------------------------------------------- E9
def e9():
    print("E9  end to end, hash components only (E2 single chain AC + Lemma W at s = 320 + sketched WOTS+ fallback)")
    ok = True
    for bud, NF in (("I", p2(36)), ("II", p2(44))):
        B = combined(b_e2("AC", 1, bud), 320, N_W_OF[bud], None, adv_fb=lambda Q, NF=NF: fb_adv(Q, NF))
        mx, convex, gmax = per_query_max(B)
        ok &= mx <= -128 and convex and abs(mx - gmax) < 1e-9
        print(f"    budget {bud:2}: at 2^128 2^{lg(B(p2(128))):.4f}; crossover 2^{crossover(B):.4f}; max log2(B/Q) {mx:.3f}")
    check("per-query criterion met for the hash components at both budgets (Fork, eclipse, content binding excluded)", ok)


def main():
    e1()
    e2()
    e3()
    e4()
    e5()
    e6()
    e7()
    e8()
    e9()
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")


if __name__ == "__main__":
    main()
