"""Checks for PROOF-E2.md revision 6 and PROOF-E2-QROM.md revision 4 (answers to PROOF-E2-CHECK4.md).

Run with `python3 -I proof_e2_r6.py` (standard library only). Exhaustive toys are small instances, not proofs;
Y2 restates the validity rules as arithmetic, so it shows which conditions are sufficient, not that the model is right.

  Y1  Finding 11: the classical hiding group with W10 (one assumption for items 3 and 4) and without it (a union over
      e_0 in both items); an exact toy in which a wallet that reads its new chain values to pick e_0 reaches the
      factor L, while every rule of the W10 kind stays at 1/N.
  Y2  Finding 13: Theorem 2's observable form. With h_b <= h_view + W the margin-W rule is never wrong; with one more
      withheld block it is wrong in some case; the W = 0 rule ("check the network's height") is wrong in some case for
      every amount of withholding >= 1.
  Y3  Finding 9 (a, c): the tie rule of G_det. Answering H at a point that is both an exposed and an unexposed owner
      point leaks the hidden value; answering the exposed label's value does not. |T(X)| per field is one target set
      outside B_coll and m of them on it.
  Y4  Finding 7 and 15: the quantum bound recomputed from the printed formulas; B(Q)/Q is log-convex in log Q on every
      row (so the per-query maximum is at an endpoint); the b = 256 rows per model at n_v = 32.
  Y5  Finding 14 and 15: cross-references between the two notes are in sync (no stale phrases).
"""
import itertools
import math
import os
from fractions import Fraction

RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
BUDGETS = {"I": (2.0 ** 32, 2.0 ** 36, 2.0 ** 40), "II": (2.0 ** 40, 2.0 ** 44, 2.0 ** 44)}


# ---------------------------------------------------------------- Y1
def y1():
    print("Y1  finding 11: one wallet assumption (W10) for items 3 and 4 of 4.2")
    q = 2.0 ** 128
    m = 2
    vals = {}
    for n in (256, 320):
        with_w10 = m * (q + 2 * q + q + 64 * q) * 2.0 ** -n
        no_w10_one = m * (q + 2 * q + L_MAX * q + 64 * L_MAX * q) * 2.0 ** -n
        no_w10_two = m * (q + 2 * q + q + 64 * L_MAX * q) * 2.0 ** -n
        rev5_one = m * (q + 2 * q + L_MAX * q + 64 * q) * 2.0 ** -n
        vals[n] = (lg(with_w10), lg(no_w10_one), lg(no_w10_two), lg(rev5_one))
        print(f"    n_v = {n // 8}, q = 2^128: with W10 (both variants) 2^{lg(with_w10):.1f}; revision 5 (L on item 3 only, "
              f"one chain) 2^{lg(rev5_one):.1f}; union over e_0 in items 3 and 4: one chain 2^{lg(no_w10_one):.1f}, "
              f"two chains 2^{lg(no_w10_two):.1f}")
    check("with W10 the hiding group is 2^-120.9 (n_v = 32) and 2^-184.9 (n_v = 40) in both chain variants",
          abs(vals[256][0] + 120.9) < 0.05 and abs(vals[320][0] + 184.9) < 0.05)
    check("without W10 for e_0 (union in items 3 and 4): 2^-111.0 at n_v = 32, 2^-175.0 at n_v = 40 (the checker's 'about -111')",
          abs(vals[256][1] + 111.0) < 0.05 and abs(vals[256][2] + 111.0) < 0.05 and abs(vals[320][1] + 175.0) < 0.05)

    # Exact toy. Single chain, Lambda = 1, so the key point of index i is (sigma, e', g_{i+1}). In G_det the chain
    # values are independent uniform V entries. The adversary has called (sigma, e', x) before creation; the owner then
    # picks e_0 with i = e' - e_0 in [0, L). Hit iff g_{i+1} = x.
    N, L = 5, 3
    x = 0
    tuples = list(itertools.product(range(N), repeat=L))
    # W10-type rules: e_0 (equivalently i) is a function of public data only; enumerate every function of the
    # adversary's point x and a public coin c in {0, 1} (that is the view), i.e. every map (x, c) -> i.
    worst_w10 = Fraction(0)
    for rule in itertools.product(range(L), repeat=N * 2):
        p = Fraction(0)
        for c in (0, 1):
            i = rule[x * 2 + c]
            hits = sum(1 for g in tuples if g[i] == x)
            p += Fraction(hits, len(tuples)) / 2
        worst_w10 = max(worst_w10, p)
    # A rule that reads the new chain values: pick an index whose g equals x if one exists.
    hits = sum(1 for g in tuples if x in g)
    reading = Fraction(hits, len(tuples))
    exact = 1 - Fraction(N - 1, N) ** L
    print(f"    toy N = {N}, L = {L}: worst rule of the W10 kind {worst_w10} (= 1/N), "
          f"rule reading the chain values {reading} (= 1 - (1 - 1/N)^L = {float(exact):.3f}, L/N = {L / N:.3f})")
    check("toy: every e_0 rule that reads only public data hits with probability exactly 1/N", worst_w10 == Fraction(1, N))
    check("toy: a wallet that reads its new chain values to pick e_0 reaches about L/N (the factor L is real without W10)",
          reading == exact and reading > Fraction(L - 1, N))


# ---------------------------------------------------------------- Y2
def y2():
    print("Y2  finding 13: Theorem 2 with an unobservable h_b and an observable margin W")
    cases = 0
    wrong_w = {}          # W -> number of wrong claims with withholding d <= W
    wrong_next = {}       # W -> number of wrong claims with withholding d = W + 1
    wrong_zero = {}       # d -> number of wrong claims of the W = 0 rule with withholding d
    claimed_w = {}
    for P in (6, 12, 24, 36, 72, 144):
        for M in sorted({3, 6, 10, 20, 50, 100, P - 3}):
            if M > P - 3 or M < 1:
                continue
            start, end = P + M, 2 * P - 1          # e = 0: valid heights [(e+1)P + M, (e+2)P - 1]
            valid = set(range(start, end + 1))
            for C in range(1, min(P, 12) + 1):
                for h_view in range(P - 2, end + 2):
                    for d in range(-2, 8):
                        h_b = h_view + d
                        if h_b < 0:
                            continue
                        # truth from validity sets (L2): some h' >= h_b with (h', h' + C] all valid
                        truth = any(all(h in valid for h in range(hp + 1, hp + C + 1))
                                    for hp in range(h_b, end + 1))
                        cases += 1
                        for W in range(0, 6):
                            rule = max(h_view + W, start - 1) + C <= end
                            if rule:
                                claimed_w[W] = claimed_w.get(W, 0) + 1
                            if rule and not truth:
                                if d <= W:
                                    wrong_w[W] = wrong_w.get(W, 0) + 1
                                elif d == W + 1:
                                    wrong_next[W] = wrong_next.get(W, 0) + 1
                            if W == 0 and d >= 1 and rule and not truth:
                                wrong_zero[d] = wrong_zero.get(d, 0) + 1
    print(f"    {cases:,} (P, M, C, h_view, withheld d) cases, e = 0, d from -2 to 7")
    for W in range(0, 6):
        print(f"    margin W = {W}: claims {claimed_w.get(W, 0):,}; wrong with d <= W: {wrong_w.get(W, 0)}; "
              f"wrong with d = W + 1: {wrong_next.get(W, 0):,}")
    print("    W = 0 rule ('check the network height') wrong cases by withheld d: "
          + ", ".join(f"d = {d}: {wrong_zero.get(d, 0):,}" for d in range(1, 8)))
    check("the margin-W rule is never wrong while at most W final-chain blocks are unseen (W = 0 .. 5)",
          all(wrong_w.get(W, 0) == 0 for W in range(6)))
    check("with W + 1 unseen blocks the margin-W rule is wrong in some case (W = 0 .. 5): W is load-bearing",
          all(wrong_next.get(W, 0) > 0 for W in range(6)))
    check("the W = 0 rule is wrong in some case for every withholding d = 1 .. 7",
          all(wrong_zero.get(d, 0) > 0 for d in range(1, 8)))
    # the closed form equals the brute-force truth (L3 is exactly the condition, given L2 as modelled)
    ok = True
    for P, M, C in ((6, 3, 3), (144, 20, 7), (36, 10, 12)):
        start, end = P + M, 2 * P - 1
        valid = set(range(start, end + 1))
        for h_b in range(0, end + 3):
            truth = any(all(h in valid for h in range(hp + 1, hp + C + 1)) for hp in range(h_b, end + 1))
            ok &= truth == (max(h_b, start - 1) + C <= end)
    check("L3 in closed form, max(h_b, (e+1)P + M - 1) + C <= (e+2)P - 1, equals the validity-set truth (sample rows)", ok)


# ---------------------------------------------------------------- Y3
def y3():
    print("Y3  finding 9: tie rule of G_det and the size of T(X)")
    # Item-1 pattern, classically. Addresses A and B share salt and position. A's chain value x is exposed, B's z is
    # hidden. The non-owner call at (x, sigma, pos) is an exposed owner point (of A) and, iff z = x, also an unexposed
    # one (of B). Values: H(x) and V_A (A's next value) uniform in a small domain.
    N = 4
    x = 0
    def view_dist(rule):
        # distribution of the answer given z, over H(x), V_A uniform
        out = {}
        for z in range(N):
            d = {}
            for h, va in itertools.product(range(N), repeat=2):
                if rule == "H if also unexposed":
                    ans = h if z == x else va
                else:  # revision 6: the exposed label's value, whatever else x is
                    ans = va
                key = (ans, va)  # the adversary also knows V_A (it is A's exposed next value)
                d[key] = d.get(key, 0) + 1
            out[z] = d
        return out
    leak_old = len({tuple(sorted(v.items())) for v in view_dist("H if also unexposed").values()}) > 1
    leak_new = len({tuple(sorted(v.items())) for v in view_dist("exposed value").values()}) > 1
    print(f"    answering H when x is also B's unexposed point: view depends on z: {leak_old}; "
          f"answering A's exposed value: {leak_new}")
    check("tie rule: answering by the exposed label keeps the view independent of the hidden value (Fact D on every branch)",
          leak_old and not leak_new)
    # |T(X)|: a field (kappa, sigma, e) and the m = 2 keys of the addresses with salt sigma at epoch e.
    max_off, max_on = 0, 0
    for k1, k2, f in itertools.product(range(N), repeat=3):
        matched = (f == k1) + (f == k2)
        if k1 == k2:
            max_on = max(max_on, matched)
        else:
            max_off = max(max_off, matched)
    print(f"    target sets matched by one field: at most {max_off} with distinct keys, {max_on} with equal keys (B_coll)")
    check("|T(X)| <= 64 N_e outside B_coll, 64 m N_e on it (Lemma C as corrected)", max_off == 1 and max_on == 2)
    q = 2.0 ** 128
    print(f"    B_rec at q = 2^128: 64 q N_e 2^-320 = 2^{lg(64 * q * N_E * 2.0 ** -320):.1f}; "
          f"unconditional 64 m q N_e 2^-320 = 2^{lg(128 * q * N_E * 2.0 ** -320):.1f}")


# ---------------------------------------------------------------- Y4
def make_bound(model, chains, nv, bud, b, own=False):
    n = 8 * nv
    NA, NT, NI = BUDGETS[bud]
    m = 2
    if model == "SP":
        eS = 64 * m * 2.0 ** -n
    else:
        leaf = NA * 2.0 ** (-2 * n) if chains == 2 else NA * 2.0 ** -n
        eS = max(64 * m * L_MAX * 2.0 ** -n, leaf)
    tree = 0.0 if own else NT * 2.0 ** -b
    inner = (NT ** 2 * 2.0 ** -(b + 1)) if (model == "AC" and not own) else 0.0
    consts = NA ** 3 * 2.0 ** -257
    if model == "SP":
        consts += (NA * K_ADDR) ** 2 * 2.0 ** -(n + 1)
        if not own:
            consts += NT ** 2 * 2.0 ** -(b + 1)
    else:
        J = NA * 2.0 ** 24 * L_MAX + NA * K_ADDR
        consts += J ** 2 * 2.0 ** -(n + 1)

    def B(Q):
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * 2.0 ** -n + 64 * N_E * 2.0 ** -320 + tree)
              + 216 * (Q + NI + 2) ** 3 * 2.0 ** -512 + inner)
        return (math.sqrt(eG) + 2 * Q * math.sqrt(eS)) ** 2 + consts
    return B


def crossover(B):
    lo, hi = 0.0, 400.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if B(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def y4():
    print("Y4  findings 7 and 15: the displayed quantum bound, log-convexity of B(Q)/Q, the b = 256 rows")
    rows = [(mo, ch) for mo, ch in (("SP", 2), ("AC", 2), ("AC", 1))]
    convex_ok = True
    endpoint_ok = True
    table = {}
    for mo, ch in rows:
        for nv in (32, 40):
            for bud in ("I", "II"):
                for b, own in ((256, False), (320, False), (320, True)):
                    B = make_bound(mo, ch, nv, bud, b, own)
                    f = lambda t: lg(B(2.0 ** t)) - t   # log2(B(Q)/Q) at Q = 2^t
                    h = 0.25
                    ts = [i * h for i in range(int(128 / h) + 1)]
                    ys = [f(t) for t in ts]
                    for i in range(1, len(ys) - 1):
                        if ys[i - 1] - 2 * ys[i] + ys[i + 1] < -1e-9:
                            convex_ok = False
                    grid_max = max(ys)
                    if abs(grid_max - max(ys[0], ys[-1])) > 1e-12:
                        endpoint_ok = False
                    table[(mo, ch, nv, bud, b, own)] = (crossover(B), lg(B(2.0 ** 128)), max(ys[0], ys[-1]))
    check("log2(B(Q)/Q) is convex in log2 Q on every row (second differences >= 0 on a 1/4 grid)", convex_ok)
    check("so its maximum over 1 <= Q <= 2^128 is at an endpoint on every row", endpoint_ok)
    print("    b = 256 (formats O, D32), crossover budget I / II:")
    for mo, ch in rows:
        for nv in (32, 40):
            a = table[(mo, ch, nv, "I", 256, False)][0]
            c = table[(mo, ch, nv, "II", 256, False)][0]
            print(f"      {mo} {ch} chain{'s' if ch == 2 else ''}, n_v = {nv}: 2^{a:.4f} / 2^{c:.4f}")
    a1 = table[("AC", 1, 32, "I", 256, False)][0]
    a2 = table[("AC", 1, 32, "II", 256, False)][0]
    s1 = table[("SP", 2, 32, "I", 256, False)][0]
    s2 = table[("SP", 2, 32, "II", 256, False)][0]
    check("b = 256, n_v = 32: SP 2^108.50 / 2^104.50 but AC one chain 2^108.27 / 2^104.27 (the row must be given per model)",
          abs(s1 - 108.50) < 0.005 and abs(s2 - 104.50) < 0.005 and abs(a1 - 108.2652) < 0.0005
          and abs(a2 - 104.2652) < 0.0005)
    print("    D40 (b = 320), n_v = 40: crossover / bound at 2^128 / max log2(B/Q):")
    ref = {("SP", 2, "I"): (140.4993, -24.9986), ("SP", 2, "II"): (136.5000, -17.0000),
           ("AC", 2, "I"): (140.4980, -24.9959), ("AC", 2, "II"): (136.4999, -16.9998),
           ("AC", 1, "I"): (140.2646, -24.5292), ("AC", 1, "II"): (136.2652, -16.5303)}
    ok = True
    met = True
    for (mo, ch, bud), (rc, rb) in ref.items():
        c, bb, mx = table[(mo, ch, 40, bud, 320, False)]
        print(f"      {mo} {ch} chain{'s' if ch == 2 else ''} budget {bud:2}: 2^{c:.4f} / 2^{bb:.4f} / {mx:.3f}")
        ok &= abs(c - rc) < 0.00051 and abs(bb - rb) < 0.00051
        met &= mx <= -128
    check("the six D40 n_v = 40 rows equal the reviewer's round-7 table to four decimals", ok)
    check("per-query criterion met on those six rows; not met on any n_v = 32 or b = 256 row",
          met and all(v[2] > -128 for k, v in table.items() if k[2] == 32 or k[4] == 256))
    own = {k: v for k, v in table.items() if k[5] and k[2] == 40}
    print("    E2's own terms, n_v = 40: " + "; ".join(f"{k[0]} {k[1]}ch {k[3]}: 2^{v[0]:.3f}" for k, v in sorted(own.items())))


# ---------------------------------------------------------------- Y5
def y5():
    print("Y5  findings 14 and 15: the two notes are in sync")
    here = os.path.dirname(os.path.abspath(__file__))
    main = open(os.path.join(here, "PROOF-E2.md"), encoding="utf-8").read()
    qrom = open(os.path.join(here, "PROOF-E2-QROM.md"), encoding="utf-8").read()
    # the revision records (section 13 onwards in both files) quote old wording on purpose; check the body only
    main = main.split("\n## 13. Revision 2")[0]
    qrom = qrom.split("\n## 13. Revision 2")[0]
    print(f"    body checked: PROOF-E2.md {len(main.splitlines())} lines, PROOF-E2-QROM.md {len(qrom.splitlines())} lines "
          f"(revision records excluded)")
    stale_main = [p for p in ("being revised", "in parallel with this revision", "is being written",
                              "Theorem 1-Q and Theorem 1-Q' (quantum random oracle model): under revision")
                  if p in main]
    stale_qrom = [p for p in ("W0 to W7", "W0 to W9)", "`PROOF-E2.md` (revision 4)", "PROOF-E2.md` (revision 5)",
                              "commitments in V(tau_g", "V(tau_g(a))") if p in qrom]
    print(f"    stale phrases in PROOF-E2.md: {stale_main or 'none'}; in PROOF-E2-QROM.md: {stale_qrom or 'none'}")
    check("no stale cross-reference phrase in either note", not stale_main and not stale_qrom)
    check("both notes name W10 and W9 for the owner's rules and the salt term",
          "W0 to W10" in main and "W0 to W10" in qrom and "W9" in qrom)
    check("the optional whole-B-salt variant has one status word ('sketch') in both notes",
          "conjecture: not adopted" not in main and "sketch" in main.split("## 12. Status per claim")[1].split("## 13.")[0]
          and "**sketch**" in qrom)


if __name__ == "__main__":
    y1()
    y2()
    y3()
    y4()
    y5()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
