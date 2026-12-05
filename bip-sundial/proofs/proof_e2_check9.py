"""Ninth internal check of the E2 notes (PROOF-E2.md rev 13, PROOF-E2-QROM.md rev 11, PROOF-E2-E2E.md rev 7).

Independent of the authors' proof_e2_e2e7.py: written from the displays in the notes, not from that script.
Run with `python3 -I proof_e2_check9.py` (standard library only); a second run must print the same bytes.

  K1  Figures. Theorem RC (ii), Lemma BB (printed and outside-charged), BB + Adv_fb, the composed bound with Lemma W
      (v1, s = k_in = 320) and Theorem F's B_F(Q + V_F), recomputed from the displays of E2E 5.5, 5.6, 3.3, 3.1
      and 4.7, at 100 significant digits. The maximum of log2(B/Q) over 1 <= Q <= 2^128 is taken on a 2,049-point
      grid in log2 Q, with second differences checked (convex, so the endpoints decide).
  K2  The coupling's joint law, on an exact toy that would detect a wrong swap. Full Branch40 tables on every sorted
      pair of a 3-value set (6 inputs, outputs in {0,1}): 4,096 table pairs (H, R) per setup configuration
      (two labels, B values and three slots, 243 configurations). For each candidate coupling, test (i) that
      (H, R) -> (C, D) is a bijection for every configuration and (ii) that (C, D) is independent of the
      configuration. The correct coupling (swap on the pool set P) passes. Four wrong couplings are run:
      swap nowhere, swap everywhere, a partition that also depends on H on Branch40 (an unread input), and a
      setup value B computed from the Branch40 table itself (D5 violated). Each must fail some test.
  K3  The reference run on one exact toy combining the within-label and the cross-label collision: label 0 with two
      births (issued), label 1 with one birth (never issued), values in a set of 3 or 4, Branch40 outputs in
      {0,1}, a pre-issuance query whose answer chooses the birth, an attack query after issuance, an adaptive third
      query, a view of programs, and a restore scan (real scan in M, Scan_I in Ref) at the end. Tables are
      enumerated lazily (every entry either run reads; exact rationals). Checks: pointwise agreement of M and Ref
      off Coinc' (stronger than on Gamma); Spoof and the scan output equal there; disagreement only on Coinc';
      in Ref the conditional law of an unheld slot given the transcript is uniform, in M it is not (round 12's
      counterexample); the projected masses and the Spoof union bound. Wrong couplings break pointwise agreement.
  K4  Tree exception: r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2, exact on rationals with perfect squares, and the
      decomposition of eps_G' used (a contains event (a) and Spoof; r is the B_treeown+ term only).
  K5  delta_R absorption and the TB cap: the ratio of the absorption inequality, and a bound on the probability that
      the population cap of 14 N_A candidate subtree evaluations fires in E_ideal (it is not a wallet rule).
  K6  Text checks: places where the notes still quote revision 6 of the E2E note for the recovery bound.
"""
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as F

getcontext().prec = 100
DEC = Decimal
OUT = []
PASS = []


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


# ------------------------------------------------------------------------------------------------- K1 figures
# Parameters, from PROOF-E2.md (K <= 3,072, N_e <= 943,632, m = 2), PROOF-E2-E2E.md section 1 (budgets, N_beta,
# N_X, N_W) and 4.7 (V_F, 4,987).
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


def parts(B):
    NA, NT, NI = B["NA"], B["NT"], B["NI"]
    eS = max(64 * M * L * NPV, NA, M * NBETA, 2 * M * NBETA) * pw(-n)
    ng = (NA * NBETA * (L + KK)) ** 2 * pw(-(n + 1))
    bs = NA ** 3 * pw(-257)
    tr = (NT + 2 * NA * NBETA) ** 2 * pw(-(b + 1))
    sp = NX * NA * NBETA * pw(-n)
    return eS, ng, bs, tr, sp


def RC(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return ng + bs + tr + (sp.sqrt() + 2 * Q * eS.sqrt()) ** 2


def epsG(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return (Q * eS + 8 * (Q + 1) ** 2 * (M * NBETA * pw(-n) + 64 * NE * pw(-320) + B["NT"] * pw(-b))
            + 632 * (Q + B["NI"] + 1) ** 3 * pw(-512) + tr + sp)


def BB(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return (epsG(B, Q).sqrt() + 2 * Q * eS.sqrt()) ** 2 + ng + bs


def BBout(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return ng + bs + tr + ((epsG(B, Q) - tr).sqrt() + 2 * Q * eS.sqrt()) ** 2


def BF(B, Q):
    Nfb = B["NT"]
    return ((8 * (Q + 1) ** 2 * pw(-320) + OWN * Nfb * pw(-320)).sqrt() + 2 * Q * pw(-160)) ** 2 + Nfb ** 2 * pw(-257)


def ADV(B, Q):
    return BF(B, Q + VF)


def COMP(B, Q, inner=BB):
    NW = B["NW"]
    es = NW * (pw(-320) + pw(-320))
    ds = NW ** 2 * (pw(-321) + pw(-321))
    dR = B["NT"] ** 2 * pw(-257)
    return ((inner(B, Q) + dR + ADV(B, Q)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def f_of(fun, B):
    return lambda t: log2(fun(B, pw(t))) - DEC(t)


def maxsearch(g):
    """max of g on a grid of [0, 128] and a convexity test by second differences (a convex g peaks at an endpoint)"""
    N = 2048
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = [g(t) for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= DEC("-1e-30") for i in range(1, N))
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i], convex, ys[0], ys[-1]


def fmt(x, d=9):
    return f"{float(x):.{d}f}" if abs(x) < 1e6 else str(x)


def k1():
    say("K1  figures, recomputed from the displays (100 digits)")
    rows = [("Theorem RC (ii)", RC), ("Lemma BB, printed", BB), ("Lemma BB, outside-charged", BBout),
            ("BB + Adv_fb", lambda B, Q: BB(B, Q) + ADV(B, Q)), ("composed (Lemma W v1, 320)", COMP),
            ("composed, outside-charged", lambda B, Q: COMP(B, Q, BBout)), ("Theorem F, B_F(Q + V_F)", ADV)]
    res = {}
    ok = True
    for bud in ("I", "II"):
        B = BUD[bud]
        for name, fun in rows:
            v1 = log2(fun(B, DEC(1)))
            v128 = log2(fun(B, pw(128)))
            mx, at, cv, y0, y1 = maxsearch(f_of(fun, B))
            res[(name, bud)] = (v1, v128, mx, at, cv)
            say(f"    {bud:2} {name:28s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at "
                f"2^{float(at):g}  convex {cv}")
            ok &= cv and (mx <= -128 or name.startswith("Theorem F"))
        exc = RC(B, pw(128)) / pw(-30 if bud == "I" else -22) - 1
        say(f"    {bud:2} Theorem RC at 2^128 / 2^{-30 if bud == 'I' else -22} - 1 = 2^{log2(exc):.2f}")
        ok &= abs(log2(exc) + DEC("95.27")) < DEC("0.01")
        eS, ng, bs, tr, sp = parts(B)
        say(f"    {bud:2} parts: not Good' 2^{log2(ng):.6f}, B_salt 2^{log2(bs):.6f}, B_treeown+ 2^{log2(tr):.6f}, "
            f"masked union 2^{log2(sp):.6f}, eps_S' 2^{log2(eS):.6f}")
    printed = {("Theorem RC (ii)", "I", 0): "-160.999999350", ("Theorem RC (ii)", "II", 0): "-136.999999997",
               ("Lemma BB, printed", "I", 0): "-160.999999350", ("Lemma BB, printed", "II", 0): "-136.999999997",
               ("Lemma BB, printed", "I", 1): "-24.527598014", ("Lemma BB, printed", "II", 1): "-16.530308199",
               ("composed (Lemma W v1, 320)", "I", 0): "-160.999999178",
               ("composed (Lemma W v1, 320)", "II", 0): "-136.999999997",
               ("composed (Lemma W v1, 320)", "I", 1): "-23.972236621",
               ("composed (Lemma W v1, 320)", "II", 1): "-15.974472112",
               ("Theorem F, B_F(Q + V_F)", "I", 1): "-59.456893394",
               ("Theorem F, B_F(Q + V_F)", "II", 1): "-59.456893394"}
    mism = [k for k, v in printed.items() if f"{res[(k[0], k[1])][k[2]]:.9f}" != v]
    say(f"    printed digits (E2E 5.5, 5.6, 17; QROM 9.7) against this recomputation: "
        f"{'all equal' if not mism else 'MISMATCH ' + str(mism)}")
    ok &= not mism
    c2 = res[("composed (Lemma W v1, 320)", "II")]
    say(f"    budget II composed: max log2(B/Q) {c2[2]:.9f} at Q = 2^{float(c2[3]):g}; log2(B/Q) at 2^128 "
        f"{c2[1] - 128:.6f}")
    ok &= f"{c2[1] - 128:.6f}" == "-143.974472"
    # the printed form equals the outside-charged one to 9 decimals, and is never below it
    gap = min(log2(BB(BUD[bd], pw(t))) - log2(BBout(BUD[bd], pw(t))) for bd in ("I", "II") for t in range(0, 129, 4))
    say(f"    smallest log2(printed BB) - log2(outside-charged BB) on a grid: {float(gap):.3e}")
    ok &= gap >= 0
    # Theorem F reaches one at 2^157.73
    lo, hi = DEC(150), DEC(165)
    for _ in range(200):
        mid = (lo + hi) / 2
        if BF(BUD["I"], pw(mid)) < 1:
            lo = mid
        else:
            hi = mid
    say(f"    B_F(Q) = 1 at Q = 2^{lo:.2f}")
    ok &= f"{lo:.2f}" == "157.73"
    check("K1 every printed recovery digit of the three notes is reproduced independently; every row convex, "
          "criterion met (RC, BB, composed at both budgets)", ok)
    return res


# ------------------------------------------------------------------------------------------------- K2 coupling law
def sortp(x, y):
    return (x, y) if x <= y else (y, x)


def k2():
    say("K2  the coupling's joint law (full Branch40 tables; would a wrong swap be detected?)")
    V = 3
    dom = [sortp(x, y) for x in range(V) for y in range(V) if x <= y]
    idx = {z: i for i, z in enumerate(dom)}
    nd = len(dom)
    full = (1 << nd) - 1
    UNREAD = idx[(0, 0)]

    def mask_of(zs):
        m = 0
        for z in zs:
            m |= 1 << idx[z]
        return m

    def configs():
        # labels 0 (two births) and 1 (one birth); B values and slots
        for B0, B1, s00, s01, s10 in itertools.product(range(V), repeat=5):
            P = {sortp(s00, B0), sortp(s01, B0), sortp(s10, B1)}
            yield (B0, B1, s00, s01, s10), mask_of(P)

    def run(rule):
        bij_all = True
        joint = {}
        nconf = 0
        for cfg, Pm in configs():
            nconf += 1
            seen = set()
            for H in range(1 << nd):
                Pmm = Pm
                if rule == "dep_on_H":
                    Pmm = Pm | (((H >> UNREAD) & 1) << UNREAD)
                for R in range(1 << nd):
                    if rule == "correct" or rule == "dep_on_H":
                        C = (R & Pmm) | (H & ~Pmm & full)
                        Dt = (H & Pmm) | (R & ~Pmm & full)
                    elif rule == "none":
                        C, Dt = H, R
                    elif rule == "all":
                        C, Dt = R, H
                    seen.add((C, Dt))
                    key = (cfg, C, Dt)
                    joint[key] = joint.get(key, 0) + 1
            bij_all &= len(seen) == 1 << (2 * nd)
        # independence of (C, D) from the configuration: every (cfg, C, D) has the same count
        indep = len(set(joint.values())) == 1 and len(joint) == nconf << (2 * nd)
        return bij_all, indep

    def run_d5():
        """B0 is computed from the Branch40 table (D5 violated): B0 = H at the input (1, 2) mod V. Then P depends on
        H on Branch40 and the swap on P is applied with that P."""
        zB = idx[(1, 2)]
        joint = {}
        cnt = 0
        for B1, s00, s01, s10 in itertools.product(range(V), repeat=4):
            for H in range(1 << nd):
                B0 = (H >> zB) & 1
                Pm = mask_of({sortp(s00, B0), sortp(s01, B0), sortp(s10, B1)})
                for R in range(1 << nd):
                    C = (R & Pm) | (H & ~Pm & full)
                    Dt = (H & Pm) | (R & ~Pm & full)
                    cnt += 1
                    k = (B0, C, Dt)
                    joint[k] = joint.get(k, 0) + 1
        # independence of (C, D) from B0
        pB = {}
        pCD = {}
        for (B0, C, Dt), c in joint.items():
            pB[B0] = pB.get(B0, 0) + c
            pCD[(C, Dt)] = pCD.get((C, Dt), 0) + c
        indep = all(F(joint.get((B0, C, Dt), 0), cnt) == F(pB[B0], cnt) * F(pCD[cd], cnt)
                    for B0 in pB for cd in pCD for (C, Dt) in [cd])
        unif = len(set(pCD.values())) == 1
        return unif, indep

    results = {}
    for rule in ("correct", "none", "all", "dep_on_H"):
        results[rule] = run(rule)
        say(f"    coupling {rule:9s}: bijection for every configuration {results[rule][0]}; (C, D) independent "
            f"of the configuration and uniform {results[rule][1]}")
    d5 = run_d5()
    say(f"    coupling on P with B computed from H on Branch40 (D5 violated): (C, D) uniform {d5[0]}; independent "
        f"of B {d5[1]}")
    ok = (results["correct"] == (True, True) and results["dep_on_H"] != (True, True) and not d5[1])
    # "none" and "all" preserve the law; they are wrong couplings that only the agreement test (K3) detects
    ok &= results["none"] == (True, True) and results["all"] == (True, True)
    say("    'none' and 'all' preserve the law (a law test alone cannot detect them); K3 detects them by agreement")
    check("K2 the swap on the setup-fixed pool set preserves the joint law for every configuration; a partition that "
          "reads H on Branch40, or a setup value computed from Branch40, is detected by the law test", ok)


# ------------------------------------------------------------------------------------------------- K3 reference run
class Need(Exception):
    pass


class Tab:
    def __init__(self, asg):
        self.a = asg

    def get(self, t, z):
        k = (t, z)
        if k not in self.a:
            raise Need(k)
        return self.a[k]


def coupled(rule, P, opened_hint):
    """returns functions C(z), D(z) from H, R given the rule; P is the setup pool set"""
    def C(tab, z):
        sw = in_swap(rule, P, z, tab, opened_hint)
        return tab.get("R", z) if sw else tab.get("H", z)

    def Dd(tab, z):
        sw = in_swap(rule, P, z, tab, opened_hint)
        return tab.get("H", z) if sw else tab.get("R", z)
    return C, Dd


def in_swap(rule, P, z, tab, hint):
    if rule == "correct":
        return z in P
    if rule == "none":
        return False
    if rule == "all":
        return True
    if rule == "P_minus_issued":
        return z in P and z != hint.get("zs")
    raise ValueError(rule)


def toy3(V, policies, rules):
    labels = [(0, 0), (0, 1), (1, 0)]
    NO = 2
    FIX = (V - 1, V - 1)
    stats = {}
    agree = {r: True for r in rules}
    ok_scan = True
    diff_only_coinc = True
    n_diff = 0
    reveal = [0, 0]
    tot = F(0)
    # conditional law of the unheld slots given the transcript
    condR = {}
    condM = {}
    mass_ok = True
    spoof_ok = True
    for pi, pol in enumerate(policies):
        st = {"MG": [F(0)] * 3, "RG": [F(0)] * 3, "R": [F(0)] * 3, "Bd": [F(0)] * 3, "MS": F(0), "RS": F(0),
              "RSb": F(0)}
        for cfg in itertools.product(range(V), repeat=5):
            B = (cfg[0], cfg[1])
            s = {(0, 0): cfg[2], (0, 1): cfg[3], (1, 0): cfg[4]}
            pool = {u: sortp(s[u], B[u[0]]) for u in labels}
            P = set(pool.values())
            coinc = len(P) < 3
            wcfg = F(1, V ** 5)
            stack = [{}]
            while stack:
                asg = stack.pop()
                tab = Tab(asg)
                try:
                    out = {}
                    for rule in rules:
                        out[rule] = (run_m(pol, B, s, pool, labels, tab, FIX), run_ref(pol, B, s, pool, labels, tab,
                                                                                         rule, P, FIX))
                except Need as e:
                    for v in range(NO):
                        a2 = dict(asg)
                        a2[e.args[0]] = v
                        stack.append(a2)
                    continue
                w = wcfg * F(1, NO ** len(asg))
                tot += w if pi == 0 else 0
                for rule in rules:
                    m, r = out[rule]
                    same = m["tr"] == r["tr"] and m["spoof"] == r["spoof"] and m["hid"] == r["hid"]
                    if not coinc and not same:
                        agree[rule] = False
                    if rule == "correct":
                        if not same:
                            n_diff += 1
                            diff_only_coinc &= coinc
                        if not coinc and not m["spoof"] and m["scan"] != r["scan"]:
                            ok_scan = False
                if "correct" not in out:
                    continue
                m, r = out["correct"]
                if pol["attack"] and m["tr"][3] is not None and m["tr"][3] != m["tr"][2]:
                    reveal[0] += 1
                    zs = pool[(0, m["tr"][1])]
                    reveal[1] += any(pool[u] == zs for u in labels if u != (0, m["tr"][1]))
                for k in range(3):
                    if r["hid"][k] is None:
                        continue
                    st["MG"][k] += w * (not coinc and m["hid"][k])
                    st["RG"][k] += w * (not coinc and r["hid"][k])
                    st["R"][k] += w * r["hid"][k]
                    q = r["q"][k]
                    unc = [u for u in labels if u != (0, r["tr"][1])] if k > 0 else labels
                    st["Bd"][k] += w * F(sum(1 for u in unc if B[u[0]] in q), V)
                st["MS"] += w * (not coinc and m["spoof"])
                st["RS"] += w * (not coinc and r["spoof"])
                nview = len(r["view"])
                st["RSb"] += w * F(nview * 2, NO)  # two unheld pairs, union bound with 1/NO each
                if pi == 0:
                    bst = r["tr"][1]
                    unheld = [u for u in labels if u != (0, bst)]
                    keyR = (B, bst, s[(0, bst)], r["tr"])
                    keyM = (B, bst, s[(0, bst)], m["tr"])
                    for u in unheld:
                        condR.setdefault((keyR, u), {}).setdefault(s[u], F(0))
                        condR[(keyR, u)][s[u]] += w
                        condM.setdefault((keyM, u), {}).setdefault(s[u], F(0))
                        condM[(keyM, u)][s[u]] += w
        for k in range(3):
            mass_ok &= st["MG"][k] == st["RG"][k] <= st["R"][k] <= st["Bd"][k]
        spoof_ok &= st["MS"] == st["RS"] <= st["RSb"]
        stats[pi] = st

    def uniform(d):
        vals = [d.get(x, F(0)) for x in range(V)]
        return len(set(vals)) == 1

    unifR = all(uniform(d) for d in condR.values())
    nonunifM = sum(1 for d in condM.values() if not uniform(d))
    return dict(agree=agree, scan=ok_scan, diff_only_coinc=diff_only_coinc, n_diff=n_diff, reveal=reveal,
                mass=mass_ok, spoof=spoof_ok, unifR=unifR, nonunifM=nonunifM, nM=len(condM), stats=stats, tot=tot)


def run_m(pol, B, s, pool, labels, tab, FIX):
    """masked run M with real leaf values: hidden = pool inputs of pairs not created ('at least one pair')"""
    hid0 = {pool[u] for u in labels}
    q1 = pol["q1"](B)
    a1 = None
    h1 = None
    if q1 is not None:
        h1 = q1 in hid0
        a1 = tab.get("R", q1) if h1 else tab.get("H", q1)
    bst = pol["f"](a1)
    star = (0, bst)
    zs = pool[star]
    p = tab.get("H", zs)
    unc = [u for u in labels if u != star]
    hid1 = {pool[u] for u in unc}
    q2 = pol["q2"](B, s[star])
    h2 = q2 in hid1
    a2 = tab.get("R", q2) if h2 else tab.get("H", q2)
    q3 = pol["q3"](B, s[star], p, a2)
    h3 = q3 in hid1
    a3 = tab.get("R", q3) if h3 else tab.get("H", q3)
    view = set(pol["X"](a1, a2, a3, p))
    progs = {u: tab.get("H", pool[u]) for u in labels}
    spoof = any(x == progs[u] for x in view for u in unc)
    # real scan: binds x to u if x equals the program of exactly one pair of the range (all labels)
    scan = set()
    for x in view:
        ms = [u for u in labels if progs[u] == x]
        if len(ms) == 1:
            scan.add((x, ms[0]))
    return {"tr": (a1, bst, p, a2, a3), "spoof": spoof, "hid": (h1, h2, h3), "scan": scan, "view": view,
            "q": (q1, q2, q3)}


def run_ref(pol, B, s, pool, labels, tab, rule, P, FIX):
    """unhalted issued-only reference run: Branch40 from C until an input opens, then D; Scan_I"""
    hint = {}
    C, Dd = coupled(rule, P, hint)
    hid0 = {pool[u] for u in labels}
    q1 = pol["q1"](B)
    a1 = None
    h1 = None
    if q1 is not None:
        h1 = q1 in hid0
        a1 = C(tab, q1)
    bst = pol["f"](a1)
    star = (0, bst)
    zs = pool[star]
    hint["zs"] = zs
    p = Dd(tab, zs)
    opened = {zs}
    unc = [u for u in labels if u != star]
    hid1 = {pool[u] for u in unc}

    def ans(z):
        return Dd(tab, z) if z in opened else C(tab, z)
    q2 = pol["q2"](B, s[star])
    h2 = q2 in hid1
    a2 = ans(q2)
    q3 = pol["q3"](B, s[star], p, a2)
    h3 = q3 in hid1
    a3 = ans(q3)
    view = set(pol["X"](a1, a2, a3, p))
    spoof = any(x == Dd(tab, pool[u]) for x in view for u in unc)
    scan = set()
    for x in view:
        if x == p:
            scan.add((x, star))
    return {"tr": (a1, bst, p, a2, a3), "spoof": spoof, "hid": (h1, h2, h3), "scan": scan, "view": view,
            "q": (q1, q2, q3)}


def make_policies(V):
    FIX = (V - 1, V - 1)
    pols = []
    q1s = [lambda B: None, lambda B: sortp(0, B[0]), lambda B: sortp(1, B[1])]
    fs = [lambda a: 0, lambda a: 0 if a is None else a % 2]
    q2s = [("attack", lambda B, ss: sortp(ss, B[0])), ("cross", lambda B, ss: sortp(ss, B[1])),
           ("guess0", lambda B, ss: sortp(0, B[0])), ("fix", lambda B, ss: FIX)]
    q3s = [lambda B, ss, p, a2: FIX,
           lambda B, ss, p, a2: sortp(ss, B[0]) if a2 != p else sortp(V - 1, B[1])]
    Xs = [lambda a1, a2, a3, p: (a2,), lambda a1, a2, a3, p: (a2, a3)]
    for q1, f, (nm, q2), q3, X in itertools.product(q1s, fs, q2s, q3s, Xs):
        pols.append({"q1": q1, "f": f, "q2": q2, "q3": q3, "X": X, "attack": nm == "attack"})
    return pols


def k3():
    say("K3  the reference run Ref against the masked run M (one toy: within-label and cross-label collisions)")
    ok_all = True
    for V in (3, 4):
        pols = make_policies(V)
        if V == 4:
            # the larger value set, with the attack and cross-label probes and both third queries, correct coupling
            # and one wrong one (runtime)
            pols = [p for i, p in enumerate(pols) if i % 48 in (0, 4, 9, 13, 16, 20, 25, 29, 33, 37, 41, 45)]
        rules = ["correct", "none", "all", "P_minus_issued"] if V == 3 else ["correct", "none"]
        res = toy3(V, pols, rules)
        say(f"    values in a set of {V}, {len(pols)} policies, Branch40 outputs in {{0,1}}, lazy exact enumeration")
        say(f"      correct coupling: M and Ref agree pointwise off Coinc' (transcript, Spoof, hidden indicators): "
            f"{res['agree']['correct']}; scan outputs equal off Coinc' and off Spoof: {res['scan']}")
        say(f"      disagreements: {res['n_diff']} leaves, all on Coinc': {res['diff_only_coinc']}; attack: answer "
            f"at the issued input != p in {res['reveal'][0]} leaves, an unheld slot repeats it in {res['reveal'][1]}")
        say(f"      Ref: every unheld slot uniform given (B, issued birth and slot, transcript): {res['unifR']}; "
            f"M: non-uniform in {res['nonunifM']} of {res['nM']} conditional laws")
        say(f"      masses Pr_M[not Coinc', call k hidden] = Pr_Ref[...] <= Pr_Ref[hidden] <= uniform-slot bound, "
            f"k = 1, 2, 3, every policy: {res['mass']}; Spoof: Pr_M[Spoof, not Coinc'] = Pr_Ref[...] <= union "
            f"bound: {res['spoof']}")
        st = res["stats"][1]
        say(f"      policy 1, k = 2: {st['MG'][1]} = {st['RG'][1]} <= {st['R'][1]} <= {st['Bd'][1]}")
        nzs = sum(1 for x in res["stats"].values() if x["MS"] > 0)
        nzm = sum(1 for x in res["stats"].values() if any(v > 0 for v in x["MG"]))
        st = res["stats"][0]
        say(f"      not degenerate: Pr_M[Spoof, not Coinc'] > 0 for {nzs} of {len(pols)} policies (policy 0: "
            f"{st['MS']} = {st['RS']} <= {st['RSb']}); a positive projected mass for {nzm} policies")
        ok_all &= nzs > 0 and nzm > 0
        wrong = {r: res["agree"][r] for r in rules if r != "correct"}
        say(f"      wrong couplings, pointwise agreement off Coinc': {wrong} (all must be False)")
        ok = (res["agree"]["correct"] and res["scan"] and res["diff_only_coinc"] and res["n_diff"] > 0
              and res["reveal"][0] == res["reveal"][1] > 0 and res["unifR"] and res["nonunifM"] > 0 and res["mass"]
              and res["spoof"] and not any(wrong.values()))
        ok_all &= ok
    check("K3 Ref with the correct swap agrees with M pointwise off Coinc' (Gamma included), the scan outputs agree "
          "before a Spoof, unheld slots are uniform given Ref's transcript and not given M's, the projected masses "
          "and the Spoof union bound hold; three wrong couplings break the agreement", ok_all)


# ------------------------------------------------------------------------------------------------- K4 tree exception
def k4():
    say("K4  the tree exception charged once outside the hybrid")
    ok = True
    sq = [F(0), F(1, 4), F(9, 16), F(1), F(25, 9), F(49)]
    root = {F(0): F(0), F(1, 4): F(1, 2), F(9, 16): F(3, 4), F(1): F(1), F(25, 9): F(5, 3), F(49): F(7)}
    hs = [F(0), F(1, 3), F(5)]
    for a in sq:
        for r in sq:
            if a + r not in root:
                continue
            for h in hs:
                lhs = r + (root[a] + h) ** 2
                rhs = (root[a + r] + h) ** 2
                ok &= rhs - lhs == 2 * h * (root[a + r] - root[a]) and lhs <= rhs
    # cases with a + r a perfect square: (a, r) = (9/16, 0)... plus a pythagorean triple 9 + 16 = 25
    a, r = F(9), F(16)
    for h in hs:
        ok &= (5 + h) ** 2 - (r + (3 + h) ** 2) == 4 * h
    # the needed direction: the outside form is what the proof gives; printed >= outside, equality iff h = 0 or r = 0
    for bud in ("I", "II"):
        B = BUD[bud]
        eS, ng, bs, tr, sp = parts(B)
        Q = pw(128)
        a_ = epsG(B, Q) - tr
        say(f"    budget {bud:2}: at Q = 2^128 a = 2^{log2(a_):.6f}, r = 2^{log2(tr):.6f}, h = 2^{log2(2 * Q * eS.sqrt()):.6f}; "
            f"a contains Q eps_S' = 2^{log2(Q * eS):.6f} (event (a)) and the Spoof union 2^{log2(sp):.6f}")
        ok &= BBout(B, Q) <= BB(B, Q)
    check("K4 r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2 with difference 2h(sqrt(a + r) - sqrt(a)), exact; the "
          "printed Lemma BB display bounds the outside-charged form", ok)


# ------------------------------------------------------------------------------------------------- K5 salt and TB
def comb(nn, k):
    # log2 of C(nn, k) via the entropy bound (an upper bound): nn H2(k / nn)
    x = DEC(k) / DEC(nn)
    return DEC(nn) * (-(x * log2(x)) - (1 - x) * log2(1 - x))


def k5():
    say("K5  delta_R absorption, and the probability that the population cap TB fires")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        NA = 2 ** e
        NT = 16 * NA
        lhs = F(NA * (NA - 1) * (NA - 2), 6) * (1 + F(1, 2 ** 63)) ** 2 / F(2 ** 256) + F(NT * NT, 2 ** 257)
        rhs = F(NA ** 3, 2 ** 257)
        say(f"    budget {bud:2}: absorption ratio {float(lhs / rhs):.9f}")
        ok &= lhs <= rhs
        # TB fires only if at least 13 N_A candidates are discarded. Under W10-F3 a discard is a repeated salt; given
        # the past, a candidate's salt is uniform (premise R holds) and repeats one of at most C_lab <= N_A earlier
        # accepted salts with probability at most N_A 2^-128 (1 + 2^-63). Union over which 13 N_A of the first
        # 14 N_A candidates are discards: C(14 N_A, 13 N_A) p^(13 N_A).
        p_log = DEC(e) - 128 + log2(1 + pw(-63))
        bound_log = comb(14 * NA, 13 * NA) + 13 * DEC(NA) * p_log
        say(f"    budget {bud:2}: Pr[TB fires and premise R holds] <= 2^({float(bound_log / NA):.3f} N_A) = "
            f"2^{float(bound_log):.4e}")
        ok &= bound_log < -1000
    check("K5 delta_R is absorbed in N_A^3 2^-257 at both budgets; the TB cap fires in E_ideal with probability at "
          "most delta_R + 2^(-1138 N_A), so charging it costs nothing, but the notes do not say so", ok)


# ------------------------------------------------------------------------------------------------- K6 text
def k6():
    say("K6  stale recovery citations")
    here = os.path.dirname(os.path.abspath(__file__))
    main = open(os.path.join(here, "PROOF-E2.md"), encoding="utf-8").read().split("\n")
    hits = []
    for i, line in enumerate(main, 1):
        if ("Theorem RC, revision 6" in line or "Its revision 6\n" in line or "(Theorem RC, revision 6)" in line
                or ("revision 6 after round 11: about 2^-161" in line)
                or ("Its revision 6" in line) or ("an external check of `PROOF-E2-E2E.md` revision 6" in line)):
            hits.append(i)
    say(f"    PROOF-E2.md lines quoting E2E revision 6 as the source of the recovery bound or the item to check: {hits}")
    e2e = open(os.path.join(here, "PROOF-E2-E2E.md"), encoding="utf-8").read()
    tb_wallet = "14 C_lab" in e2e or "per root" in e2e.split("Budget cap TB")[1][:1500]
    say(f"    E2E: TB stated as a wallet rule or with a charged overflow event: {tb_wallet}")
    check("K6 text: the main note still cites E2E revision 6 for the recovery bound in sections 3, 7, 12 and the "
          "open list; TB is an E_ideal-only cap (recorded as findings, not as a failure of this script)",
          bool(hits) and not tb_wallet)


if __name__ == "__main__":
    k1()
    k2()
    k3()
    k4()
    k5()
    k6()
    say(f"\n{sum(PASS)} of {len(PASS)} checks pass")
