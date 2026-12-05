"""Tenth internal check (hostile) of PROOF-E2.md revision 14, PROOF-E2-QROM.md revision 12, PROOF-E2-E2E.md revision 8.

Run with `python3 -I -B proof_e2_check10.py` (standard library only). A second run prints the same bytes.
Written independently of proof_e2_r14.py and proof_e2_e2e8.py: no code is shared or imported.

  C1  TB discard bound: exact elementary symmetric sums with big integers, the x = 13 closed form, the old union, the
      optimal saddle point, per-A exponents for A = 2 .. 2048 and the limit, at both budgets (100 digits).
  C2  TB on exact toys: Pr_fresh[TB_fire] by dynamic programming over several setup orders and populations, against
      e_{13A}(q) and against the old union; the 13A versus 13A + 1 count.
  C3  The prefix event: Rep_K and delta_R; the uncapped-repeat toy at the notes' cap ratio and at the toy's own cap.
  C4  Salt-domain weighting: the domain constants c_D, the maximum, and a mixed-weight check of the final inequality on
      random weight vectors (exact rationals).
  C5  The absorption ratio and the content-binding crossovers.
  C6  Composed figures (RC, BB, composed, Theorem F, budget II at 2^128) from the notes' displays, max log2(B/Q) by a
      grid and a golden-section refinement.
  C7  Premise TD on an exhaustive two-height toy ledger (own model): TD fixes body*; TV and AVT do not; every ambiguous
      TV transcript contains a CB failure; TV and CB together also fix body* (a weaker route); TD fails on runs
      where TV and CB hold; TD and AV imply AVT; the prefix clause is needed.
  C8  Text: where premise TD reached the notes and where it did not; the residual delta_R sentence of E2E 3.4.
"""
import os
from math import comb
from decimal import Decimal as D, getcontext
from fractions import Fraction as Fr
import itertools
import random

getcontext().prec = 100
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = []
LN2 = D(2).ln()


def out(s=""):
    print(s)


def verdict(tag, ok, text):
    RESULTS.append((tag, bool(ok)))
    out(("  ok    " if ok else "  FAIL  ") + tag + " " + text)


def lg(x):
    """log2 of a positive int, Fraction or Decimal, at 100 digits"""
    if isinstance(x, Fr):
        return lg(x.numerator) - lg(x.denominator)
    if isinstance(x, int):
        # exact scaling keeps big integers inside Decimal's exponent range
        e = max(0, x.bit_length() - 300)
        return D(x >> e).ln() / LN2 + e if e else D(x).ln() / LN2
    return D(x).ln() / LN2


def two(e):
    return D(2) ** D(e)


# ---------------------------------------------------------------------------------------------------------------- C1
def coeff_new(A):
    """[x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2) as an exact Fraction (A even)"""
    h, w, m = A // 2, 27 * A // 2, 13 * A
    num = 0
    for i in range(0, h + 1):
        j = m - i
        if 0 <= j <= w:
            num += comb(h, i) * comb(w, j) * 2 ** (h - i)
    return Fr(num, 2 ** h)


def logp(bud):
    NA = 32 if bud == "I" else 40
    return D(NA) - 128 + lg(1 + two(-63))


def per_A_closed(lp, x):
    x = D(x)
    return 13 * lp + lg(1 + x / 2) / 2 + D(27) / 2 * lg(1 + x) - 13 * lg(x)


def saddle():
    """minimiser of g(x) = (1/2) ln(1 + x/2) + (27/2) ln(1 + x) - 13 ln x: g'(x) = 1/(4(1 + x/2)) + 27/(2(1 + x)) - 13/x"""
    def gp(x):
        return 1 / (4 * (1 + x / 2)) + D(27) / (2 * (1 + x)) - D(13) / x
    lo, hi = D(1), D(100)
    for _ in range(400):
        mid = (lo + hi) / 2
        if gp(mid) < 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def log2_binom_stirling(n, k):
    """log2 C(n, k) for huge n by Stirling with four correction terms (error far below 1e-30 here)"""
    def lnfact(z):
        z = D(z)
        pi = D("3.14159265358979323846264338327950288419716939937510582097494459230781640628620899862803482534211706798")
        return (z * z.ln() - z + (2 * pi * z).ln() / 2 + 1 / (12 * z) - 1 / (360 * z ** 3) + 1 / (1260 * z ** 5)
                - 1 / (1680 * z ** 7))
    return (lnfact(n) - lnfact(k) - lnfact(n - k)) / LN2


def c1():
    out("C1  TB discard bound: closed form at x = 13, saddle point, exact per-A exponents, old union")
    ok = True
    xs = saddle()
    for bud in ("I", "II"):
        lp = logp(bud)
        c13 = per_A_closed(lp, 13)
        cst = per_A_closed(lp, xs)
        old_lim = 13 * lp + 14 * lg(14) - 13 * lg(13)
        A = 2 ** (32 if bud == "I" else 40)
        old_exact = 13 * lp + log2_binom_stirling(14 * A, 13 * A) / A
        printed = D("-1243.252") if bud == "I" else D("-1139.252")
        claimed = "-1243.252979590" if bud == "I" else "-1139.252979590"
        old_printed = D("-1242.803") if bud == "I" else D("-1138.803")
        out(f"    budget {bud}: c(x=13) = {c13:.12f} (notes: {claimed}); gain over the old union per A "
            f"{c13 - old_lim:.12f} = (1/2) log2(15/28) = {lg(Fr(15, 28)) / 2:.12f}")
        out(f"    budget {bud}: old union per A: limit {old_lim:.12f}, exact at A = N_A (Stirling) {old_exact:.15f}; "
            f"above the old printed {old_printed}: {old_exact > old_printed}")
        out(f"    budget {bud}: optimal x = {xs:.9f}, per-A exponent there {cst:.12f} (x = 13 loses {c13 - cst:.3e} bit per A)")
        ok &= f"{c13:.9f}" == claimed and c13 < printed and old_exact > old_printed and c13 < old_printed
        ok &= abs(c13 - old_lim - lg(Fr(15, 28)) / 2) < D("1e-90") and cst <= c13
        # exact per-A exponent of the new union, big integers, for A = 2 .. 2048
        prev = None
        mono = True
        below = True
        rows = []
        for e in range(1, 12):
            a = 2 ** e
            v = 13 * lp + lg(coeff_new(a)) / a
            rows.append(f"A={a}: {v:.6f}")
            below &= v <= cst
            if prev is not None:
                mono &= v > prev
            prev = v
        out(f"    budget {bud}: exact per-A exponent of p^(13A)[x^(13A)]...: " + ", ".join(rows[:4]) + " ... " + rows[-1])
        out(f"    budget {bud}: every exact value <= the saddle value {cst:.9f} <= c(x=13): {below}; increasing in A: "
            f"{mono}; the limit in A is the saddle value, not c(x=13)")
        ok &= below and mono
    verdict("C1", ok, "the x = 13 closed form, -1243.252979590 / -1139.252979590 per N_A, is a valid bound for every "
            "even A; the old union exceeds -1242.803 / -1138.803 at A = N_A; x = 13 is near-optimal, not optimal")


# ---------------------------------------------------------------------------------------------------------------- C2
def fresh_tb(order, S, K):
    """exact Pr_fresh[setup not complete after K evaluations]; order = list of wallet ids, one entry per label in setup
    order; each label evaluates fresh uniform salts (S values) until one avoids the wallet's accepted salts"""
    dist = {(0, 0): Fr(1)}  # (next label index, evaluations used) -> probability
    nlab = len(order)
    fire = Fr(0)
    for li in range(nlab):
        w = order[li]
        a = sum(1 for t in order[:li] if t == w)
        q = Fr(a, S)
        nd = {}
        for (l, used), pr in dist.items():
            k = 1
            while used + k <= K:
                nd[(l + 1, used + k)] = nd.get((l + 1, used + k), Fr(0)) + pr * q ** (k - 1) * (1 - q)
                k += 1
            fire += pr * q ** (k - 1)
        dist = nd
    return fire


def esym(qs, m):
    e = [Fr(0)] * (m + 1)
    e[0] = Fr(1)
    for q in qs:
        for j in range(m, 0, -1):
            e[j] += e[j - 1] * q
    return e[m]


def c2():
    out("C2  TB on exact toys (fresh salts): Pr[TB_fire] <= e_{13A}(q) <= old union; setup orders interleaved too")
    ok = True
    cases = [([0, 0], 4), ([0, 1], 4), ([0, 0, 0, 0], 8), ([0, 1, 0, 1], 8), ([0, 0, 1, 1], 6), ([0, 0, 0, 1, 1, 1], 12),
             ([0, 1, 2, 0, 1, 2], 12), ([0, 0, 0, 0, 0, 0], 9)]
    for order, S in cases:
        A = len(order)
        K = 14 * A
        p = Fr(A, S)
        q = [p / 2 if j <= A // 2 else p for j in range(1, K + 1)]
        exact = fresh_tb(order, S, K)
        new = esym(q, 13 * A)
        new1 = esym(q, 13 * A + 1)
        old = comb(K, 13 * A) * p ** (13 * A)
        good = exact <= new1 <= new <= old
        ok &= good
        ex = f"2^{float(lg(exact)):.2f}" if exact > 0 else "0"
        out(f"    order {order}, S = {S}: exact {ex} <= e_(13A+1) 2^{float(lg(new1)):.2f} <= e_13A 2^{float(lg(new)):.2f}"
            f" <= old 2^{float(lg(old)):.2f}: {good}")
    # a_j <= j - 1 check: discard probability at evaluation j never exceeds (j - 1)/S, so p/2 for j <= A/2
    out("    TB_fire needs at least K - A + 1 = 13A + 1 discards; the notes' union over 13A positions is conservative "
        "(by a factor of order 1/p, i.e. about 96 or 88 bits in total, not per A)")
    verdict("C2", ok, "on every toy and order the exact firing probability is below the new union, which is below the "
            "old one")


# ---------------------------------------------------------------------------------------------------------------- C3
def uncapped_repeat(caps_labels, S, SP, T):
    """lower bound (truncated at T evaluations) on Pr[some repeated seed] in the uncapped run of one wallet with
    `caps_labels` labels, salt = random function of the seed (S values), seeds uniform in SP values"""
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def go(label, used, nseeds_seen, acc_salts):
        # nseeds_seen distinct seeds seen so far, each with a salt; to stay exact we track only what matters:
        # a new seed is fresh with prob (SP - nseeds_seen)/SP -> fresh salt; else repeat (event).
        if label == caps_labels:
            return Fr(0)
        if used >= T:
            return Fr(0)
        pr_rep = Fr(nseeds_seen, SP)
        pr_new = 1 - pr_rep
        # fresh seed: salt uniform in S; accepted unless it hits one of acc_salts accepted salts
        hit = Fr(acc_salts, S)
        res = pr_rep
        res += pr_new * hit * go(label, used + 1, nseeds_seen + 1, acc_salts)
        res += pr_new * (1 - hit) * go(label + 1, used + 1, nseeds_seen + 1, acc_salts + 1)
        return res
    return go(0, 0, 0, 0)


def c3():
    out("C3  the prefix event: Rep_K, delta_R, and the uncapped-repeat toy")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        K = 14 * NA
        rep = lg(comb(K, 2)) - 256
        dR = 2 * lg(16 * NA) - 257
        out(f"    budget {bud}: log2 C(K,2) 2^-256 = {rep:.4f}; delta_R = {dR:.4f}; within: {rep <= dR}")
        ok &= rep <= dR and f"{rep:.2f}" == ("-185.39" if bud == "I" else "-169.39")
        # a repeat anywhere in the uncapped run is Rep_K or needs evaluation K + 1 without Rep_K (TB_fire, not Rep_K)
        unc = lg(D(comb(K, 2)) * two(-256) + two(-1000))
        out(f"    budget {bud}: Pr[some repeated seed in the uncapped run] <= C(K,2) 2^-256 + eps_TB = 2^{unc:.4f} <= delta_R:"
            f" {unc <= dR} (E2E 3.4 item 2's sentence is true, by this route)")
        ok &= unc <= dR
    v = uncapped_repeat(4, 4, 1024, 60)
    k8 = Fr(comb(8, 2), 1024)
    k56 = Fr(comb(56, 2), 1024)
    out(f"    toy (4 labels, 4 salts, 1024 seeds): Pr[some repeated seed, uncapped] >= {float(v):.6f}; "
        f"C(8,2)/SP = {float(k8):.6f} (cap K = 2A, the toy's), C(56,2)/SP = {float(k56):.3f} (K = 14A, the notes' ratio)")
    ok &= v > k8 and k56 > 1
    out("    so the toy shows the logical gap (a count cap cannot bound an uncapped run) at K = 2A; at the notes' ratio the"
        " allowance exceeds 1 on this toy and the toy says nothing about revision 7's number")
    verdict("C3", ok, "Rep_K <= 2^-185.39 / 2^-169.39 <= delta_R; the 0.0355 > 0.0273 toy is reproduced but uses K = 2A")


# ---------------------------------------------------------------------------------------------------------------- C4
def c4():
    out("C4  salt-domain weighting: constants and the mixed-weight inequality")
    m, L, NPV = 2, 1023, 44
    NB = 2 ** 20 * NPV
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        cs = {"record": 64 * m * L * NPV, "leaf": NA, "chain": m * NB, "branch": 2 * m * NB}
        mx = max(cs.values())
        out(f"    budget {bud}: c_D = " + ", ".join(f"{k} 2^{float(lg(v)):.2f}" for k, v in cs.items())
            + f"; max = N_A: {mx == NA}")
        ok &= mx == NA
    # mixed weights: branch bound needs Good' (b_br given Good'), other domains bound unconditionally.
    rng = random.Random(10)
    worst = Fr(0)
    for _ in range(2000):
        pg = Fr(rng.randint(1, 1000), 1000)          # Pr[Good' | sigma]
        wb = Fr(rng.randint(0, 1000), 1000)          # Pr[branch | Good', sigma]
        po = Fr(rng.randint(0, 1000), 1000)          # Pr[other domains | sigma], must fit
        po = min(po, 1 - pg * wb)
        cb, co = Fr(rng.randint(0, 100), 100), Fr(rng.randint(0, 100), 100)
        lhs = pg * wb * cb + po * co
        worst = max(worst, lhs / max(cb, co, Fr(1, 10 ** 9)))
    out(f"    mixed route Pr[G] w_br c_br + Pr[other] c_other <= max c on 2,000 random cases: worst ratio {float(worst):.6f}")
    ok &= worst <= 1
    verdict("C4", ok, "N_A is the largest domain constant at both budgets; the final bound max_D c_D 2^-n holds by the "
            "mixed route even where the Good'-conditioned display is not literal")


# ---------------------------------------------------------------------------------------------------------------- C5
def c5():
    out("C5  absorption ratio and content-binding crossovers")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        r = (Fr(comb(NA, 3)) * (1 + Fr(1, 2 ** 63)) ** 2 * 2 + Fr((16 * NA) ** 2)) / Fr(NA ** 3)
        out(f"    budget {bud}: ratio = {D(r.numerator) / D(r.denominator):.15f}; < 0.33333340: {r < Fr(33333340, 10 ** 8)};"
            f" <= 0.33333339: {r <= Fr(33333339, 10 ** 8)}")
        ok &= r < Fr(33333340, 10 ** 8)
        if bud == "I":
            ok &= not r <= Fr(33333339, 10 ** 8) and f"{D(r.numerator) / D(r.denominator):.15f}" == "0.333333392705147"
    sup = (1 + Fr(1, 2 ** 63)) ** 2 / 3 + Fr(1, 2 ** 24)
    out(f"    sup over N_A >= 2^32: (1 + 2^-63)^2/3 + 2^-24 = {D(sup.numerator) / D(sup.denominator):.15f} < 0.33333340: "
        f"{sup < Fr(33333340, 10 ** 8)}")
    ok &= sup < Fr(33333340, 10 ** 8)
    for N in (16, 24):
        R = two(128) / (8 * two(N))
        # Q + 2 + 1/Q = R  ->  Q = ((R - 2) + sqrt((R - 2)^2 - 4)) / 2
        Q = ((R - 2) + ((R - 2) ** 2 - 4).sqrt()) / 2
        one = (two(256 - 3 - N)).sqrt() - 1
        out(f"    N = 2^{N}: per-query crossover log2 Q* = {lg(Q):.9f}; bound reaches 1 at log2 Q = {lg(one):.9f}")
        ok &= f"{lg(Q):.9f}" == ("109.000000000" if N == 16 else "101.000000000")
        ok &= f"{lg(one):.9f}" == ("118.500000000" if N == 16 else "114.500000000")
    verdict("C5", ok, "ratio 0.333333392705147 at I (so 'at most 0.33333339' was false, 'less than 0.33333340' holds); "
            "crossovers 2^109 / 2^101 and 2^118.5 / 2^114.5")


# ---------------------------------------------------------------------------------------------------------------- C6
CON = dict(m=2, L=1023, KK=3072, NPV=44, NE=943632, NX=two(40), VF=1237, OWN=4987, n=320, b=320)
BUDS = {"I": dict(NA=two(32), NT=two(36), NI=two(40), NW=two(32)),
        "II": dict(NA=two(40), NT=two(44), NI=two(44), NW=two(40))}


def figs(bud, Q, tb):
    c, B = CON, BUDS[bud]
    NB = two(20) * c["NPV"]
    NA, NT, NI, NW = B["NA"], B["NT"], B["NI"], B["NW"]
    n, b, m, L = c["n"], c["b"], c["m"], c["L"]
    eS = max(64 * m * L * c["NPV"], NA, m * NB, 2 * m * NB) * two(-n)
    notG = (NA * NB * (L + c["KK"])) ** 2 * two(-(n + 1))
    bsalt = NA ** 3 * two(-257)
    r = (NT + 2 * NA * NB) ** 2 * two(-(b + 1))
    spoof = c["NX"] * NA * NB * two(-n)
    rc = notG + bsalt + r + (spoof.sqrt() + 2 * Q * eS.sqrt()) ** 2 + tb
    eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * NB * two(-n) + 64 * c["NE"] * two(-320) + NT * two(-b))
          + 632 * (Q + NI + 1) ** 3 * two(-512) + r + spoof)
    bb = (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + notG + bsalt
    QF = Q + c["VF"]
    bf = ((8 * (QF + 1) ** 2 * two(-320) + c["OWN"] * NT * two(-320)).sqrt() + 2 * QF * two(-160)) ** 2 + NT ** 2 * two(-257)
    bfQ = ((8 * (Q + 1) ** 2 * two(-320) + c["OWN"] * NT * two(-320)).sqrt() + 2 * Q * two(-160)) ** 2 + NT ** 2 * two(-257)
    eseed = NW * (two(-320) + two(-320))
    dseed = NW ** 2 * (two(-321) + two(-321))
    dR = NT ** 2 * two(-257)
    comp = ((bb + tb + dR + bf).sqrt() + 2 * Q * eseed.sqrt()) ** 2 + dseed
    return dict(RC=rc, BB=bb + tb, composed=comp, F=bfQ, Fshift=bf)


def maxratio(bud, key, tb):
    def f(t):
        return lg(figs(bud, two(t), tb)[key]) - t
    N = 1024
    best_t, best = D(0), f(D(0))
    for i in range(N + 1):
        t = D(128) * i / N
        v = f(t)
        if v > best:
            best, best_t = v, t
    lo, hi = max(D(0), best_t - D(128) / N), min(D(128), best_t + D(128) / N)
    g = (D(5).sqrt() - 1) / 2
    for _ in range(120):
        a, bb = hi - g * (hi - lo), lo + g * (hi - lo)
        if f(a) > f(bb):
            hi = bb
        else:
            lo = a
    t = (lo + hi) / 2
    v = max(f(t), best)
    return v, (t if f(t) >= best else best_t)


def c6():
    out("C6  composed figures from the displays (eps_TB = 2^-1000 as an upper bound; 100 digits)")
    quoted = {("I", "RC"): ("-160.999999350", "-30.000000000", "-158.000000000"),
              ("I", "BB"): ("-160.999999350", "-24.527598014", "-152.527598014"),
              ("I", "composed"): ("-160.999999178", "-23.972236621", "-151.972236621"),
              ("II", "RC"): ("-136.999999997", "-22.000000000", "-136.999999997"),
              ("II", "BB"): ("-136.999999997", "-16.530308199", "-136.999999997"),
              ("II", "composed"): ("-136.999999997", "-15.974472112", "-136.999999997")}
    ok = True
    tb = two(-1000)
    for bud in ("I", "II"):
        for key in ("RC", "BB", "composed"):
            v1 = lg(figs(bud, D(1), tb)[key])
            v128 = lg(figs(bud, two(128), tb)[key])
            mr, at = maxratio(bud, key, tb)
            q = quoted[(bud, key)]
            same = (f"{v1:.9f}", f"{v128:.9f}", f"{mr:.9f}") == q
            ok &= same and mr <= -128
            out(f"    {bud:2} {key:8s} Q=1 2^{v1:.9f}  Q=2^128 2^{v128:.9f}  max log2(B/Q) {mr:.9f} at 2^{float(at):.3f}"
                f"  as quoted: {same}")
        f1 = lg(figs(bud, D(1), tb)["Fshift"])
        f128 = lg(figs(bud, two(128), tb)["Fshift"])
        out(f"    {bud:2} Theorem F B_F(Q + 1,237): Q=1 2^{f1:.6f}  Q=2^128 2^{f128:.9f}")
        ok &= f"{f128:.9f}" == "-59.456893394"
    c2r = lg(figs("II", two(128), tb)["composed"]) - 128
    out(f"    budget II composed at 2^128: log2(B/Q) = {c2r:.9f}")
    ok &= f"{c2r:.9f}" == "-143.974472112"
    d = lg(figs("I", D(1), two(-1000))["composed"]) - lg(figs("I", D(1), D(0))["composed"])
    out(f"    eps_TB = 2^-1000 against 0 moves composed I at Q = 1 by {float(d):.2e} bit")
    ok &= d < D("1e-100")
    verdict("C6", ok, "every round-13 figure reproduced to the printed digits; criterion met at both budgets")


# ---------------------------------------------------------------------------------------------------------------- C7
def c7():
    out("C7  premise TD on an exhaustive two-height toy ledger (own model)")
    # Height 1: candidates a0, a1 under the accepted header; height 2: b0, b1. Publication time per candidate:
    # 1 or 2 (before the opening; equal times tie and are ordered by name), or 3 (published after the opening).
    # Validity: a's on the checkpoint chain; b's on prefix a0 or a1 (never on a placeholder). Verdicts are honest
    # (equal to validity) and each (candidate, prefix) verdict is public before the opening or not.
    A, B = ("a0", "a1"), ("b0", "b1")
    PRE = ("a0", "a1")
    n_runs = n_td = td_right = 0
    tvcb = tvcb_right = 0
    tvcb_not_td = 0
    td_av_not_avt = 0
    noprefix_wrong = 0
    groups = {}
    for pa in itertools.product((1, 2, 3), repeat=2):
        for pb in itertools.product((1, 2, 3), repeat=2):
            for va in itertools.product((0, 1), repeat=2):
                for vb in itertools.product((0, 1), repeat=4):  # (b0|a0, b0|a1, b1|a0, b1|a1)
                    for ta in itertools.product((0, 1), repeat=2):
                        for tbv in itertools.product((0, 1), repeat=4):
                            n_runs += 1
                            pubA = {A[i]: pa[i] for i in range(2)}
                            pubB = {B[i]: pb[i] for i in range(2)}
                            valA = {A[i]: va[i] for i in range(2)}
                            valB = {(B[i], PRE[j]): vb[2 * i + j] for i in range(2) for j in range(2)}
                            verA = {A[i]: ta[i] for i in range(2)}
                            verB = {(B[i], PRE[j]): tbv[2 * i + j] for i in range(2) for j in range(2)}

                            def order(pub):
                                return sorted([c for c in pub if pub[c] < 3], key=lambda c: (pub[c], c))
                            oa, ob = order(pubA), order(pubB)
                            # true body*
                            s1 = next((c for c in oa if valA[c]), None)
                            s2 = None if s1 is None else next((c for c in ob if valB[(c, s1)]), None)
                            # public verdicts before the opening (only on candidates published before it)
                            VA = {c: valA[c] for c in oa if verA[c]}
                            VB = {(c, p): valB[(c, p)] for c in ob for p in PRE if verB[(c, p)]}

                            def td_proc():
                                # height 1
                                e1 = "fail"
                                for c in oa:
                                    if c not in VA:
                                        break
                                    if VA[c] == 1:
                                        e1 = c
                                        break
                                else:
                                    e1 = None
                                if e1 == "fail":
                                    return "fail", "fail"
                                if e1 is None:
                                    return None, None
                                e2 = "fail"
                                for c in ob:
                                    if (c, e1) not in VB:
                                        break
                                    if VB[(c, e1)] == 1:
                                        e2 = c
                                        break
                                else:
                                    e2 = None
                                return e1, e2

                            r1, r2 = td_proc()
                            td = r1 != "fail" and r2 != "fail"
                            # TV / AV / AVT / CB at both heights (header held at both heights in the view)
                            av1 = s1 is not None
                            tv1 = any(VA.get(c) == 1 for c in oa)
                            av2 = s1 is not None and any(valB[(c, s1)] for c in ob)
                            tv2 = s1 is not None and any(VB.get((c, s1)) == 1 for c in ob)
                            avt1, avt2 = tv1, tv2  # a positive public verdict implies publication before the opening
                            cb = sum(valA.values()) <= 1 and all(sum(valB[(c, p)] for c in B) <= 1 for p in PRE)
                            tv = tv1 and tv2
                            if td:
                                n_td += 1
                                td_right += (r1, r2) == (s1, s2)
                                if av1 and av2 and not (avt1 and avt2):
                                    td_av_not_avt += 1
                            # variant without the prefix clause: a verdict on any prefix counts at height 2
                            if td and r1 is not None:
                                def anyv(c):
                                    for p in PRE:
                                        if (c, p) in VB:
                                            return VB[(c, p)]
                                    return None
                                alt = "fail"
                                for c in ob:
                                    v = anyv(c)
                                    if v is None:
                                        break
                                    if v == 1:
                                        alt = c
                                        break
                                else:
                                    alt = None
                                if alt != "fail" and alt != s2:
                                    noprefix_wrong += 1
                            # TV procedure: a positive verdict on the established prefix, first in order
                            if tv and cb:
                                tvcb += 1
                                q1 = next((c for c in oa if VA.get(c) == 1), None)
                                q2 = next((c for c in ob if VB.get((c, q1)) == 1), None)
                                tvcb_right += (q1, q2) == (s1, s2)
                                if not td:
                                    tvcb_not_td += 1
                            if tv and avt1 and avt2:
                                key = (tuple(sorted(pubA.items())), tuple(sorted(pubB.items())),
                                       tuple(sorted(VA.items())), tuple(sorted(VB.items())))
                                g = groups.setdefault(key, [set(), False])
                                g[0].add((s1, s2))
                                g[1] = g[1] or not cb
    amb = [g for g in groups.values() if len(g[0]) > 1]
    amb_cb = sum(1 for g in amb if g[1])
    out(f"    {n_runs} runs; TD holds on {n_td}; the TD procedure returns the true body* on {td_right} of them")
    out(f"    transcripts with TV and AVT at both heights: {len(groups)}; with more than one body*: {len(amb)}; "
        f"of those, containing a run with a CB failure: {amb_cb}")
    out(f"    runs with TV and CB: {tvcb}; the TV procedure (positive verdict on the established prefix) is right on "
        f"{tvcb_right}; of these runs, TD fails on {tvcb_not_td}")
    out(f"    TD and AV without AVT: {td_av_not_avt}; prefix clause dropped (verdict on any prefix counts): wrong on "
        f"{noprefix_wrong} TD runs")
    ok = (td_right == n_td and n_td > 0 and len(amb) > 0 and amb_cb == len(amb) and tvcb_right == tvcb
          and tvcb_not_td > 0 and td_av_not_avt == 0 and noprefix_wrong > 0)
    verdict("C7", ok, "TD fixes body*; TV/AVT do not, but every ambiguous TV transcript involves a CB failure; TV with "
            "CB also fixes body*, and TD fails on runs where TV and CB hold")


# ---------------------------------------------------------------------------------------------------------------- C8
def c8():
    out("C8  text: where premise TD and the round-13 edits reached the notes")

    def rd(name):
        with open(os.path.join(HERE, name), encoding="utf-8") as f:
            return f.read()
    main, qrom, e2e = rd("PROOF-E2.md"), rd("PROOF-E2-QROM.md"), rd("PROOF-E2-E2E.md")
    sec9 = " ".join(main.splitlines()[2414:2421]).split()
    sec9 = " ".join(sec9)
    main, qrom, e2e = (" ".join(x.split()) for x in (main, qrom, e2e))
    items = [
        ("E2E mentions premise TD anywhere", "premise TD" in e2e or "TD (" in e2e),
        ("E2E Lemma BB / 3.3 state a TD condition", "conditional on TD" in e2e or "under premise TD" in e2e),
        ("QROM Theorem 1-Q statement mentions TD",
         "TD" in qrom[qrom.find("**Theorem 1-Q.**"):qrom.find("**Theorem 1-Q.**") + 1500]),
        ("QROM Theorem 1-Q' statement mentions TD",
         "TD" in qrom[qrom.find("**Theorem 1-Q'.**"):qrom.find("**Theorem 1-Q'.**") + 1500]),
        ("QROM 5.2 (c) points to TD", "only under premise TD" in qrom),
        ("QROM section 26 still says 'changes section 9.7 only'", "Revision 12 changes section 9.7 only" in qrom),
        ("main section 9, first bullet, still gives the TV/AVT unconditional form without TD",
         "a separate term for the timely validity verdict TV" in sec9 and "TD" not in sec9),
        ("main section 6 'Theorem 1 still holds with no condition on censorship' (no TD)",
         "Theorem 1 still holds with no condition on censorship" in main),
        ("E2E 3.4 item 2 still: 'all candidate inputs are distinct except with probability **delta_R'",
         "all candidate inputs are distinct except with probability **delta_R <= N_T'^2 2^-257**" in e2e),
        ("E2E 3.3 parenthetical: delta_R bounds the at most N_T' candidates 'that the budget allows'",
         "candidates that the budget allows" in e2e),
    ]
    for t, v in items:
        out(f"    {t}: {v}")
    expected = [False, False, False, False, True, True, True, True, True, True]
    ok = [v for _, v in items] == expected
    verdict("C8", ok, "TD reached the main note and QROM 5.2 (c) only; E2E, the QROM theorem statements, main sections "
            "6 and 9 and QROM section 26 are stale; E2E 3.4 item 2 keeps the uncapped delta_R sentence")


def main():
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    c7()
    c8()
    out()
    out(f"{sum(1 for _, v in RESULTS if v)} of {len(RESULTS)} checks as expected")


main()
