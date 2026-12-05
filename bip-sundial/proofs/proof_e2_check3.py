"""proof_e2_check3.py: independent checks for PROOF-E2-CHECK3.md (hostile check of PROOF-E2.md revision 3 and
PROOF-E2-QROM.md revision 1).

Run: python3 -I proof_e2_check3.py   (standard library only; output kept in proof_e2_check3.out)

Sections:
  C1  Cost table rebuilt from an explicit byte-level serialisation of a 1-input, 2-output transaction
      (non-witness bytes x 4 + witness bytes, BIP-141), not from the 41 + w/4 shortcut the authors use.
  C2  Quantum crossovers of PROOF-E2-QROM.md recomputed from closed forms (not by bisection), and the
      classical table of PROOF-E2.md 4.3 recomputed term by term.
  C3  Record-hash domain: byte(n) admits n up to 255, so one Hc call can carry 255 member fields, not 64.
      Effect on eps_S and on every crossover if S is not restricted to well-formed inputs with n <= 64.
  C4  Lemma L (per-key counter mask) on a larger toy than the authors' T2: three-field inputs (r up to 3),
      four keys with two sharing a slot (m = 2), two published owner commitments with three keys each,
      every exposure order. The view's law (equality pattern of iid table reads) must depend only on the
      exposed keys. The revision-2 joint mask is run on the same toy as a control.
  C5  Key points with two hidden components (f, g) under point masking, exposed one component at a time.
  C6  Theorem 2 case counts recomputed with an explicit block-by-block adversary.
  C7  Small arithmetic: K, single-chain savings.
"""
import itertools
import math

OK = []


def check(label, cond):
    print(("  PASS  " if cond else "  FAIL  ") + label)
    OK.append(bool(cond))


def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


# ------------------------------------------------------------------ C1
def compact_size(n):
    assert n < 0xFD
    return 1


def tx_weight(witness_items, prog_len_out, n_out=2):
    """1-input, n_out-output segwit transaction; witness_items = sizes of the spend input's witness elements."""
    nonwit = 4                                   # version
    nonwit += 1                                  # input count
    nonwit += 32 + 4 + 1 + 4                     # outpoint, empty scriptSig length, sequence
    nonwit += 1                                  # output count
    spk = 1 + 1 + prog_len_out                   # OP_n, push opcode, program
    nonwit += n_out * (8 + compact_size(spk) + spk)
    nonwit += 4                                  # locktime
    wit = 2                                      # marker and flag
    wit += compact_size(len(witness_items)) + sum(compact_size(s) + s for s in witness_items)
    return 4 * nonwit + wit


def input_vb(witness_items):
    return (4 * (32 + 4 + 1 + 4) + compact_size(len(witness_items)) + sum(1 + s for s in witness_items)) / 4


def c1():
    print("C1  cost table from byte-level serialisation (n_v = 40, batch-100 registration allowance)")
    carrier = 10.5 + 352 + 43 + 1.5
    reg = 40 / 4 + carrier / 100
    nv = 40
    rows = {
        "P2TR key path": ([64], 32, (57.50, 57.50, 154.00)),
        "O, two chains": ([2 * nv + 5, 2 * nv + 4, 33], 32, (92.50, 106.57, 203.07)),
        "O, single chain": ([nv + 5, nv + 4, 33], 32, (72.50, 86.57, 183.07)),
        "D32, two chains": ([2 * nv + 9, 33], 32, (72.25, 86.32, 182.82)),
        "D32, single chain": ([nv + 9, 33], 32, (62.25, 76.32, 172.82)),
        "D40, two chains": ([2 * nv + 9, 41], 40, (74.25, 88.32, 200.82)),
        "D40, single chain": ([nv + 9, 41], 40, (64.25, 78.32, 190.82)),
    }
    allok = True
    for name, (items, prog, review) in rows.items():
        w = tx_weight(items, prog)
        inp = input_vb(items)
        r = 0 if name.startswith("P2TR") else reg
        tot = w / 4 + r
        mine = (inp, inp + r, tot)
        good = all(abs(a - b) < 0.006 for a, b in zip(mine, review))
        allok &= good
        print(f"    {name:18s} weight {w:4d}  input {inp:6.2f}  +reg {inp + r:6.2f}  1in2out {tot:7.2f}  "
              f"({100 * (tot / 154 - 1):+5.1f} %)  review {review}  {'same' if good else 'DIFFERENT'}")
    check("every row of the review's table reproduced from explicit serialisation", allok)
    print(f"    registration allowance at batch 100: {reg:.2f} vB; carried alone: {40 / 4 + carrier:.2f} vB")


# ------------------------------------------------------------------ C2
NE = 144 * (262_144 // 40)
LOG_NE = lg(NE)


def own_crossing(n, m, fields=64, two_call=False):
    """Q* where sqrt(eps_G) + 2 Q sqrt(eps_S) = 1, keeping the terms linear in Q (the others are negligible
    at these Q and are added back in the final bisection check)."""
    k = 4 if two_call else 1
    a = 2 * math.sqrt(fields * m * 2.0 ** -n)                      # hiding, per Q
    b2 = 8 * k * (m * 2.0 ** -n + 64 * NE * 2.0 ** -320)           # chain + record, per Q^2
    return -lg(a + math.sqrt(b2))


def full_bound(Q, n, m, NT=0.0, b=256, NI=2.0 ** 44, fields=64):
    eS = fields * m * 2.0 ** -n
    eG = (fields * m * Q * 2.0 ** -n + 8 * (Q + 1) ** 2 * (m * 2.0 ** -n + 64 * NE * 2.0 ** -320 + NT * 2.0 ** -b)
          + 216 * (Q + NI + 2) ** 3 * 2.0 ** -512)
    return (math.sqrt(eG) + 2 * Q * math.sqrt(eS)) ** 2


def bisect(fn):
    lo, hi = 60.0, 300.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if fn(2.0 ** mid) >= 1 else (mid, hi)
    return lo


def c2():
    print("C2  crossovers of PROOF-E2-QROM.md, closed form against the full bound")
    claims = {(256, 2): 123.27, (320, 2): 145.57, (320, 1): 145.58}
    allok = True
    for (n, m), claim in claims.items():
        cf = own_crossing(n, m)
        bs = bisect(lambda Q: full_bound(Q, n, m))
        allok &= abs(cf - claim) < 0.01 and abs(bs - claim) < 0.01
        print(f"    n = {n}, m = {m}: closed form 2^{cf:.3f}, full bound 2^{bs:.3f}, file says 2^{claim}")
    for nt, b, claim in ((36, 320, 140.50), (44, 320, 136.50), (36, 256, 108.50), (44, 256, 104.50)):
        bs = bisect(lambda Q: full_bound(Q, 320, 2, NT=2.0 ** nt, b=b))
        allok &= abs(bs - claim) < 0.01
        print(f"    n_v = 40, b = {b}, N_T' = 2^{nt}: total crosses 1 at 2^{bs:.3f} (file: 2^{claim})")
    v = full_bound(2.0 ** 128, 320, 2)
    print(f"    n_v = 40, E2's own terms at Q = 2^128: 2^{lg(v):.2f} (file: 2^-35.1); with the 40-byte tree at budget "
          f"II: 2^{lg(full_bound(2.0 ** 128, 320, 2, NT=2.0 ** 44, b=320)):.2f} (file: 2^-17.0)")
    check("every QROM crossover and Q = 2^128 figure reproduced", allok and abs(lg(v) + 35.1) < 0.1)
    # classical table, PROOF-E2.md 4.3
    K = 2 * 1023 + 1023 + 3
    cl_ok = True
    for (na, nt, ni), lab in (((32, 36, 40), "I"), ((40, 44, 44), "II")):
        for nv, b in ((32, 256), (40, 256), (40, 320)):
            n = 8 * nv
            for ql in (64, 128):
                q = 2.0 ** ql
                own = (2 * (1 + 2 + 1 + 64) * q * 2.0 ** -n + 64 * q * NE * 2.0 ** -320 + (q + 2.0 ** ni) ** 2
                       * 2.0 ** -513 + 2.0 ** (3 * na - 257) + (2.0 ** na * K) ** 2 * 2.0 ** -(n + 1))
                tot = own + q * 2.0 ** nt * 2.0 ** -b + 2.0 ** (2 * nt) * 2.0 ** -(b + 1)
                print(f"    classical budget {lab}, n_v = {nv}, b = {b}, q = 2^{ql}: own 2^{lg(own):6.1f}, "
                      f"total 2^{lg(tot):6.1f}")
                table = {("I", 32, 256, 64): (-161.0, -156.0), ("I", 32, 256, 128): (-120.9, -92.0),
                         ("I", 40, 256, 64): (-161.0, -156.0), ("I", 40, 256, 128): (-161.0, -92.0),
                         ("I", 40, 320, 64): (-161.0, -161.0), ("I", 40, 320, 128): (-161.0, -156.0),
                         ("II", 32, 256, 64): (-137.0, -137.0), ("II", 32, 256, 128): (-120.9, -84.0),
                         ("II", 40, 256, 64): (-137.0, -137.0), ("II", 40, 256, 128): (-137.0, -84.0),
                         ("II", 40, 320, 64): (-137.0, -137.0), ("II", 40, 320, 128): (-137.0, -137.0)}
                t_own, t_tot = table[(lab, nv, b, ql)]
                cl_ok &= abs(lg(own) - t_own) < 0.06 and abs(lg(tot) - t_tot) < 0.06
    check("classical table of PROOF-E2.md 4.3 reproduced (K = 3072)", cl_ok)


# ------------------------------------------------------------------ C3
def c3():
    print("C3  record-hash domain: byte(n) allows up to 255 member fields per Hc input")
    for n, label in ((256, "n_v = 32"), (320, "n_v = 40")):
        a64 = own_crossing(n, 2, 64)
        a255 = own_crossing(n, 2, 255)
        hid64 = -lg(2 * math.sqrt(64 * 2 * 2.0 ** -n))
        hid255 = -lg(2 * math.sqrt(255 * 2 * 2.0 ** -n))
        print(f"    {label}: hiding term alone 2^{hid64:.2f} with 64 fields, 2^{hid255:.2f} with 255; "
              f"E2's own terms 2^{a64:.2f} -> 2^{a255:.2f}")
    check("n_v = 40 verdict unchanged with 255 fields (own terms still >= 2^128)", own_crossing(320, 2, 255) >= 128)
    check("n_v = 32 verdict unchanged with 255 fields (own terms still < 2^128)", own_crossing(256, 2, 255) < 128)


# ------------------------------------------------------------------ C4
def keys_in(x, keys):
    return frozenset(k for k, (slot, val) in keys.items() if x[slot] == val)


def mask_new(x, keys, opened):
    inside = keys_in(x, keys)
    s = len(inside & opened)
    return ("H", x) if s == len(inside) else ("W", x, s)


def mask_old(x, keys, opened):
    return ("R", x) if keys_in(x, keys) - opened else ("H", x)


def pattern(reads):
    seen, out = {}, []
    for e in reads:
        seen.setdefault(e, len(seen))
        out.append(seen[e])
    return tuple(out)


def c4():
    print("C4  Lemma L toy: 3 slots x 3 values, keys a (slot 0), b (slot 1), c and d (slot 2, m = 2),")
    print("    owner commitments H(a, b, c) and H(a, b, d) published at the start, every exposure order, adversary")
    print("    reads every point in every phase")
    V = 3
    pts = list(itertools.product(range(V), repeat=3))
    names = ("a", "b", "c", "d")
    res = {}
    for rule_name, rule in (("NEW", mask_new), ("OLD", mask_old)):
        dependent, groups_n, off_s = 0, 0, True
        for order in itertools.permutations(names):
            phases = [frozenset(order[:k]) for k in range(len(order) + 1)]
            for p in range(len(phases)):
                groups = {}
                for a, b, c, d in itertools.product(range(V), repeat=4):
                    if c == d:
                        continue
                    keys = {"a": (0, a), "b": (1, b), "c": (2, c), "d": (2, d)}
                    reads = [("H", (a, b, c)), ("H", (a, b, d))]
                    for q in range(p + 1):
                        for x in pts:
                            e = rule(x, keys, phases[q])
                            reads.append(e)
                            if rule_name == "NEW" and not (keys_in(x, keys) - phases[q]) and e != ("H", x):
                                off_s = False
                    exposed = tuple(sorted((k, keys[k][1]) for k in phases[p]))
                    groups.setdefault(exposed, set()).add(pattern(reads))
                groups_n += len(groups)
                dependent += sum(1 for v in groups.values() if len(v) > 1)
        res[rule_name] = (dependent, groups_n, off_s)
        print(f"    {rule_name}: {dependent} of {groups_n} (order, phase, exposed values) groups have a view law "
              f"that depends on a hidden key")
    check("NEW mask: view law depends only on exposed keys, r up to 3, every order (Lemma L instance)",
          res["NEW"][0] == 0)
    check("NEW mask equals H outside S on this toy (Lemma H hypothesis)", res["NEW"][2])
    check("OLD joint mask leaks on the same toy (control)", res["OLD"][0] > 0)


# ------------------------------------------------------------------ C5
def c5():
    print("C5  key point (f, g) masked as one point while either component is hidden; f exposed first, then g")
    V = 4
    pts = list(itertools.product(range(V), repeat=2))
    dependent = 0
    for order in (("f", "g"), ("g", "f")):
        phases = [frozenset(order[:k]) for k in range(3)]
        for p in range(3):
            groups = {}
            for f, g in itertools.product(range(V), repeat=2):
                kp = (f, g)
                reads = []
                for q in range(p + 1):
                    exposed_point = phases[q] == {"f", "g"}
                    for x in pts:
                        if x == kp:
                            reads.append(("KEY",) if exposed_point else ("R", x))
                        else:
                            reads.append(("H", x))
                ex = tuple(sorted((k, {"f": f, "g": g}[k]) for k in phases[p]))
                groups.setdefault(ex, set()).add(pattern(reads))
            dependent += sum(1 for v in groups.values() if len(v) > 1)
    check(f"partial exposure of a key point leaks nothing ({dependent} dependent groups)", dependent == 0)


# ------------------------------------------------------------------ C6
def c6():
    print("C6  Theorem 2: explicit block-by-block adversary (omits the spend unless every block of an L2 interval "
          "would hold it)")
    e = 10
    cases = deadline_mismatch = r2_fail = 0
    for P in (6, 12, 36, 144):
        for M in (3, 6, 20, 50, 100):
            if M > P - 3:
                continue
            lo, hi = (e + 1) * P + M, (e + 2) * P - 1
            for C in range(1, P + 1):
                for t in range((e + 1) * P + M - 1, (e + 2) * P - 1):
                    included = False
                    h = t
                    # the adversary omits the spend at each height; L2 forces inclusion at the last height of a
                    # C-interval on which the spend stays valid
                    while h < t + C:
                        h += 1
                        if not (lo <= h <= hi):
                            break
                    else:
                        included = True
                    cases += 1
                    deadline_mismatch += included != (t + C <= hi)
                    if C <= P - M and not included:
                        r2_fail += 1
    print(f"    {cases:,} cases; revision 2's statement fails in {r2_fail:,}")
    check("80,946 cases, deadline condition exact, 33,403 failures of revision 2's Theorem 2",
          cases == 80_946 and deadline_mismatch == 0 and r2_fail == 33_403)


# ------------------------------------------------------------------ C7
def c7():
    print("C7  small arithmetic")
    K1 = 1 + (1023 + 1) + (1 * 1023 + 1) + 1023
    K4 = 1 + (255 + 1) + (4 * 255 + 1) + 255
    print(f"    K = 1 + (L+1) + (Lambda L + 1) + L: {K1} (Lambda = 1), {K4} (Lambda = 4); proof_e2_r3.py uses 3071")
    check("K = 3072 as in the note; proof_e2_r3.py's 3071 is off by one (no visible effect)", max(K1, K4) == 3072)
    for nv in (32, 40):
        o2, o1 = 41 + (1 + (1 + 2 * nv + 5) + (1 + 2 * nv + 4) + 34) / 4, 41 + (1 + (1 + nv + 5) + (1 + nv + 4) + 34) / 4
        print(f"    n_v = {nv}: format O saves {o2 - o1:.1f} vB with one chain = 2 n_v witness bytes "
              f"(n_v bytes of A and n_v bytes of S), not 'n_v / 2 bytes of A and of S'")
    check("single-chain saving in format O is n_v / 2 vB (20 vB at n_v = 40)", o2 - o1 == 20.0)


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    c7()
    print(f"\n{sum(OK)} of {len(OK)} checks pass")
