"""Replays vectors.json against sundial_ref.py. Exits with status 1 if any vector fails.

Run: python3 -I check_vectors.py
"""

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("sundial_ref", os.path.join(HERE, "sundial_ref.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)

FAILURES = []
COUNT = [0]


def check(name, ok, detail=""):
    COUNT[0] += 1
    if not ok:
        FAILURES.append(name)
        print(f"  FAIL  {name} {detail}")


def b(x):
    return bytes.fromhex(x)


def main():
    with open(os.path.join(HERE, "vectors.json"), encoding="ascii") as fh:
        v = json.load(fh)

    cs = v["chain_step"]
    x, sigma = b(cs["start"]), b(cs["sigma"])
    for pos in range(1024):
        x = R.step(cs["tag"], x, sigma, pos)
    check("chain_step", x.hex() == cs["result"])

    bc = v["bech32m_check"]
    check("bech32m_check", R.segwit_address(bc["hrp"], bc["version"], b(bc["program"])) == bc["address"])

    wv = v["wallet"]
    root = R.root_from_entropy(b(wv["entropy"]))
    check("wallet root", root.hex() == wv["root"])
    check("wallet backup words", R.backup_words(root) == wv["backup_words"])
    check("wallet backup restore", R.backup_restore(wv["backup_words"]) == root)
    bad = list(wv["backup_words"])
    bad[5] ^= 1
    try:
        R.backup_restore(bad)
        check("wallet backup checksum", False, "a changed word was accepted")
    except ValueError:
        check("wallet backup checksum", True)
    check("wallet machine form", R.backup_machine_form(root) == wv["backup_machine_form"]
          and len(wv["backup_machine_form"]) == 75)
    check("test root backup", R.backup_words(b(wv["test_root"])) == wv["test_root_backup_words"])

    wallet = R.Wallet(b(wv["test_root"]))
    for a in v["addresses"]:
        addr = wallet.new_address(a["index"], a["e0"], a["pcode"], a["two_chains"])
        fields = {"B": addr.B, "sigma": addr.sigma, "G": addr.G, "leaf_script": addr.S, "program": addr.program,
                  "script_pubkey": addr.script_pubkey, "fallback_P": addr.fallback.P, "R_fb": addr.fallback.R_fb,
                  "key": addr.key(a["key_epoch"])}
        ok = all(val.hex() == a[k] for k, val in fields.items())
        ok = ok and ((addr.F.hex() if addr.F is not None else None) == a["F"])
        ok = ok and addr.address("bcrt") == a["address_regtest"]
        ok = ok and (addr.P, addr.Lam, addr.tier, addr.M, addr.L) == (a["P"], a["Lambda"], a["tier"], a["M_T"], a["L"])
        check(f"address {a['name']}", ok)

    for s in v["spends"]:
        tx = {"version": s["tx"]["version"], "locktime": s["tx"]["locktime"],
              "inputs": [{"txid": b(i["txid"]), "vout": i["vout"], "sequence": i["sequence"]} for i in s["tx"]["inputs"]],
              "outputs": [{"value": o["value"], "script_pubkey": b(o["script_pubkey"])} for o in s["tx"]["outputs"]]}
        spent = [{"amount": x["amount"], "script_pubkey": b(x["script_pubkey"])} for x in s["spent"]]
        wit = [[b(e) for e in st] for st in s["witnesses"]]
        records = {(r["height"], r["ordinal"]): b(r["commitment"]) for r in s["records"]}
        got = R.validate_transaction(tx, spent, wit, s["height"], records)
        check(f"spend {s['name']}", got == s["expected"], f"expected {s['expected']}, got "
              f"{R.explain_transaction(tx, spent, wit, s['height'], records)}")

    for c in v["carrier"]:
        if "block" in c:
            block = [[(b(i["script_pubkey"]), [b(e) for e in i["witness"]]) for i in tx] for tx in c["block"]]
            check(f"carrier {c['name']}", [x.hex() for x in R.block_records(block)] == c["commitments_in_ordinal_order"])
        else:
            try:
                R.parse_record_annex(b(c["annex"]))
                check(f"carrier {c['name']}", False, "parsed")
            except ValueError:
                check(f"carrier {c['name']}", c["expected"] == "error")

    for r in v["reorgs"]:
        tx = {"version": r["tx"]["version"], "locktime": r["tx"]["locktime"],
              "inputs": [{"txid": b(i["txid"]), "vout": i["vout"], "sequence": i["sequence"]} for i in r["tx"]["inputs"]],
              "outputs": [{"value": o["value"], "script_pubkey": b(o["script_pubkey"])} for o in r["tx"]["outputs"]]}
        spent = [{"amount": x["amount"], "script_pubkey": b(x["script_pubkey"])} for x in r["spent"]]
        wit = [[b(e) for e in st] for st in r["witnesses"]]
        branches = {k: {(x["height"], x["ordinal"]): b(x["commitment"]) for x in recs} for k, recs in r["branches"].items()}
        ok = True
        for c in r["checks"]:
            records = branches[c["branch"]]
            if c["kind"] == "block":
                # validity at the inclusion height, on that branch, from the blocks below it (rule R1) ...
                below = {key: x for key, x in records.items() if key[0] < c["height"]}
                got = R.validate_transaction(tx, spent, wit, c["height"], below)
                # ... and unchanged once later blocks exist (rule R2)
                ok = ok and R.validate_transaction(tx, spent, wit, c["height"], records) == got
            else:
                got = R.mempool_recheck(tx, spent, wit, c["height"], records)
            if got != c["expected"]:
                ok = False
                print(f"    {c['branch']} {c['kind']} {c['height']}: expected {c['expected']}, got {got}")
        ok = ok and tuple(r["window"]) == R.spend_window(R.parse_hash_witness(wit[0][0])["pcode"],
                                                         R.parse_hash_witness(wit[0][0])["h_r"])
        check(f"reorg {r['name']}", ok)

    n_spend = len(v["spends"])
    print(f"{COUNT[0] - len(FAILURES)} of {COUNT[0]} checks pass ({n_spend} spend vectors, "
          f"{sum(1 for s in v['spends'] if s['expected'] == 'valid')} valid, {len(v['reorgs'])} reorganisation vectors with "
          f"{sum(len(r['checks']) for r in v['reorgs'])} checks)")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
