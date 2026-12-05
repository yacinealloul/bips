"""Internal check 12: independent checks of PROOF-E2.md revision 16, PROOF-E2-QROM.md revision 14 and
PROOF-E2-E2E.md revision 10 (the answers to external review round 15).

Run with `python3 -I -B proof_e2_check12.py` (standard library only); a second run prints the same bytes.
Written from the formulas printed in the notes, without importing or copying the authors' scripts.

C1  The conditional form, exhaustively on a finite grid of four-atom laws: with Lemma FP (on LP0, Fork_P = Fork) and
    Pr[BAD and not Fork_P] <= B, Pr[BAD | not Fork] <= (B + Pr[not Fork and not LP0]) / Pr[not Fork] always holds,
    and B / Pr[not Fork] alone fails on some law; the "every execution" exception needs not Fork and LP0.
C2  Common weights on exact injective-table toys: with j = j(sigma) both normalization factors hold and their
    product is 1 / N per matched coordinate; with J > j the factor (N - J + 1) / N can fail.
C3  Record-target counts: N_e, 64 N_e, 64 m N_e, log2 64 N_e < 25.85, record terms at Q = 2^128.
C4  eps_TB exponents per N_A (closed form at x = 13).
C5  Theorem F: B_F(2^128 + 1,237).
C6  Composed bound at Q = 2^128, at Q = 1, and max log2(B/Q) over a log grid of Q in [1, 2^128].
C7  Content binding: last certified integer of the binding term alone (2^16 and 2^24 targets) and of the sum with the
    composed bound (deficits below 2^109).
"""
import itertools
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 120
D = Decimal
LN2 = D(2).ln()
RES = []


def lg(x):
    return D(x).ln() / LN2


def two(e):
    return D(2) ** e


def verdict(tag, ok, text):
    RES.append(bool(ok))
    print(("  PASS  " if ok else "  FAIL  ") + tag + " " + text)


# ----------------------------------------------------------------------------------------------------------------- C1
def c1():
    print("C1  conditional form on four-atom laws")
    # atoms: (Fork, LP0, ForkP, BAD); on LP0, ForkP == Fork (Lemma FP on real traces).
    atoms = [a for a in itertools.product((0, 1), repeat=4) if not (a[1] == 1 and a[2] != a[0])]
    grid = [Fr(k, 4) for k in range(5)]
    n_laws = 0
    bad_new = 0
    old_fail = None
    exc_ok = True
    # weights on the 12 atoms are too many for a full grid; enumerate the six atoms with not Fork (the others are
    # lumped into one Fork atom), which is all the inequality reads.
    nf = [a for a in atoms if a[0] == 0]
    for w in itertools.product(grid, repeat=len(nf)):
        s = sum(w)
        if s == 0 or s > 1:
            continue
        P = dict(zip(nf, w))
        pnf = s
        B = sum(p for a, p in P.items() if a[3] == 1 and a[2] == 0)          # Pr[BAD and not Fork_P] (not Fork part)
        nflp = sum(p for a, p in P.items() if a[1] == 0)                      # Pr[not Fork and not LP0]
        bad_nf = sum(p for a, p in P.items() if a[3] == 1)                    # Pr[BAD and not Fork]
        n_laws += 1
        if bad_nf / pnf > (B + nflp) / pnf:
            bad_new += 1
        if old_fail is None and bad_nf / pnf > B / pnf:
            old_fail = (dict((k, v) for k, v in P.items() if v), bad_nf / pnf, B / pnf)
        # exception: if not Fork and LP0 hold with probability one on this part, BAD and not Fork = BAD and not Fork_P
        if nflp == 0 and bad_nf != B:
            exc_ok = False
    print(f"    laws on the not-Fork atoms: {n_laws:,}; corrected bound violated on {bad_new}")
    if old_fail:
        print(f"    first law where B / Pr[not Fork] fails: Pr[BAD | not Fork] = {old_fail[1]}, B / Pr[not Fork] = {old_fail[2]}")
    print(f"    with Pr[not Fork and not LP0] = 0, Pr[BAD and not Fork] = Pr[BAD and not Fork_P and not Fork]: {exc_ok}")
    verdict("C1", bad_new == 0 and old_fail is not None and exc_ok,
            "the corrected conditional bound holds on every law; the division of B alone fails on some; the exception needs LP0 too")


# ----------------------------------------------------------------------------------------------------------------- C2
def c2():
    print("C2  common weights, exact injective-table toys")
    ok = True
    j_fail = 0
    for N in range(3, 7):
        for j in range(1, N + 1):
            tot = 0
            good = 0
            hit = 0  # number of tables that are Good' and whose last coordinate equals a fixed point w = 0
            for t in itertools.product(range(N), repeat=j):
                tot += 1
                if len(set(t)) == j:
                    good += 1
                    if t[-1] == 0:
                        hit += 1
            pg = Fr(good, tot)
            cond = Fr(hit, good) if good else Fr(0)
            ok &= pg <= Fr(N - j + 1, N)
            # given Good' and the first j - 1 coordinates, the last is uniform on N - j + 1 values
            ok &= cond <= Fr(1, N - j + 1)
            ok &= pg * cond <= Fr(1, N)
            for J in range(j + 1, N + 1):
                if pg > Fr(N - J + 1, N):
                    j_fail += 1
    print(f"    N in 3..6, all j: Pr[Good'] <= (N - j + 1) / N, Pr[hit | Good'] <= 1 / (N - j + 1), product <= 1 / N: {ok}")
    print(f"    (N, j, J) with j < J where Pr[Good'] > (N - J + 1) / N: {j_fail}")
    verdict("C2", ok and j_fail > 0, "both factors hold with j = j(sigma); the J form of the second factor fails when j < J")


# ----------------------------------------------------------------------------------------------------------------- C3
P_ALPHA, ORD, M = 144, 6553, 2


def c3():
    print("C3  record-target counts")
    ne = P_ALPHA * ORD
    t64 = 64 * ne
    print(f"    N_e = {ne:,}; 64 N_e = {t64:,}; 64 m N_e = {64 * M * ne:,}; log2(64 N_e) = {lg(t64):.6f}")
    cl = lg(64 * two(128) * ne * two(-320))
    qu = lg(8 * (two(128) + 1) ** 2 * 64 * ne * two(-320))
    print(f"    record terms at Q = 2^128: classical 2^{cl:.6f}, quantum 2^{qu:.6f}")
    verdict("C3", ne == 943632 and t64 == 60392448 and lg(t64) < D("25.85")
            and f"{cl:.2f}" == "-166.15" and f"{qu:.2f}" == "-35.15",
            "N_e 943,632, 64 N_e 60,392,448 < 2^25.85, record terms -166.15 / -35.15")


# ----------------------------------------------------------------------------------------------------------------- C4
def c4():
    print("C4  eps_TB exponent per N_A")
    cs = {}
    for name, e in (("I", -96), ("II", -88)):
        p = two(e) * (1 + two(-63))
        c = 13 * lg(p) + lg(D(15) / 2) / 2 + D(27) / 2 * lg(14) - 13 * lg(13)
        cs[name] = c
        print(f"    budget {name}: c = {c:.9f}")
    verdict("C4", f"{cs['I']:.9f}" == "-1243.252979590" and f"{cs['II']:.9f}" == "-1139.252979590",
            "c = -1243.252979590 / -1139.252979590")


# ----------------------------------------------------------------------------------------------------------- C5 to C7
BUD = {"I": dict(NA=two(32), NT=two(36), NI=two(40), NW=two(32)),
       "II": dict(NA=two(40), NT=two(44), NI=two(44), NW=two(40))}
N_BETA = two(20) * 44
L_LAB, K_LAB, NX, VF, OWN = 1023, 3072, two(40), 1237, 4987
NN = BB_ = 320


def b_f(q, NT):
    return ((8 * (q + 1) ** 2 * two(-320) + OWN * NT * two(-320)).sqrt() + 2 * q * two(-160)) ** 2 + NT ** 2 * two(-257)


def composed(bud, Q):
    b = BUD[bud]
    NA, NT, NI, NW = b["NA"], b["NT"], b["NI"], b["NW"]
    ne = P_ALPHA * ORD
    eS = NA * two(-NN)
    eG = (Q * eS + 8 * (Q + 1) ** 2 * (M * N_BETA * two(-NN) + 64 * ne * two(-320) + NT * two(-BB_))
          + 632 * (Q + NI + 1) ** 3 * two(-512) + (NT + 2 * NA * N_BETA) ** 2 * two(-(BB_ + 1)) + NX * NA * N_BETA * two(-NN))
    J = NA * N_BETA * (L_LAB + K_LAB)
    bb = (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + J * J * two(-(NN + 1)) + NA ** 3 * two(-257)
    eps_tb = two(-1000)            # an upper bound on 2^(c N_A) at both budgets
    delta_r = NT ** 2 * two(-257)
    eps_seed = NW * (two(-320) + two(-320))
    delta_seed = NW ** 2 * (two(-321) + two(-321))
    inner = bb + eps_tb + delta_r + b_f(Q + VF, NT)
    return (inner.sqrt() + 2 * Q * eps_seed.sqrt()) ** 2 + delta_seed


def c5():
    print("C5  Theorem F")
    v = {k: lg(b_f(two(128) + VF, BUD[k]["NT"])) for k in BUD}
    print(f"    B_F(2^128 + 1,237): I 2^{v['I']:.9f}, II 2^{v['II']:.9f}")
    verdict("C5", f"{v['I']:.9f}" == "-59.456893394" and f"{v['II']:.9f}" == "-59.456893394", "B_F = 2^-59.456893394 at both budgets")


def c6():
    print("C6  composed bound")
    ok = True
    want = {"I": ("-23.972236621", "-151.972236621"), "II": ("-15.974472112", "-136.999999997")}
    for k in ("I", "II"):
        top = lg(composed(k, two(128)))
        one = lg(composed(k, D(1)))
        best = None
        for i in range(0, 1025):
            t = D(128) * i / 1024
            r = lg(composed(k, two(t))) - t
            if best is None or r > best[0]:
                best = (r, t)
        print(f"    budget {k}: 2^{top:.9f} at Q = 2^128; 2^{one:.9f} at Q = 1; max log2(B/Q) {best[0]:.9f} at log2 Q = {best[1]}")
        ok &= f"{top:.9f}" == want[k][0] and f"{best[0]:.9f}" == want[k][1] and best[0] < -128
    verdict("C6", ok, "composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 / -136.999999997; criterion met")


def last_int(pred, lo, hi):
    # pred true at lo, false at hi; monotone on [lo, hi]
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if pred(mid):
            lo = mid
        else:
            hi = mid
    return lo


def c7():
    print("C7  content binding")
    ok = True
    for e, exp_q in ((16, 2 ** 109 - 3), (24, 2 ** 101 - 3)):
        Nn = 2 ** e
        q = last_int(lambda x: 8 * (x + 1) ** 2 * Nn <= x * 2 ** 128, 1, 2 ** 120)
        print(f"    binding term alone, 2^{e} targets: last certified integer 2^{lg(q + 3):.0f} - 3: {q == exp_q}")
        ok &= q == exp_q
    want = {"I": "66.03", "II": "74.03"}
    for k in ("I", "II"):
        f = lambda x: composed(k, D(x)) + 8 * (D(x) + 1) ** 2 * two(16) * two(-256) <= D(x) * two(-128)
        q = last_int(f, 2 ** 100, 2 ** 109)
        gap = lg(2 ** 109 - q)
        print(f"    with the composed bound, budget {k}: last certified integer 2^109 - 2^{gap:.6f}")
        ok &= f"{gap:.2f}" == want[k]
    verdict("C7", ok, "2^109 - 3 and 2^101 - 3 for the binding term; about 2^66.03 / 2^74.03 below 2^109 with the composed bound")


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    c7()
    print(f"{sum(RES)} of {len(RES)} checks pass")
