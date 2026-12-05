"""Generates vectors.json for the Sundial draft, deterministically, from sundial_ref.py.

Run: python3 -I make_vectors.py   (writes vectors.json next to this file; two runs give identical bytes)

Every key, root and txid below is a public test value. Never fund an address derived from them.
"""

import importlib.util
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load_ref():
    spec = importlib.util.spec_from_file_location("sundial_ref", os.path.join(HERE, "sundial_ref.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


R = load_ref()
H = bytes.hex

WALLET = R.Wallet(R.TEST_ROOT)
P2TR_PAYEE = bytes([0x51, 32]) + R.SH("Sundial/test/payee", b"", 32)

# Addresses (label index, birth epoch, pcode, chain variant)
A1 = WALLET.new_address(0, 155_000, R.pcode_encode(6, 1, 0))                    # P 6, tier 0, one chain
A2 = WALLET.new_address(1, 77_500, R.pcode_encode(12, 1, 1), two_chains=True)    # P 12, tier 1, two chains
A3 = WALLET.new_address(2, 25_833, R.pcode_encode(36, 4, 2))                     # P 36, tier 2, ladder, one chain
A4 = WALLET.new_address(3, 155_000, R.pcode_encode(6, 1, 0))                    # group partner of A1
A5 = WALLET.new_address(4, 77_500, R.pcode_encode(12, 1, 0))                    # P 12, tier 0 (mixed-P test)
A6 = WALLET.new_address(5, 6_458, R.pcode_encode(144, 4, 4), two_chains=True)   # P 144, tier 4, ladder, two chains
ADDRESSES = {"A1": A1, "A2": A2, "A3": A3, "A4": A4, "A5": A5, "A6": A6}


def tx_json(tx):
    return {"version": tx["version"], "locktime": tx["locktime"],
            "inputs": [{"txid": H(i["txid"]), "vout": i["vout"], "sequence": i["sequence"]} for i in tx["inputs"]],
            "outputs": [{"value": o["value"], "script_pubkey": H(o["script_pubkey"])} for o in tx["outputs"]]}


def case_json(name, description, tx, spent, witnesses, height, records, expected):
    got = R.validate_transaction(tx, spent, witnesses, height, records)
    assert got == expected, f"{name}: expected {expected}, got {R.explain_transaction(tx, spent, witnesses, height, records)}"
    return {"name": name, "description": description, "height": height,
            "records": [{"height": h, "ordinal": o, "commitment": H(c)} for (h, o), c in sorted(records.items())],
            "tx": tx_json(tx),
            "spent": [{"amount": s["amount"], "script_pubkey": H(s["script_pubkey"])} for s in spent],
            "witnesses": [[H(x) for x in st] for st in witnesses],
            "expected": expected}


def build(inputs, outputs, ladder=None, j=0, annexes=None):
    """Honest owner construction. inputs: list of dicts addr, e, h_r, ord, value, label.
    outputs: level-0 outputs; ladder = (u, s). Returns tx, spent, witnesses, records."""
    tx = {"version": 2, "locktime": 0,
          "inputs": [{"txid": R.fake_txid(x["label"]), "vout": x.get("vout", 0), "sequence": 0xFFFFFFFD}
                     for x in inputs],
          "outputs": [dict(o) for o in outputs]}
    if ladder is not None:
        tx["outputs"][ladder[0]]["value"] -= j * ladder[1]
    spent = [{"amount": x["value"], "script_pubkey": x["addr"].script_pubkey} for x in inputs]
    annexes = annexes or {}
    placeholder = [[b"w", b"c"] + ([annexes[k]] if k in annexes else []) for k in range(len(inputs))]
    lad = None if ladder is None else (j, ladder[0], ladder[1])
    I = R.intent(R.intent_template(tx, spent, placeholder, lad))
    groups = {}
    for k, x in enumerate(inputs):
        op = R.outpoint(tx["inputs"][k]["txid"], tx["inputs"][k]["vout"])
        groups.setdefault((x["h_r"], x["ord"]), []).append((x["addr"].key(x["e"]), x["addr"].sigma, x["e"], op))
    records = {key: R.record_commitment(members, I) for key, members in groups.items()}
    for (h, o) in list(records):                       # an unrelated neighbour at the next ordinal
        if o + 1 < R.MAX_RECORDS:
            records.setdefault((h, o + 1), R.SH("Sundial/test/decoy", R.le(h, 3) + R.le(o, 2), 40))
    witnesses = []
    for k, x in enumerate(inputs):
        fields = ladder if (ladder is not None and k == 0) else None
        st = x["addr"].hash_spend_witness(x["e"], x["h_r"], x["ord"], j, fields)
        witnesses.append(st + ([annexes[k]] if k in annexes else []))
    return tx, spent, witnesses, records


def pay(value, change_addr, change):
    return [{"value": value, "script_pubkey": P2TR_PAYEE}, {"value": change, "script_pubkey": change_addr.script_pubkey}]


def spend_vectors():
    out = []

    def add(name, desc, built, height, expected, mutate=None):
        tx, spent, wit, rec = built
        tx = {"version": tx["version"], "locktime": tx["locktime"],
              "inputs": [dict(i) for i in tx["inputs"]], "outputs": [dict(o) for o in tx["outputs"]]}
        spent = [dict(s) for s in spent]
        wit = [list(st) for st in wit]
        rec = dict(rec)
        if mutate is not None:
            height = mutate(tx, spent, wit, rec, height) or height
        out.append(case_json(name, desc, tx, spent, wit, height, rec, expected))

    # Worked example of the Overview: A1, epoch 155,010 (heights 930,060..930,065), record at 930,061 ordinal 17
    ex_in = [{"addr": A1, "e": 155_010, "h_r": 930_061, "ord": 17, "value": 50_000, "label": "worked example"}]
    ex = build(ex_in, pay(30_000, A1, 19_000))
    add("valid-single-chain-earliest", "P 6, tier 0, one chain: spend at the earliest height of the window", ex, 930_069,
        "valid")
    add("valid-single-chain-latest", "same spend at the last height of the window (930,071)", ex, 930_071, "valid")
    add("invalid-epoch-too-early", "spend at 930,068: epoch closed but the wait M_T = 3 not over", ex, 930_068, "V4")
    add("invalid-epoch-still-open", "spend at 930,064, inside the record's own epoch", ex, 930_064, "V4")
    add("invalid-epoch-too-late", "spend at 930,072, in epoch e + 2", ex, 930_072, "V4")

    def wrong_ordinal(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:47] + R.le(18, 2)
    add("invalid-pointer-wrong-ordinal", "pointer names ordinal 18, another party's commitment", ex, 930_069, "V7",
        wrong_ordinal)

    def missing_ordinal(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:47] + R.le(4000, 2)
    add("invalid-pointer-no-record", "pointer names ordinal 4,000, where the block has no commitment", ex, 930_069,
        "V3", missing_ordinal)

    def too_old(tx, spent, wit, rec, h):
        rec[(930_069 - 289, 17)] = rec[(930_061, 17)]
        wit[0][0] = wit[0][0][:44] + R.le(930_069 - 289, 3) + R.le(17, 2)
    add("invalid-pointer-beyond-retention", "record height 289 blocks below the spend", ex, 930_069, "V3", too_old)

    def tamper_chain(tx, spent, wit, rec, h):
        w = bytearray(wit[0][0])
        w[5] ^= 0x01
        wit[0][0] = bytes(w)
    add("invalid-chain-value-tampered", "one bit of the released g flipped", ex, 930_069, "V5", tamper_chain)

    def tamper_e0(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:40] + R.le(155_001, 3) + wit[0][0][43:]
    add("invalid-birth-epoch-tampered", "e_0 in the witness changed from 155,000 to 155,001", ex, 930_069, "V5",
        tamper_e0)

    def other_valid_pcode(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:43] + bytes([R.pcode_encode(6, 4, 0)]) + wit[0][0][44:]
    add("invalid-pcode-changed", "pcode changed to another valid value (Lambda 4)", ex, 930_069, "V5",
        other_valid_pcode)

    def bad_pcode(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:43] + bytes([R.pcode_encode(6, 1, 0) | (1 << 3)]) + wit[0][0][44:]
    add("invalid-pcode-not-allowed", "pcode with P 6 and tier 1 (M_T = 6 > P - 3)", ex, 930_069, "V1", bad_pcode)

    def tamper_output(tx, spent, wit, rec, h):
        tx["outputs"][0]["value"] += 1
    add("invalid-intent-tampered", "payee output raised by 1 sat after the record", ex, 930_069, "V7", tamper_output)

    def redirect_output(tx, spent, wit, rec, h):
        tx["outputs"][0]["script_pubkey"] = bytes([0x51, 32]) + R.SH("Sundial/test/thief", b"", 32)
    add("invalid-intent-redirected", "payee script replaced by another", ex, 930_069, "V7", redirect_output)

    def tamper_outpoint(tx, spent, wit, rec, h):
        tx["inputs"][0]["vout"] = 1
    add("invalid-outpoint-tampered", "the input spends vout 1 of the same transaction; the record names vout 0", ex,
        930_069, "V7", tamper_outpoint)

    def other_epoch_value(tx, spent, wit, rec, h):
        wit[0][0] = A1.release(155_011)[1] + wit[0][0][40:]
    add("invalid-wrong-epoch-value", "witness carries the value of epoch 155,011 for a record of epoch 155,010", ex,
        930_069, "V5", other_epoch_value)

    def control_byte(tx, spent, wit, rec, h):
        wit[0][1] = bytes([0xC5]) + wit[0][1][1:]
    add("invalid-control-byte", "control byte 0xC5", ex, 930_069, "V1", control_byte)

    def other_subtree(tx, spent, wit, rec, h):
        wit[0][1] = bytes([R.CONTROL_HASH]) + A4.B
    add("invalid-other-subtree", "path node replaced by another address's fallback leaf", ex, 930_069, "V5",
        other_subtree)

    def long_witness(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0] + b"\x00"
    add("invalid-witness-length", "hash-path witness of 50 bytes", ex, 930_069, "V1", long_witness)

    def ladder_on_lambda1(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0] + bytes([0, 1]) + R.le(100, 4)
    add("invalid-ladder-on-lambda-1", "ladder fields on an address with Lambda = 1", ex, 930_069, "V1",
        ladder_on_lambda1)

    # Value above the tier cap: same address, a coin of 80,001 sat
    big = build([{"addr": A1, "e": 155_010, "h_r": 930_061, "ord": 17, "value": 80_001, "label": "big coin"}],
                pay(60_000, A1, 19_000))
    add("invalid-tier-value-cap", "80,001 sat at a tier-0 address (cap 80,000)", big, 930_069, "V2")

    # Epoch before the birth epoch
    def before_birth(tx, spent, wit, rec, h):
        rec[(929_995, 3)] = rec[(930_061, 17)]
        wit[0][0] = A1.g[1] + wit[0][0][40:44] + R.le(929_995, 3) + R.le(3, 2)
    add("invalid-epoch-before-birth", "record in epoch 154,999, below e_0 = 155,000", ex, 930_001, "V4",
        before_birth)

    # Record mined one epoch late (boundary race): keyed for 155,010, mined at 930,066 in epoch 155,011
    late_in = [{"addr": A1, "e": 155_010, "h_r": 930_066, "ord": 2, "value": 50_000, "label": "late record"}]
    late = build(late_in, pay(30_000, A1, 19_000))

    def use_epoch_011(tx, spent, wit, rec, h):
        wit[0][0] = A1.release(155_011)[1] + wit[0][0][40:]
    add("invalid-record-mined-in-next-epoch", "record keyed for epoch 155,010 but mined in 155,011: inert", late,
        930_075, "V7", use_epoch_011)

    # Annex on the spending input: the intent covers it
    ann = R.encode_record_annex([R.SH("Sundial/test/child-record", b"", 40)])
    ex_annex = build(ex_in, pay(30_000, A1, 19_000), annexes={0: ann})
    add("valid-with-annex", "the spending input carries a record annex (self-carry); the intent covers its hash",
        ex_annex, 930_069, "valid")

    def strip_annex(tx, spent, wit, rec, h):
        wit[0] = wit[0][:2]
    add("invalid-annex-stripped", "the same spend with the annex removed", ex_annex, 930_069, "V7", strip_annex)

    # Two chains, P 12, tier 1
    two = build([{"addr": A2, "e": 77_505, "h_r": 930_064, "ord": 0, "value": 200_000, "label": "two chains"}],
                pay(150_000, A2, 49_000))
    add("valid-two-chains", "P 12, tier 1, two chains (89-byte witness)", two, 930_078, "valid")

    def tamper_f(tx, spent, wit, rec, h):
        w = bytearray(wit[0][0])
        w[0] ^= 0x80
        wit[0][0] = bytes(w)
    add("invalid-two-chains-f-tampered", "one bit of the released f flipped", two, 930_078, "V5", tamper_f)
    add("invalid-two-chains-wait", "spend at 930,077: the wait M_T = 6 is not over", two, 930_077, "V4")

    # Ladder: P 36, tier 2, Lambda 4, one chain; change output u = 1, step s = 1,000 sat
    lad_in = [{"addr": A3, "e": 25_835, "h_r": 930_070, "ord": 5, "value": 5_000_000, "label": "ladder"}]
    lad_out = pay(4_000_000, A3, 990_000)
    add("valid-ladder-level-0", "ladder mode at level 0 (55-byte witness)", build(lad_in, lad_out, (1, 1000), 0),
        930_120, "valid")
    lad2 = build(lad_in, lad_out, (1, 1000), 2)
    add("valid-ladder-level-2", "the same record spent at level 2: change lowered by 2,000 sat", lad2, 930_120,
        "valid")

    def lower_level(tx, spent, wit, rec, h):
        tx["outputs"][1]["value"] += 1000
        w = wit[0][0]
        g1 = R.g_backward(w[:40], A3.sigma, R.g_position(4, 2, 2), R.g_position(4, 2, 1))
        wit[0][0] = g1 + w[40:49] + bytes([1]) + w[50:]
    add("valid-ladder-rebuild-lower", "anyone who saw level 2 rebuilds level 1 (lower fee only)", lad2, 930_120,
        "valid", lower_level)

    def higher_level(tx, spent, wit, rec, h):
        tx["outputs"][1]["value"] -= 1000
        wit[0][0] = wit[0][0][:49] + bytes([3]) + wit[0][0][50:]
    add("invalid-ladder-higher-level", "level 3 claimed with the value released for level 2", lad2, 930_120, "V5",
        higher_level)

    def level_four(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:49] + bytes([4]) + wit[0][0][50:]
    add("invalid-ladder-level-4", "j = 4 (Lambda = 4 allows j < 4)", lad2, 930_120, "V1", level_four)

    def u_range(tx, spent, wit, rec, h):
        wit[0][0] = wit[0][0][:50] + bytes([2]) + wit[0][0][51:]
    add("invalid-ladder-output-index", "u = 2 with two outputs", lad2, 930_120, "V1", u_range)

    # Two chains with the ladder: P 144, tier 4, Lambda 4
    big6 = build([{"addr": A6, "e": 6_458, "h_r": 930_000, "ord": 6552, "value": 15_000_000_000, "label": "large"}],
                 pay(14_000_000_000, A6, 999_990_000), (1, 5000), 1)
    add("valid-two-chains-ladder", "P 144, tier 4, two chains, ladder level 1 (95-byte witness), last ordinal",
        big6, 930_200, "valid")
    add("invalid-two-chains-ladder-wait", "spend at 930,195: wait M_T = 100 not over", big6, 930_195, "V4")

    # Group of two members in one record (A1, A4), both P 6
    grp_in = [{"addr": A1, "e": 155_010, "h_r": 930_061, "ord": 9, "value": 40_000, "label": "group 1"},
              {"addr": A4, "e": 155_010, "h_r": 930_061, "ord": 9, "value": 30_000, "label": "group 2"}]
    grp = build(grp_in, pay(60_000, A1, 9_000))
    add("valid-group-two-members", "two inputs from two addresses, one 40-byte record", grp, 930_070, "valid")

    def swap_inputs(tx, spent, wit, rec, h):
        tx["inputs"].reverse()
        spent.reverse()
        wit.reverse()
    add("invalid-group-order", "the same two inputs in the other order (members are in input order)", grp, 930_070,
        "V7", swap_inputs)

    def ladder_second(tx, spent, wit, rec, h):
        wit[1][0] = wit[1][0] + bytes([0, 1]) + R.le(10, 4)
    add("invalid-ladder-not-leading-input", "ladder fields on the second hash-path input", grp, 930_070, "V1",
        ladder_second)

    # Mixed P in one group: A1 (P 6) and A5 (P 12), record at 930,067
    mix_in = [{"addr": A1, "e": 155_011, "h_r": 930_067, "ord": 1, "value": 40_000, "label": "mixed 1"},
              {"addr": A5, "e": 77_505, "h_r": 930_067, "ord": 1, "value": 30_000, "label": "mixed 2"}]
    add("invalid-group-mixed-epoch-lengths", "one record joining a P 6 and a P 12 address",
        build(mix_in, pay(60_000, A1, 9_000)), 930_076, "V7")
    return out


def reorg_vectors():
    """Rules R1 to R3: validity at the inclusion height on that block's own branch, the window kept, the mempool
    recheck after a disconnect, and an eviction that a later reorganisation can undo (R3: an evicted spend is not
    dead; only an expiry on the active branch lets the wallet register a later epoch). Each vector gives the commitments of the branches it uses (including some above the
    window, so that a checker can confirm that later blocks do not change a verdict, rule R2) and a list of checks:
    a block carrying the spend at a height of a branch, or the mempool recheck at the next height of a branch."""
    out = []

    def later_decoys(lo, rec):
        rec = dict(rec)
        for h in (lo + 10, lo + 50, lo + 300):
            rec[(h, 0)] = R.SH("Sundial/test/later", R.le(h, 3), 40)
        return rec

    def vector(name, desc, built, pc, branches, fork, checks):
        tx, spent, wit, rec = built
        h_r = R.parse_hash_witness(wit[0][0])["h_r"]
        lo, hi = R.spend_window(pc, h_r)
        branch_records = {k: later_decoys(lo, f(rec)) for k, f in branches.items()}
        rows = []
        for branch, kind, height, expected in checks:
            records = branch_records[branch]
            if kind == "block":
                below = {key: c for key, c in records.items() if key[0] < height}
                got = R.validate_transaction(tx, spent, wit, height, below)
                assert got == R.validate_transaction(tx, spent, wit, height, records), f"{name}: rule R2"
            else:
                got = R.mempool_recheck(tx, spent, wit, height, records)
            assert got == expected, f"{name}: {branch} {kind} {height}: expected {expected}, got {got}"
            rows.append({"branch": branch, "kind": kind, "height": height, "expected": expected})
        out.append({"name": name, "description": desc, "window": [lo, hi], "fork_height": fork,
                    "branches": {k: [{"height": h, "ordinal": o, "commitment": H(c)} for (h, o), c in sorted(r.items())]
                                 for k, r in sorted(branch_records.items())},
                    "tx": tx_json(tx),
                    "spent": [{"amount": s["amount"], "script_pubkey": H(s["script_pubkey"])} for s in spent],
                    "witnesses": [[H(x) for x in st] for st in wit],
                    "checks": rows})

    def same(rec):                                     # branch B keeps every commitment of A below the window
        return dict(rec)

    def without(key):
        return lambda rec: {k: c for k, c in rec.items() if k != key}

    def replaced(key):
        return lambda rec: {**rec, key: R.SH("Sundial/test/other-record", R.le(key[0], 3) + R.le(key[1], 2), 40)}

    # A1 (P 6, tier 0, M_T 3), epoch 155,010 (heights 930,060 to 930,065): window 930,069 to 930,071
    pc1 = R.pcode_encode(6, 1, 0)

    def a1(h_r, ordinal=17):
        return build([{"addr": A1, "e": 155_010, "h_r": h_r, "ord": ordinal, "value": 50_000,
                       "label": "worked example"}], pay(30_000, A1, 19_000))

    vector("reorg-low-edge-reinclude",
           "spend mined at the first height of its window (930,069) on branch A; a reorganisation from 930,069 to a "
           "branch B of tip 930,069 without it; the record at 930,061 stays. The spend returns to the mempool, is "
           "kept, and is valid again only at a height that qualifies on B",
           a1(930_061), pc1, {"A": same, "B": same}, 930_069,
           [("A", "block", 930_068, "V4"), ("A", "block", 930_069, "valid"),
            ("B", "mempool", 930_070, "keep"), ("B", "block", 930_070, "valid"), ("B", "block", 930_071, "valid"),
            ("B", "block", 930_072, "V4")])
    vector("reorg-low-edge-lower-tip",
           "spend mined at 930,069 on A; a reorganisation from 930,067 to a branch B of tip 930,067 (more work at a "
           "lower height). The recheck holds the spend, whose window has not opened on B; a block at 930,068 on B "
           "cannot carry it, although it was confirmed on A",
           a1(930_061), pc1, {"A": same, "B": same}, 930_067,
           [("A", "block", 930_069, "valid"), ("B", "mempool", 930_068, "hold"), ("B", "block", 930_068, "V4"),
            ("B", "block", 930_069, "valid")])
    vector("reorg-high-edge-spend-only-expiry",
           "spend mined at the last height of its window (930,071) on A; a reorganisation from 930,071 to a branch B "
           "of tip 930,072 without it; the record stays. The window has passed on B: the recheck evicts the spend and "
           "no later block of B can carry it. The attempt has expired on B, a freeze, not a theft, and the wallet may "
           "register for a later eligible epoch (W5). The eviction is a decision about B, not a property of the "
           "spend: a further reorganisation to a branch C of tip 930,070 (fork below 930,071, record kept) makes it "
           "eligible again at 930,071 (R3)",
           a1(930_061), pc1, {"A": same, "B": same, "C": same}, 930_071,
           [("A", "block", 930_071, "valid"), ("A", "block", 930_072, "V4"), ("B", "mempool", 930_073, "evict:V4"),
            ("B", "block", 930_072, "V4"), ("B", "block", 930_073, "V4"), ("C", "mempool", 930_071, "keep"),
            ("C", "block", 930_071, "valid")])
    vector("reorg-high-edge-reinclude",
           "spend mined at 930,071 on A; the block at 930,071 is disconnected and the tip goes back to 930,070. The "
           "recheck keeps the spend; a block at 930,071 may re-include it, and once the tip is 930,071 without it the "
           "recheck evicts it",
           a1(930_061), pc1, {"A": same, "B": same}, 930_071,
           [("A", "block", 930_071, "valid"), ("B", "mempool", 930_071, "keep"), ("B", "block", 930_071, "valid"),
            ("B", "mempool", 930_072, "evict:V4"), ("B", "block", 930_072, "V4")])
    vector("reorg-record-removed",
           "spend mined at 930,069 on A; a reorganisation from 930,061 replaces the record's block by one without a "
           "commitment at ordinal 17 (a reorganisation into the sealed epoch, which is the Fork event of the Security "
           "section once the signer has released). The recheck evicts the spend. A further reorganisation to a "
           "branch C that holds the record again, with tip 930,069, makes the spend eligible again (R3: an eviction "
           "is not final)",
           a1(930_061), pc1, {"A": same, "B": without((930_061, 17)), "C": same}, 930_061,
           [("A", "block", 930_069, "valid"), ("B", "mempool", 930_070, "evict:V3"), ("B", "block", 930_069, "V3"),
            ("B", "block", 930_071, "V3"), ("C", "mempool", 930_070, "keep"), ("C", "block", 930_070, "valid")])
    vector("reorg-record-replaced",
           "as reorg-record-removed, but branch B has another commitment at (930,061, 17): the pointer now names a "
           "record that does not commit to this transaction. A further reorganisation to a branch C with the "
           "original record and tip 930,069 makes the spend eligible again (R3)",
           a1(930_061), pc1, {"A": same, "B": replaced((930_061, 17)), "C": same}, 930_061,
           [("A", "block", 930_069, "valid"), ("B", "mempool", 930_070, "evict:V7"), ("B", "block", 930_069, "V7"),
            ("C", "mempool", 930_070, "keep"), ("C", "block", 930_070, "valid")])
    vector("reorg-record-at-epoch-start",
           "record in the first block of its epoch (930,060); spend at both window edges; a reorganisation from "
           "930,066 (after the seal, below the window) to a branch B of tip 930,068 keeps the record",
           a1(930_060, 3), pc1, {"A": same, "B": same}, 930_066,
           [("A", "block", 930_068, "V4"), ("A", "block", 930_069, "valid"), ("A", "block", 930_071, "valid"),
            ("A", "block", 930_072, "V4"), ("B", "mempool", 930_069, "keep"), ("B", "block", 930_069, "valid")])
    vector("reorg-record-at-epoch-end",
           "record in the last block of its epoch (930,065), so the window is the same (930,069 to 930,071); a "
           "reorganisation from 930,071 to a branch B of tip 930,071 without the spend; the recheck evicts it",
           a1(930_065, 5), pc1, {"A": same, "B": same}, 930_071,
           [("A", "block", 930_068, "V4"), ("A", "block", 930_069, "valid"), ("A", "block", 930_071, "valid"),
            ("A", "block", 930_072, "V4"), ("B", "mempool", 930_072, "evict:V4"), ("B", "block", 930_071, "valid")])

    # A2 (P 12, tier 1, M_T 6, two chains), epoch 77,505 (heights 930,060 to 930,071): window 930,078 to 930,083
    a2 = build([{"addr": A2, "e": 77_505, "h_r": 930_071, "ord": 2, "value": 200_000, "label": "reorg P 12"}],
               pay(150_000, A2, 49_000))
    vector("reorg-p12-both-edges",
           "P 12, tier 1, two chains, record in the last block of its epoch (930,071); window 930,078 to 930,083 on "
           "every branch. Spend mined at 930,078 on A; a reorganisation from 930,078 to a branch B without it: kept "
           "while B's tip is 930,082, valid at 930,083, evicted once B's tip is 930,083 without it",
           a2, R.pcode_encode(12, 1, 1), {"A": same, "B": same}, 930_078,
           [("A", "block", 930_077, "V4"), ("A", "block", 930_078, "valid"), ("A", "block", 930_083, "valid"),
            ("A", "block", 930_084, "V4"), ("B", "mempool", 930_083, "keep"), ("B", "block", 930_083, "valid"),
            ("B", "mempool", 930_084, "evict:V4"), ("B", "block", 930_084, "V4")])
    return out


def fallback_vectors():
    out = []
    w2 = R.Wallet(R.TEST_ROOT)                         # a fresh copy, so one-time-key state starts empty
    a = w2.new_address(0, 155_000, R.pcode_encode(6, 1, 0))
    b = w2.new_address(3, 155_000, R.pcode_encode(6, 1, 0))
    assert a.program == A1.program

    def fb_build(addr, o, label, signer=None):
        """A fallback spend of addr's coin; signer (default addr) holds the leaf that signs."""
        signer = signer or addr
        tx = {"version": 2, "locktime": 0,
              "inputs": [{"txid": R.fake_txid(label), "vout": 0, "sequence": 0xFFFFFFFD}],
              "outputs": [{"value": 45_000, "script_pubkey": P2TR_PAYEE}]}
        spent = [{"amount": 50_000, "script_pubkey": addr.script_pubkey}]
        I_fb = R.intent(R.intent_template(tx, spent, [[b"s", b"S", b"c"]], None))
        stack = signer.fallback_witness(o, I_fb)
        stack[2] = bytes([R.CONTROL_FB]) + addr.leaf
        return tx, spent, [stack]

    tx, spent, wit = fb_build(a, 0, "fallback")
    out.append(case_json("valid-fallback-key-0", "F3 fallback spend with one-time key 0, no record, any height",
                         tx, spent, wit, 930_000, {}, "valid"))
    tx3, spent3, wit3 = fb_build(a, 3, "fallback key 3")
    out.append(case_json("valid-fallback-key-3", "F3 fallback spend with one-time key 3", tx3, spent3, wit3,
                         930_000, {}, "valid"))

    def variant(name, desc, expected, change):
        t = {"version": tx["version"], "locktime": tx["locktime"], "inputs": [dict(i) for i in tx["inputs"]],
             "outputs": [dict(o) for o in tx["outputs"]]}
        wt = [list(wit[0])]
        change(t, wt)
        out.append(case_json(name, desc, t, spent, wt, 930_000, {}, expected))

    variant("invalid-fallback-index-4", "key index o = 4 (the tree has keys 0 to 3)", "FV1",
            lambda t, wt: wt[0].__setitem__(0, bytes([4]) + wt[0][0][1:]))
    variant("invalid-fallback-index-255", "key index o = 255", "FV1",
            lambda t, wt: wt[0].__setitem__(0, bytes([255]) + wt[0][0][1:]))
    variant("invalid-fallback-index-1", "key index changed from 0 to 1", "FV2",
            lambda t, wt: wt[0].__setitem__(0, bytes([1]) + wt[0][0][1:]))
    variant("invalid-fallback-randomiser", "one bit of the randomiser R_o flipped", "FV2",
            lambda t, wt: wt[0].__setitem__(0, wt[0][0][:1] + bytes([wt[0][0][1] ^ 1]) + wt[0][0][2:]))
    variant("invalid-fallback-other-intent", "payee output changed after signing", "FV2",
            lambda t, wt: t["outputs"][0].__setitem__("value", 45_001))
    variant("invalid-fallback-length", "signature one byte short", "FV1",
            lambda t, wt: wt[0].__setitem__(0, wt[0][0][:-1]))
    variant("invalid-fallback-chain-value", "one chain value of the signature changed", "FV2",
            lambda t, wt: wt[0].__setitem__(0, wt[0][0][:100] + bytes([wt[0][0][100] ^ 1]) + wt[0][0][101:]))

    # A valid signature under another address's leaf, presented for this program
    txb, spentb, witb = fb_build(a, 0, "fallback, other leaf", signer=b)
    out.append(case_json("invalid-fallback-other-leaf", "a valid F3 signature under another address's leaf",
                         txb, spentb, witb, 930_000, {}, "FV3"))
    return out


def carrier_vectors():
    c = [R.SH("Sundial/test/record", bytes([k]), 40) for k in range(5)]
    a1 = R.encode_record_annex(c[0:2])
    a2 = R.encode_record_annex(c[2:3])
    a3 = R.encode_record_annex(c[3:5])
    p2tr = bytes([0x51, 32]) + bytes(32)
    p2wpkh = bytes([0x00, 20]) + bytes(20)
    block = [[(p2tr, [b"sig", a1]), (p2wpkh, [b"sig", b"key", a2])],          # P2WPKH input: not a carrier
             [(A1.script_pubkey, [b"W", b"c", a3]), (p2tr, [b"sig", a2])]]
    order = R.block_records(block)
    assert order == c[0:2] + c[3:5] + c[2:3]
    return [{"name": "block-ordinals",
             "description": "ordinals in block order (transaction, input, position); a P2WPKH annex is ignored",
             "block": [[{"script_pubkey": H(spk), "witness": [H(x) for x in st]} for spk, st in tx] for tx in block],
             "commitments_in_ordinal_order": [H(x) for x in order]},
            {"name": "annex-bad-record-length",
             "description": "a type-0x51 TLV of 39 bytes does not parse",
             "annex": H(bytes([0x50, 0x51, 39]) + bytes(39)), "expected": "error"}]


def address_vectors():
    out = []
    for name, a in ADDRESSES.items():
        e = a.e0 + 3
        out.append({"name": name, "account": WALLET.account, "branch": WALLET.branch, "index": a.idx,
                    "e0": a.e0, "pcode": a.pcode, "two_chains": a.two_chains,
                    "P": a.P, "Lambda": a.Lam, "tier": a.tier, "M_T": a.M, "L": a.L,
                    "fallback_P": H(a.fallback.P), "R_fb": H(a.fallback.R_fb), "B": H(a.B), "sigma": H(a.sigma),
                    "F": H(a.F) if a.F is not None else None, "G": H(a.G), "leaf_script": H(a.S),
                    "program": H(a.program), "script_pubkey": H(a.script_pubkey),
                    "address_regtest": a.address("bcrt"),
                    "key_epoch": e, "key": H(a.key(e))})
    return out


def wallet_vectors():
    entropy = R.SH("Sundial/test/entropy", b"", 128)
    root = R.root_from_entropy(entropy)
    return {"entropy": H(entropy), "root": H(root), "backup_words": R.backup_words(root),
            "backup_machine_form": R.backup_machine_form(root),
            "test_root": H(R.TEST_ROOT), "test_root_backup_words": R.backup_words(R.TEST_ROOT)}


def chain_vector():
    x, sigma = b"\x01" * 40, b"\x02" * 16
    for pos in range(1024):
        x = R.step("SE2/f", x, sigma, pos)
    return {"tag": "SE2/f", "start": H(b"\x01" * 40), "sigma": H(sigma), "positions": "0..1023", "result": H(x)}


def main():
    vectors = {
        "comment": ("Sundial draft test vectors, generated by make_vectors.py from sundial_ref.py. Placeholders: "
                    f"witness version {R.WITNESS_VERSION_D}, leaf versions 0xC6 and 0xC8, control bytes 0xC7 and "
                    "0xC9, annex TLV type 0x51. Test roots and txids only: never fund these addresses."),
        "chain_step": chain_vector(),
        "bech32m_check": {"hrp": "bc", "version": 1,
                          "program": "751e76e8199196d454941c45d1b3a323f1433bd6751e76e8199196d454941c45d1b3a323f1433bd6",
                          "address": "bc1pw508d6qejxtdg4y5r3zarvary0c5xw7kw508d6qejxtdg4y5r3zarvary0c5xw7kt5nd6y"},
        "wallet": wallet_vectors(),
        "addresses": address_vectors(),
        "spends": spend_vectors() + fallback_vectors(),
        "carrier": carrier_vectors(),
        "reorgs": reorg_vectors(),
    }
    path = os.path.join(HERE, "vectors.json")
    with open(path, "w", encoding="ascii") as fh:
        json.dump(vectors, fh, indent=1)
        fh.write("\n")
    n = len(vectors["spends"])
    valid = sum(1 for v in vectors["spends"] if v["expected"] == "valid")
    print(f"wrote {path}: {n} spend vectors ({valid} valid, {n - valid} invalid), "
          f"{len(vectors['addresses'])} addresses, {len(vectors['carrier'])} carrier vectors, "
          f"{len(vectors['reorgs'])} reorganisation vectors "
          f"({sum(len(r['checks']) for r in vectors['reorgs'])} checks)")


if __name__ == "__main__":
    main()
