"""Checks for the second parts of PROOF-E2.md revision 14, PROOF-E2-QROM.md revision 12 and PROOF-E2-E2E.md
revision 8 (answers to the tenth internal check, PROOF-E2-CHECK10.md).

Run with `python3 -I -B proof_e2_r14b.py` (standard library only); a second run prints the same bytes.

  E1  Which premise fixes body* from the pre-opening transcript. A toy ledger (two heights, at most two candidate
      bodies per header, publication order with ties broken by a fixed rule, validity per prefix, a verdict per
      (candidate, prefix) public before the opening or not), plus a one-height toy with three candidates. One
      transcript-only procedure P: at each height upward, the earliest candidate (in publication order) with a
      public positive verdict on the prefix P has established; a placeholder if there is none or if the prefix holds
      a placeholder. Checks: P returns the true body* on every run where TD holds; on every run where TV and local
      content binding (at most one candidate valid on the true prefix) hold at every height; and on every run where,
      at every height, the TD condition or (TV and local CB) holds. On runs with TV, P is wrong only when local CB
      fails. TD fails on some runs with TV and CB (an earlier invalid candidate whose verdict is pending). TD and AV
      imply TV at every height, so Pr[not TV] <= Pr[not TD] + Pr[not AV].
  E2  Check-10 findings 5 and 6: a repeated seed anywhere in the uncapped run is Rep_K or (TB_fire and not Rep_K),
      so its probability is at most C(K, 2) 2^-256 + eps_TB <= delta_R at K = 14 N_A; and the X1 toy of
      proof_e2_e2e8.py (one root, four labels, four salt values, 1,024 seeds), whose uncapped repeat probability
      exceeds the bounded allowance at a cap of K = 2A = 8, obeys the prefix route at K = 8 and at K = 14 A = 56,
      where the bounded allowance C(56, 2) / 1024 exceeds one.
  E3  Check-10 findings 7 and 8: the minimiser x* of the per-A exponent c(x) of the TB discard bound, c(x*) against
      c(13), and exact per-A exponents (big integers) of the union coefficient for A = 2 to 2048, increasing and
      below c(x*).
  E4  Check-10 finding 9: the per-domain constants c_D of the mass bound; N_A is the largest at both budgets.
  E5  Figures quoted in the final status (RC, BB, composed, Theorem F, budget II at 2^128, the absorption ratio, the
      content-binding crossovers), recomputed at 100 digits with eps_TB <= 2^-1000 added.
  E6  Text: the check-10 answers are in the three notes, and the passages they replace are gone.
"""
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import comb

getcontext().prec = 100
DEC = Decimal
RESULTS = []
HERE = os.path.dirname(os.path.abspath(__file__))


def say(s=""):
    print(s)


def check(label, ok):
    RESULTS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + label)


def pw(e):
    return DEC(2) ** DEC(e)


LN2 = DEC(2).ln()


def log2(x):
    return DEC(x).ln() / LN2


def log2_int(n):
    """log2 of a positive integer or Fraction, at 100 digits."""
    if isinstance(n, F):
        return log2_int(n.numerator) - log2_int(n.denominator)
    sh = max(0, n.bit_length() - 300)
    return log2(DEC(n >> sh)) + sh


# ------------------------------------------------------------------------------------------------ E1
PH = "-"  # placeholder


def first_in(order, pred):
    for x in order:
        if pred(x):
            return x
    return PH


def run_two_height():
    """Two heights. Height 1: candidates A, B on the checkpoint chain '0'. Height 2: candidates C, D, each with a
    validity and a verdict timing on prefix A and on prefix B (no block is valid above a placeholder). A verdict is
    public before the opening ('pre') or not ('post'); a tie in publication is broken by the bodies' byte order."""
    per1 = [None] + [(v, t) for v in (0, 1) for t in ("pre", "post")]
    per2 = [None] + list(itertools.product((0, 1), (0, 1), ("pre", "post"), ("pre", "post")))
    stats = dict(runs=0, td=0, td_ok=0, tvcb=0, tvcb_ok=0, mix=0, mix_ok=0, tvcb_not_td=0, tvcb_not_td_inv=0,
                 tv_wrong=0, tv_wrong_cbfail=0, imp=True, groups={}, tv_groups={}, mix_only=0)
    for ca, cb in itertools.product(per1, per1):
        c1 = {"A": ca, "B": cb}
        pub1 = [x for x in ("A", "B") if c1[x] is not None]
        ords1 = [("A", "B"), ("B", "A"), ("A", "B", "tie")] if len(pub1) == 2 else [tuple(pub1)]
        for cc, cd in itertools.product(per2, per2):
            c2 = {"C": cc, "D": cd}
            pub2 = [x for x in ("C", "D") if c2[x] is not None]
            ords2 = [("C", "D"), ("D", "C"), ("C", "D", "tie")] if len(pub2) == 2 else [tuple(pub2)]
            for o1, o2 in itertools.product(ords1, ords2):
                order1 = tuple(x for x in o1 if x != "tie")
                order2 = tuple(x for x in o2 if x != "tie")
                stats["runs"] += 1
                val1 = lambda x: c1[x][0] == 1
                pre = {}
                for x in pub1:
                    if c1[x][1] == "pre":
                        pre[(x, "0")] = c1[x][0]
                for x in pub2:
                    if c2[x][2] == "pre":
                        pre[(x, "A")] = c2[x][0]
                    if c2[x][3] == "pre":
                        pre[(x, "B")] = c2[x][1]

                def val2(x, p):
                    if p == PH:
                        return False
                    return (c2[x][0] if p == "A" else c2[x][1]) == 1

                # the true body* (first valid published candidate on the true prefix)
                b1 = first_in(order1, val1)
                b2 = first_in(order2, lambda x: val2(x, b1))
                # procedure P (reads the transcript only)
                p1 = first_in(order1, lambda x: pre.get((x, "0")) == 1)
                p2 = PH if p1 == PH else first_in(order2, lambda x: pre.get((x, p1)) == 1)

                # per-height conditions, relative to the true prefix
                def tdh(order, prefix, below_ph):
                    if below_ph:
                        return True
                    for x in order:
                        v = pre.get((x, prefix))
                        if v is None:
                            return False
                        if v == 1:
                            return True
                    return True                                  # all negative, or no candidate

                td1 = tdh(order1, "0", False)
                td2 = tdh(order2, b1, b1 == PH)
                tv1 = any(pre.get((x, "0")) == 1 for x in pub1)
                tv2 = b1 != PH and any(pre.get((x, b1)) == 1 for x in pub2)
                av1 = any(val1(x) for x in pub1)
                av2 = b1 != PH and any(val2(x, b1) for x in pub2)
                cb1 = sum(val1(x) for x in pub1) <= 1
                cb2 = b1 == PH or sum(val2(x, b1) for x in pub2) <= 1
                td = td1 and td2
                tvcb = tv1 and tv2 and cb1 and cb2
                mix = (td1 or (tv1 and cb1)) and (td2 or (tv2 and cb2))
                right = (p1, p2) == (b1, b2)
                transcript = (o1, o2, tuple(sorted(pre.items())))
                stats["imp"] &= (not (td1 and av1) or tv1) and (not (td2 and av2) or tv2)
                if td:
                    stats["td"] += 1
                    stats["td_ok"] += right
                if tvcb:
                    stats["tvcb"] += 1
                    stats["tvcb_ok"] += right
                    if not td:
                        stats["tvcb_not_td"] += 1
                        # an earlier candidate, invalid on the true prefix, with its verdict pending
                        inv = False
                        for order, prefix, valid in ((order1, "0", val1), (order2, b1, lambda x: val2(x, b1))):
                            if prefix == PH:
                                continue
                            for x in order:
                                if pre.get((x, prefix)) == 1:
                                    break
                                if pre.get((x, prefix)) is None and not valid(x):
                                    inv = True
                        stats["tvcb_not_td_inv"] += inv
                if mix:
                    stats["mix"] += 1
                    stats["mix_ok"] += right
                    stats["mix_only"] += (not td) and (not tvcb)
                    stats["groups"].setdefault(transcript, set()).add((b1, b2))
                if tv1 and tv2:
                    stats["tv_groups"].setdefault(transcript, set()).add((b1, b2))
                    if not right:
                        stats["tv_wrong"] += 1
                        stats["tv_wrong_cbfail"] += (not cb1) or (not cb2)
    return stats


def run_three_candidates():
    """One height, three candidates X, Y, Z in every publication order; validity and verdict timing per candidate."""
    per = [None] + [(v, t) for v in (0, 1) for t in ("pre", "post")]
    n = td_n = td_ok = tvcb_n = tvcb_ok = tvcb_not_td = tv_wrong = tv_wrong_cb = 0
    for cfg in itertools.product(per, repeat=3):
        c = dict(zip("XYZ", cfg))
        pub = [x for x in "XYZ" if c[x] is not None]
        for order in itertools.permutations(pub):
            n += 1
            pre = {x: c[x][0] for x in pub if c[x][1] == "pre"}
            b = first_in(order, lambda x: c[x][0] == 1)
            p = first_in(order, lambda x: pre.get(x) == 1)
            td = True
            for x in order:
                if x not in pre:
                    td = False
                    break
                if pre[x] == 1:
                    break
            tv = any(pre.get(x) == 1 for x in pub)
            cb = sum(c[x][0] == 1 for x in pub) <= 1
            if td:
                td_n += 1
                td_ok += p == b
            if tv and cb:
                tvcb_n += 1
                tvcb_ok += p == b
                tvcb_not_td += not td
            if tv and p != b:
                tv_wrong += 1
                tv_wrong_cb += not cb
    return n, td_n, td_ok, tvcb_n, tvcb_ok, tvcb_not_td, tv_wrong, tv_wrong_cb


def e1():
    say("E1  premises that fix body* from the pre-opening transcript (procedure P: earliest positive verdict on the "
        "established prefix)")
    s = run_two_height()
    det = all(len(v) == 1 for v in s["groups"].values())
    amb = sum(1 for v in s["tv_groups"].values() if len(v) > 1)
    say(f"    two heights: {s['runs']} runs; TD on {s['td']}, P right on {s['td_ok']}; TV and local CB at both "
        f"heights on {s['tvcb']}, P right on {s['tvcb_ok']}")
    say(f"    per height TD or (TV and local CB): {s['mix']} runs, P right on {s['mix_ok']} ({s['mix_only']} of them "
        f"satisfy neither TD at both heights nor TV and CB at both); one body* per transcript among them: {det}")
    say(f"    TV and CB hold, TD fails: {s['tvcb_not_td']} runs, each with an earlier invalid candidate whose verdict "
        f"is pending: {s['tvcb_not_td_inv'] == s['tvcb_not_td']}")
    say(f"    TV at both heights: P wrong on {s['tv_wrong']} runs, local CB fails on {s['tv_wrong_cbfail']} of them; "
        f"transcripts with TV at both heights and two values of body*: {amb}")
    say(f"    TD and AV imply TV at each height: {s['imp']}")
    n, tdn, tdok, tvn, tvok, tvnt, tvw, tvwcb = run_three_candidates()
    say(f"    one height, three candidates: {n} runs; TD on {tdn}, P right on {tdok}; TV and CB on {tvn}, P right on "
        f"{tvok} (TD fails on {tvnt} of them); TV runs with P wrong: {tvw}, CB fails on {tvwcb}")
    check("E1 P is a transcript function equal to body* under TD, under TV with local CB, and under the per-height "
          "mixture; with TV, P errs only on CB failures; TD fails on some TV-and-CB runs; TD and AV imply TV",
          s["td_ok"] == s["td"] > 0 and s["tvcb_ok"] == s["tvcb"] > 0 and s["mix_ok"] == s["mix"] and det
          and s["mix_only"] > 0 and s["tvcb_not_td"] > 0 and s["tvcb_not_td_inv"] == s["tvcb_not_td"]
          and s["tv_wrong"] == s["tv_wrong_cbfail"] > 0 and amb > 0 and s["imp"]
          and tdok == tdn and tvok == tvn > 0 and tvnt > 0 and tvw == tvwcb > 0)


# ------------------------------------------------------------------------------------------------ E2
def fresh_T_dist(labels, S, tmax):
    """One root, `labels` labels in fixed order, S salt values; an evaluation is accepted unless its salt repeats an
    accepted salt of the root. Returns P[T > t] for t = 0..tmax in the fresh-salt run (T = evaluations to finish)."""
    dist = {0: F(1)}                         # accepted count -> probability, among unfinished runs
    tail = [F(1)]
    for _ in range(tmax):
        nd = {}
        for a, pr in dist.items():
            acc = F(S - a, S)
            if a + 1 < labels:
                nd[a + 1] = nd.get(a + 1, F(0)) + pr * acc
            nd[a] = nd.get(a, F(0)) + pr * (1 - acc)
        dist = nd
        tail.append(sum(dist.values(), F(0)))
    return tail


def e2():
    say("E2  check-10 findings 5 and 6: a repeated seed in the uncapped run, through the prefix route")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        A = 2 ** e
        K = 14 * A
        rep = log2_int(comb(K, 2)) - 256
        dR = 2 * (e + 4) - 257
        say(f"    budget {bud:2}: C(K, 2) 2^-256 = 2^{rep:.4f} at K = 14 N_A; with eps_TB <= 2^-1000 the sum is below "
            f"delta_R = N_T'^2 2^-257 = 2^{dR}: {rep < dR}")
        ok &= rep < dR
    labels, S, SP = 4, 4, 1024
    tmax = 400
    tail = fresh_T_dist(labels, S, tmax)
    # seeds are independent of salts in the fresh run; until the first repeated seed the real run is the fresh one
    surv = [F(1)]                            # surv[t] = P[no repeat among the first t seeds]
    for t in range(1, tmax + 1):
        surv.append(surv[-1] * (1 - F(t - 1, SP)))
    rep_ever_lo = sum((tail[t - 1] * surv[t - 1] * F(t - 1, SP) for t in range(2, tmax + 1)), F(0))
    rep_ever_hi = rep_ever_lo + tail[tmax]
    for K in (8, 56):
        rep_k = sum((tail[t - 1] * surv[t - 1] * F(t - 1, SP) for t in range(2, K + 1)), F(0))
        tb_not = surv[K] * tail[K]
        allow = F(comb(K, 2), SP)
        route = rep_k + tb_not
        good = rep_ever_hi <= route and rep_k <= allow
        ok &= good
        say(f"    toy (one root, {labels} labels, {S} salts, {SP} seeds), K = {K}: P[repeat in the uncapped run] in "
            f"[{float(rep_ever_lo):.6f}, {float(rep_ever_hi):.6f}]; P[Rep_K] = {float(rep_k):.6f} <= C(K,2)/SP = "
            f"{float(allow):.6f}; P[Rep_K] + P[TB_fire and not Rep_K] = {float(route):.6f}: bound holds {good}")
    ok &= rep_ever_lo > F(comb(8, 2), SP) and F(comb(56, 2), SP) > 1
    say(f"    at K = 2A = 8 the uncapped repeat probability exceeds the bounded allowance "
        f"{float(F(comb(8, 2), SP)):.6f}: {rep_ever_lo > F(comb(8, 2), SP)}; at K = 14 A = 56 the allowance is "
        f"{float(F(comb(56, 2), SP)):.6f} > 1")
    check("E2 the uncapped repeat event is bounded by C(K,2) 2^-256 + eps_TB <= delta_R; the toy obeys the prefix "
          "route at K = 2A and K = 14A, and refutes the bounded allowance only at K = 2A", ok)


# ------------------------------------------------------------------------------------------------ E3
def cx(x, lp):
    x = DEC(x)
    return 13 * lp + log2(1 + x / 2) / 2 + DEC(27) / 2 * log2(1 + x) - 13 * log2(x)


def e3():
    say("E3  check-10 findings 7 and 8: the x = 13 evaluation point of the TB discard bound")
    ok = True
    # derivative of (1/2) ln(1 + x/2) + (27/2) ln(1 + x) - 13 ln x, a decreasing-then-increasing function
    g = lambda x: DEC(1) / (4 * (1 + x / 2)) + DEC(27) / (2 * (1 + x)) - DEC(13) / x
    lo, hi = DEC(1), DEC(100)
    for _ in range(400):
        mid = (lo + hi) / 2
        if g(mid) < 0:
            lo = mid
        else:
            hi = mid
    xs = (lo + hi) / 2
    for bud, e in (("I", 32), ("II", 40)):
        p_l2 = log2(pw(e - 128) * (1 + pw(-63)))
        c13, cs = cx(13, p_l2), cx(xs, p_l2)
        say(f"    budget {bud:2}: c(13) = {c13:.9f}, x* = {xs:.9f}, c(x*) = {cs:.9f}, gain {c13 - cs:.6f} bit per A")
        ok &= cs < c13 and c13 - cs < DEC("0.001")
    # exact union coefficient [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2), per-A exponent with p at budget I
    p_l2 = log2(pw(-96) * (1 + pw(-63)))
    cs = cx(xs, p_l2)
    prev = None
    mono = True
    below = True
    shown = []
    for A in (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048):
        h = A // 2
        num = sum(comb(h, i) * 2 ** (h - i) * comb(27 * A // 2, 13 * A - i) for i in range(0, h + 1))
        coef = F(num, 2 ** h)
        ex = 13 * p_l2 + log2_int(coef) / A
        mono &= prev is None or ex > prev
        below &= ex < cs
        prev = ex
        if A in (2, 128, 2048):
            shown.append(f"A = {A}: {ex:.9f}")
    say(f"    budget I exact per-A exponent of the union: {'; '.join(shown)}; increasing: {mono}; below c(x*): {below}")
    ok &= mono and below
    check("E3 x = 13 is a valid, near-optimal evaluation point (x* gains under 0.001 bit per A); the exact per-A "
          "exponents increase toward c(x*), not toward c(13)", ok)


# ------------------------------------------------------------------------------------------------ E4/E5 constants
L = 1023
KK = 3072
NE = 943632
M = 2
NPV = 44
NBETA = DEC(2) ** 20 * NPV
NX = pw(40)
VF = 1237
OWN = 4987
n_ = 320
b_ = 320
BUD = {"I": dict(NA=pw(32), NT=pw(36), NI=pw(40), NW=pw(32)),
       "II": dict(NA=pw(40), NT=pw(44), NI=pw(44), NW=pw(40))}
TBC = pw(-1000)


def e4():
    say("E4  check-10 finding 9: per-domain constants c_D of the mass bound mu_k^Gamma <= max_D c_D 2^-n")
    ok = True
    for bud in ("I", "II"):
        NA = BUD[bud]["NA"]
        cs = {"record (64 m L N_PV)": 64 * M * L * NPV, "chain-top (m N_beta)": M * NBETA,
              "branch (2 m N_beta)": 2 * M * NBETA, "leaf (N_A)": NA}
        mx = max(cs, key=lambda k: cs[k])
        say(f"    budget {bud:2}: " + ", ".join(f"{k} 2^{log2(v):.2f}" for k, v in cs.items()) + f"; largest: {mx}")
        ok &= mx == "leaf (N_A)"
    check("E4 N_A is the largest domain constant at both budgets", ok)


def parts(B):
    NA, NT = B["NA"], B["NT"]
    eS = max(64 * M * L * NPV, NA, M * NBETA, 2 * M * NBETA) * pw(-n_)
    ng = (NA * NBETA * (L + KK)) ** 2 * pw(-(n_ + 1))
    bs = NA ** 3 * pw(-257)
    tr = (NT + 2 * NA * NBETA) ** 2 * pw(-(b_ + 1))
    sp = NX * NA * NBETA * pw(-n_)
    return eS, ng, bs, tr, sp


def RC(B, Q, tb):
    eS, ng, bs, tr, sp = parts(B)
    return ng + bs + tr + (sp.sqrt() + 2 * Q * eS.sqrt()) ** 2 + tb


def epsG(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return (Q * eS + 8 * (Q + 1) ** 2 * (M * NBETA * pw(-n_) + 64 * NE * pw(-320) + B["NT"] * pw(-b_))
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
    return ((BB(B, Q, 0) + tb + dR + BF(B, Q + VF)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def scan(fun, B, tb):
    N = 512
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = [log2(fun(B, pw(t), tb)) - t for t in ts]
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i]


def e5():
    say("E5  figures of the final status, 100 digits, eps_TB <= 2^-1000 added")
    want = {("RC", "I"): ("-160.999999350", "-30.000000000"), ("RC", "II"): ("-136.999999997", "-22.000000000"),
            ("BB", "I"): ("-160.999999350", "-24.527598014"), ("BB", "II"): ("-136.999999997", "-16.530308199"),
            ("composed", "I"): ("-160.999999178", "-23.972236621"),
            ("composed", "II"): ("-136.999999997", "-15.974472112")}
    funs = {"RC": RC, "BB": BB, "composed": COMP}
    ok = True
    for bud in ("I", "II"):
        B = BUD[bud]
        for name in ("RC", "BB", "composed"):
            v1 = log2(funs[name](B, DEC(1), TBC))
            v128 = log2(funs[name](B, pw(128), TBC))
            mx, at = scan(funs[name], B, TBC)
            same = (f"{v1:.9f}", f"{v128:.9f}") == want[(name, bud)]
            ok &= same and mx <= -128
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at Q = "
                f"2^{float(at):g}  as printed: {same}")
    c2 = log2(COMP(BUD["II"], pw(128), TBC)) - 128
    say(f"    budget II composed at Q = 2^128: log2(B/Q) = {c2:.9f}")
    ok &= f"{c2:.9f}" == "-143.974472112"
    for bud in ("I", "II"):
        f128 = log2(BF(BUD[bud], pw(128) + VF))
        f1 = log2(BF(BUD[bud], DEC(1) + VF))
        say(f"    Theorem F, budget {bud}: B_F(Q + 1,237) = 2^{f1:.6f} at Q = 1, 2^{f128:.9f} at Q = 2^128")
        ok &= f"{f128:.9f}" == "-59.456893394"
    A = 2 ** 32
    r = F(2 * comb(A, 3), A ** 3) * F(2 ** 63 + 1, 2 ** 63) ** 2 + F(256 * A * A, A ** 3)
    say(f"    absorption ratio at budget I: {DEC(r.numerator) / DEC(r.denominator):.15f} < 0.33333340: "
        f"{r < F(33333340, 10 ** 8)}")
    ok &= r < F(33333340, 10 ** 8)
    for le in (16, 24):
        N = pw(le)
        Mx = pw(128) / (8 * N)
        qstar = ((Mx - 2) + ((Mx - 2) ** 2 - 4).sqrt()) / 2
        q_one = (pw(256) / (8 * N)).sqrt() - 1
        say(f"    content binding, N = 2^{le}: criterion certified up to Q = 2^{log2(qstar):.9f}; bound reaches 1 at "
            f"Q = 2^{log2(q_one):.3f}")
        ok &= abs(log2(qstar) - (109 if le == 16 else 101)) < DEC("1e-9")
    check("E5 every figure of the final status is recomputed as printed; the criterion is met at both budgets", ok)


# ------------------------------------------------------------------------------------------------ E6
def e6():
    say("E6  text")
    rd = lambda f: " ".join(open(os.path.join(HERE, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md")
    qrom = rd("PROOF-E2-QROM.md")
    e2e = rd("PROOF-E2-E2E.md")
    need = [
        (main, "### 14.15 Revision 14, second part"), (main, "PROOF-E2-CHECK10.md"), (main, "proof_e2_r14b.py"),
        (main, "**Premise TV with CB (revision 14, second part"), (main, "Pr[not TV] <= Pr[not TD] + Pr[not AV]"),
        (main, "Theorem 1 still holds (under premise TD, or TV with CB; 2.2)"),
        (main, "(Theorem 1, under premise TD or TV with CB, has no such condition)"),
        (main, "Theorem 1 applies under premise TD or TV with CB (no theft)"),
        (main, "and a premise that fixes body* from the pre-opening transcript (TD, or TV with CB; 2.2, revision 14)"),
        (main, "revision 14 adds this to the definition"),
        (qrom, "conditional on premise TD (or on TV with CB) of `PROOF-E2.md` 2.2"),
        (qrom, "## 27. Revision 12, second part"), (qrom, "5.2 (c) (one sentence pointing to premise TD"),
        (e2e, "conditional on premise TD of `PROOF-E2.md` 2.2 (or on TV with CB), as Theorem 1-Q' is"),
        (e2e, "## 21. Revision 8, second part"), (e2e, "a repeat after the cap would need evaluation K + 1"),
        (e2e, "at a cap of 2A"), (e2e, "x* = 13.435213"),
    ]
    gone = [
        (qrom, "Revision 12 changes section 9.7 only (and this file's header and section 11);"),
        (main, "verdict TV, or one combined availability-and-timeliness term (2.2, revision 13); none is bounded."),
        (main, "Theorem 1 still holds with no condition on censorship"),
        (main, "a freeze, not a theft (Theorem 1 has no such condition)."),
        (main, "Theorem 1 applies (no theft), Theorem 2"),
        (main, "revision 14 makes this consequence of the definition explicit"),
        (e2e, "(For revision 4's design in the first display, delta_R likewise bounds the repeated-seed event of the at "
              "most N_T' candidates that the budget allows.)"),
        (e2e, "shows a toy where the uncapped run repeats a seed with probability 0.0355 while C(K, 2) / SP = 0.0273)"),
    ]
    miss = [s for t, s in need if s not in t]
    stale = [s for t, s in gone if s in t]
    say(f"    missing: {miss or 'none'}")
    say(f"    stale: {stale or 'none'}")
    for name, t in (("PROOF-E2.md", main), ("PROOF-E2-QROM.md", qrom), ("PROOF-E2-E2E.md", e2e)):
        bad = [p for p in ("has been reviewed by a human", "reviewed by a human cryptographer and",
                           "human review is complete") if p in t]
        say(f"    {name}: claims of human review: {bad or 'none'}")
        stale += bad
    check("E6 the check-10 answers are in the notes, the replaced passages are gone, and no note claims human review",
          not miss and not stale)


if __name__ == "__main__":
    e1()
    e2()
    e3()
    e4()
    e5()
    e6()
    say(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
