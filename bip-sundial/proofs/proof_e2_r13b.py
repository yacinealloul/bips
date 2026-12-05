"""Answers to the ninth internal check (PROOF-E2-CHECK9.md) in the three E2 notes.

PROOF-E2.md revision 13 (second part), PROOF-E2-QROM.md revision 11 (second part), PROOF-E2-E2E.md revision 7
(third part). Run with `python3 -I -B proof_e2_r13b.py` (standard library only); a second run prints the same bytes.

  T1  The budget cap TB is an analysis cap of E_ideal only (check 9 finding 1). The event TB_fire, "the setup of the
      uncapped experiment makes more than 14 N_A candidate subtree evaluations", is charged:
      Pr[TB_fire and premise R] <= C(14 N_A, 13 N_A) p^(13 N_A), p = N_A 2^-128 (1 + 2^-63). The bound is checked
      against the exact probability on small populations (exact rationals), then evaluated at both budgets. The
      optional per-root wallet rule (at most 14 C_lab candidate evaluations per root) is evaluated as a liveness
      figure.
  T2  Figures with the TB charge added: Theorem RC (ii), Lemma BB and the composed bound, at Q = 1 and Q = 2^128,
      their maxima of log2(B/Q) on a 2,049-point grid and convexity, with 2^-1000 (an upper bound on the charge
      at either budget, since N_A >= 1) added to every bound. Every printed digit must stay.
  T3  Coinc' is contained in (B_treeown+ or not Good'), and not in B_treeown+ alone (check 9 nit 5): exact
      enumeration of a toy with two labels, two births each, anchors and subtree inputs allowed to repeat.
  T4  An unheld slot is uniform given the owner state for V in Good', and is a point mass otherwise (check 9 nit 4).
  T5  The N_X cap must be a rule of every run, Ref included (check 9 finding 3): an unhalted run with no rule can
      exceed the union bound; with the rule it cannot.
  T6  Text: the stale citations of the main note are gone, and the answers are where the notes say they are.
"""
import itertools
import os
from math import comb
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 100
DEC = Decimal
PASS = []
HERE = os.path.dirname(os.path.abspath(__file__))


def say(s=""):
    print(s)


def check(name, ok):
    PASS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + name)


def pw(e):
    return DEC(2) ** DEC(e)


LN2 = DEC(2).ln()


def log2(x):
    return DEC(x).ln() / LN2


def log2_binom_ub(nn, k):
    """upper bound on log2 C(nn, k): nn H2(k / nn)"""
    x = DEC(k) / DEC(nn)
    return DEC(nn) * (-(x * log2(x)) - (1 - x) * log2(1 - x))


# ------------------------------------------------------------------------------------------------ T1 TB charge
def exact_fire(caps, S, cap_factor=14):
    """Exact Pr[total candidates > cap_factor N] for roots with the given label caps, salts uniform in a set of S
    values, each label retrying until its salt avoids the earlier accepted salts of its root (fixed order)."""
    N = sum(caps)
    lim = cap_factor * N
    dist = {0: F(1)}  # total so far (<= lim) -> probability
    over = F(0)
    for c in caps:
        for i in range(c):
            q = F(i, S)  # discard probability of a candidate of the i-th label of this root
            new = {}
            for tot, pr in dist.items():
                # k candidates with probability q^(k-1) (1 - q)
                k = 1
                while tot + k <= lim:
                    new[tot + k] = new.get(tot + k, F(0)) + pr * q ** (k - 1) * (1 - q)
                    k += 1
                over += pr * q ** (k - 1)  # still discarding at candidate lim - tot + 1
            dist = new
    return over


def t1():
    say("T1  the TB cap is charged: Pr[TB_fire and R] <= C(14 N_A, 13 N_A) p^(13 N_A), p = N_A 2^-128 (1 + 2^-63)")
    ok = True
    # exact check of the counting bound on small populations
    for caps, S in (([1, 1], 2), ([2, 1], 3), ([2, 2], 3), ([3], 4), ([2, 2, 1], 5), ([3, 2], 4)):
        N = sum(caps)
        ex = exact_fire(caps, S)
        p = F(max(caps), S)
        bound = comb(14 * N, 13 * N) * p ** (13 * N)
        good = ex <= bound
        ok &= good
        exs = "0" if ex == 0 else f"2^{float(log2(DEC(ex.numerator)) - log2(DEC(ex.denominator))):.3f}"
        say(f"    caps {caps}, {S} salt values: exact Pr[TB fires] = {exs}"
            f" <= bound 2^{float(log2(DEC(bound.numerator)) - log2(DEC(bound.denominator))):.3f}: {good}")
    # the entropy form is an upper bound on the exact binomial (spot checks)
    for nn in (14, 28, 70, 140):
        k = 13 * nn // 14
        ok &= log2(DEC(comb(nn, k))) <= log2_binom_ub(nn, k)
    say("    log2 C(14 N, 13 N) <= 14 N H2(1/14) on spot checks: True" if ok else "    entropy bound check failed")
    res = {}
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        p_log = DEC(e) - 128 + log2(1 + pw(-63))
        per = log2_binom_ub(14 * NA, 13 * NA) / NA + 13 * p_log
        res[bud] = per
        # optional per-root rule: each root of cap c fires with prob <= 2^(c g(c)), g increasing in c, so every root
        # is below 2^g(N_A) (c >= 1, g < 0); a union over at most N_A roots
        root_rule = per + DEC(e)
        say(f"    budget {bud:2}: Pr[TB_fire and R] <= 2^({float(per):.3f} N_A) = 2^{float(per * NA):.4e}; "
            f"per-root rule (liveness only): some root stops with probability <= 2^{float(root_rule):.1f}")
        ok &= per < -1000 and root_rule < -1000
    say("    the not-R part of TB_fire is the same event not R that the salt term already absorbs (5.5), so the only "
        "new term is eps_TB")
    check("T1 the TB charge eps_TB is at most 2^(-1242.803 N_A) (I) and 2^(-1138.803 N_A) (II); the counting bound "
          "holds exactly on six small populations", ok and f"{float(res['I']):.3f}" == "-1242.803"
          and f"{float(res['II']):.3f}" == "-1138.803")


# ------------------------------------------------------------------------------------------------ T2 figures
L = 1023
KK = 3072
NE = 943632
M = 2
NPV = 44
NBETA = DEC(2) ** 20 * NPV
NX = pw(40)
VF = 1237
OWN = 4987
n = 320
b = 320
BUD = {"I": dict(NA=pw(32), NT=pw(36), NI=pw(40), NW=pw(32)),
       "II": dict(NA=pw(40), NT=pw(44), NI=pw(44), NW=pw(40))}
TBC = pw(-1000)  # an upper bound on eps_TB at either budget


def parts(B):
    NA, NT = B["NA"], B["NT"]
    eS = max(64 * M * L * NPV, NA, M * NBETA, 2 * M * NBETA) * pw(-n)
    ng = (NA * NBETA * (L + KK)) ** 2 * pw(-(n + 1))
    bs = NA ** 3 * pw(-257)
    tr = (NT + 2 * NA * NBETA) ** 2 * pw(-(b + 1))
    sp = NX * NA * NBETA * pw(-n)
    return eS, ng, bs, tr, sp


def RC(B, Q, tb):
    eS, ng, bs, tr, sp = parts(B)
    return ng + bs + tr + (sp.sqrt() + 2 * Q * eS.sqrt()) ** 2 + tb


def epsG(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return (Q * eS + 8 * (Q + 1) ** 2 * (M * NBETA * pw(-n) + 64 * NE * pw(-320) + B["NT"] * pw(-b))
            + 632 * (Q + B["NI"] + 1) ** 3 * pw(-512) + tr + sp)


def BB(B, Q, tb):
    eS, ng, bs, tr, sp = parts(B)
    return (epsG(B, Q).sqrt() + 2 * Q * eS.sqrt()) ** 2 + ng + bs + tb


def BF(B, Q):
    Nfb = B["NT"]
    return ((8 * (Q + 1) ** 2 * pw(-320) + OWN * Nfb * pw(-320)).sqrt() + 2 * Q * pw(-160)) ** 2 + Nfb ** 2 * pw(-257)


def COMP(B, Q, tb):
    NW = B["NW"]
    es = NW * (pw(-320) + pw(-320))
    ds = NW ** 2 * (pw(-321) + pw(-321))
    dR = B["NT"] ** 2 * pw(-257)
    return ((BB(B, Q, tb) + dR + BF(B, Q + VF)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def scan(fun, B, tb):
    N = 2048
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = [log2(fun(B, pw(t), tb)) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= DEC("-1e-30") for i in range(1, N))
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i], convex


def t2():
    say("T2  figures with the TB charge added (2^-1000 >= eps_TB), 100 digits")
    printed = {("RC", "I"): ("-160.999999350", None), ("RC", "II"): ("-136.999999997", None),
               ("BB", "I"): ("-160.999999350", "-24.527598014"), ("BB", "II"): ("-136.999999997", "-16.530308199"),
               ("composed", "I"): ("-160.999999178", "-23.972236621"),
               ("composed", "II"): ("-136.999999997", "-15.974472112")}
    funs = {"RC": RC, "BB": BB, "composed": COMP}
    ok = True
    for bud in ("I", "II"):
        B = BUD[bud]
        for name in ("RC", "BB", "composed"):
            fun = funs[name]
            v1 = log2(fun(B, DEC(1), TBC))
            v128 = log2(fun(B, pw(128), TBC))
            mx, at, cv = scan(fun, B, TBC)
            p1, p128 = printed[(name, bud)]
            same = f"{v1:.9f}" == p1 and (p128 is None or f"{v128:.9f}" == p128)
            # the charge is below the working precision relative to the bound
            rel = log2(TBC) - log2(fun(B, DEC(1), 0))
            same &= fun(B, DEC(1), TBC) - fun(B, DEC(1), 0) <= TBC
            ok &= same and cv and mx <= -128
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at 2^{float(at):g}"
                f"  convex {cv}  printed digits kept {same}  charge/bound at Q=1 2^{float(rel):.1f}")
    c2 = log2(COMP(BUD["II"], pw(128), TBC)) - 128
    say(f"    budget II composed: log2(B/Q) at Q = 2^128 = {c2:.6f}")
    ok &= f"{c2:.6f}" == "-143.974472"
    check("T2 with eps_TB charged every printed recovery digit stays (RC, BB, composed, both budgets); every row "
          "convex; criterion met", ok)


# ------------------------------------------------------------------------------------------------ T3 Coinc'
def t3():
    say("T3  Coinc' is contained in (B_treeown+ or not Good'), not in B_treeown+ alone")
    pairs = [(lab, beta) for lab in (0, 1) for beta in (0, 1)]
    leaf_inputs = [(g, beta) for g in (0, 1) for beta in (0, 1)]
    total = in_coinc = contained = 0
    witness = None
    for G in itertools.product((0, 1), repeat=4):          # anchors G(lambda, beta); Good' = G injective
        Gd = dict(zip(pairs, G))
        good = len(set(G)) == 4
        for P in itertools.product((0, 1), repeat=2):      # subtree inputs; equal inputs = premise R fails
            for Hl in itertools.product(range(3), repeat=4):  # H at the four possible candidate leaf inputs
                Hld = dict(zip(leaf_inputs, Hl))
                for Hs in itertools.product(range(3), repeat=2):  # H at the two possible subtree inputs
                    total += 1
                    Bv = [Hs[P[0]], Hs[P[1]]]
                    cin = {pr: (Gd[pr], pr[1]) for pr in pairs}
                    slot = {pr: Hld[cin[pr]] for pr in pairs}
                    pool = {pr: tuple(sorted((slot[pr], Bv[pr[0]]))) for pr in pairs}
                    coinc = any(pool[a] == pool[c] for a, c in itertools.combinations(pairs, 2))
                    # owner tree inputs with outputs: subtree inputs (one per label), candidate leaf inputs; the pool
                    # roots are left out, which only shrinks B_treeown+ and so strengthens the containment test
                    owner = {("sub", P[0]): Bv[0], ("sub", P[1]): Bv[1]}
                    for pr in pairs:
                        owner[("leaf",) + cin[pr]] = slot[pr]
                    vals = list(owner.values())
                    treeown = len(set(vals)) < len(vals)
                    if coinc:
                        in_coinc += 1
                        if treeown or not good:
                            contained += 1
                        if not treeown and witness is None:
                            witness = (G, P, Hl, Hs)
    say(f"    {total} configurations, Coinc' in {in_coinc}, of which inside (B_treeown+ or not Good'): {contained}")
    w_ok = False
    if witness is not None:
        G, P, Hl, Hs = witness
        Gd = dict(zip(pairs, G))
        same_input = [(a, c) for a, c in itertools.combinations(pairs, 2) if (Gd[a], a[1]) == (Gd[c], c[1])]
        w_ok = bool(same_input) and P[0] == P[1]
        say(f"    a Coinc' outcome with no owner collision (even with injective pool roots): anchors {G}, subtree "
            f"inputs {P}; pairs with the same candidate leaf input {same_input} (so not Good', and premise R fails)")
    check("T3 every Coinc' outcome is in B_treeown+ or not Good'; some Coinc' outcome is in neither B_treeown+ nor "
          "Good' (the old wording 'Coinc' implies B_treeown+' is false, the corrected one holds)",
          in_coinc > 0 and contained == in_coinc and w_ok)


# ------------------------------------------------------------------------------------------------ T4 nit 4
def t4():
    say("T4  the law of an unheld slot given the owner's read slot, for V in Good' and outside it")
    k = 4
    res = {}
    for name, same_anchor in (("Good'", False), ("not Good'", True)):
        laws = set()
        for s0 in range(k):
            cnt = {v: 0 for v in range(k)}
            # H at the created pair's leaf input is s0; the uncreated pair reads H at its own leaf input, which is
            # the same input when the anchors are equal
            for h_other in range(k):
                s1 = s0 if same_anchor else h_other
                cnt[s1] += 1
            laws.add(tuple(F(cnt[v], k) for v in range(k)))
        uniform = laws == {tuple(F(1, k) for _ in range(k))}
        res[name] = uniform
        say(f"    {name:9s}: unheld slot uniform given the read slot: {uniform}")
    check("T4 the unheld slot is uniform given the owner state for V in Good' and is not otherwise, so the sentence "
          "needs 'for V in Good''", res["Good'"] and not res["not Good'"])


# ------------------------------------------------------------------------------------------------ T5 N_X rule
def t5():
    say("T5  the N_X cap as a rule of every run: a never-issued root D uniform in NO values, an unhalted adversary")
    ok = True
    for NO, NXs in ((8, 2), (16, 3)):
        # without the rule the unhalted adversary publishes every value: Spoof with probability 1
        pr_free = F(1)
        # with the rule (views hold at most N_X distinct programs in every run), whatever the N_X values
        pr_rule = max(F(sum(1 for d in range(NO) if d in set(choice)), NO)
                      for choice in itertools.combinations(range(NO), NXs))
        bound = F(NXs, NO)
        say(f"    NO = {NO}, N_X = {NXs}: no rule {pr_free} > bound {bound}; with the rule, worst choice {pr_rule} "
            f"<= {bound}")
        ok &= pr_free > bound and pr_rule <= bound
    check("T5 the union over N_X programs holds in Ref only if N_X is a rule of every run", ok)


# ------------------------------------------------------------------------------------------------ T6 text
def t6():
    say("T6  text")

    def read(name):
        return open(os.path.join(HERE, name), encoding="utf-8").read()

    main, qrom, e2e = read("PROOF-E2.md"), read("PROOF-E2-QROM.md"), read("PROOF-E2-E2E.md")
    flat = lambda s: " ".join(s.split())
    fm, fq, fe = flat(main), flat(qrom), flat(e2e)
    tests = [
        ("main: section 3 no longer credits E2E revision 6 with the bound",
         "Its revision 6 (after external review round 11, which held the quantitative part) charges" not in fm),
        ("main: section 7 cites revision 7", "(Theorem RC, revision 6)" not in fm and "(Theorem RC, revision 7" in fm),
        ("main: section 8 row no longer cites revision 5", "discharged in draft by Theorem RC of `PROOF-E2-E2E.md` revision 5" not in fm),
        ("main: DESC row no longer says 'rebuilt in revision 6 ... unchecked' as the current proof",
         "the quantitative part rebuilt in revision 6 with Lemma DP, unchecked)" not in fm),
        ("main: open list asks for an external check of E2E revision 7",
         "an external check of `PROOF-E2-E2E.md` revision 7" in fm),
        ("main: section 14.13 present", "### 14.13 Revision 13, second part" in main),
        ("E2E: TB no longer 'costs liveness, not security' unqualified", "it costs liveness, not security. So" not in fe),
        ("E2E: eps_TB charged in 5.6", "eps_TB" in fe and "TB_fire" in fe),
        ("E2E: RC3 states where its determinism holds", "RC3's determinism" in fe),
        ("E2E: N_X a rule of every run", "a rule of every run" in fe),
        ("E2E: 'without conditioning on Gamma' replaced", "This holds in Ref **without conditioning on Gamma**" not in fe),
        ("E2E: Coinc' wording", "and it implies B_treeown+" not in fe and "B_treeown+ or not Good'" in fe),
        ("E2E: header (d) RC8 qualified", "A sweep rule (RC8) bounds the exposure;" not in fe),
        ("E2E: section 7 cites round 12's NO-GO", "round 11 gave end to end NO-GO;" not in fe),
        ("E2E: section 19 present", "## 19. Revision 7, third part" in e2e),
        ("QROM: eps_TB and the N_X rule in 9.7", "eps_TB" in fq and "a rule of every run" in fq),
        ("QROM: 'without conditioning on Gamma' replaced", "This is used **without conditioning on Gamma**" not in fq),
        ("QROM: section 25 present", "## 25. Revision 11, second part" in qrom),
    ]
    ok = True
    for name, t in tests:
        say(f"    {name}: {t}")
        ok &= t
    check("T6 the answers to check 9 are in the three notes, and the stale passages are gone", ok)


t1()
t2()
t3()
t4()
t5()
t6()
say()
say(f"{sum(PASS)} of {len(PASS)} checks pass")
