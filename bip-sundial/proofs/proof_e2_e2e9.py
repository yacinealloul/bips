"""Checks for PROOF-E2-E2E.md revision 9 and the 9.7 passage of PROOF-E2-QROM.md (external review round 14).

Run with `python3 -I -B proof_e2_e2e9.py` (standard library only); a second run prints the same bytes.

  Y1  Common weights (E2E 5.5 step 2, QROM 9.7). An exact classical toy of one call: a table V = (x1, x2, x3) of
      i.i.d. uniform values in N, Good' = all distinct, x1 and x2 exposed, x3 hidden (a non-branch domain whose point
      is hidden iff it equals x3, c = 1), and an independent uniform slot s (a branch domain, c = 1). The query is a
      distribution over (domain, value) chosen from (x1, x2) by several adaptive policies (a measured superposition
      has such a law). Checks: per measured point, Pr[w in S | w, state, Good'] <= c / (N - J + 1) in the non-branch
      domain and <= c / N in the branch domain; Pr[Good'] <= (N - J + 1) / N; the projected mass
      E[1_Good' Pr[w in S]] equals Pr[Good'] sum_D omega_D Pr[w in S | w in D, Good'] with omega_D = Pr[w in D | Good']
      (weights summing to one) and is at most sum_D omega_D c_D / N <= max_D c_D / N. The toy also prints the
      unconditioned weights Pr[w in D], which differ from omega_D under an adaptive policy: the two weightings are
      different objects. The toy does not show that the mixed form is false; it shows the common form holds.
  Y2  The salt coupling used directly (E2E 5.5, premises of (ii)). Exact toys of the capped setup (seeds uniform in SP
      values, salts from a lazily sampled random function of the seed, discards on a repeated salt of the root, a cap
      of K evaluations): Pr[B_salt and not Rep_K] is the same in the real run and in the fresh-salt run, hence at most
      Pr_fresh[B_salt], and Pr[B_salt or Rep_K] <= Pr_fresh[B_salt] + Pr[Rep_K]. It also prints Pr[B_salt | not Rep_K],
      which on a toy where the cap can fire exceeds Pr_fresh[B_salt]: conditioning on no repeat through a
      salt-dependent stopping length does not give the fresh law.
  Y3  Rounding of the Rep_K and per-root liveness figures (E2E 3.3, 3.4, 5.6): log2 C(14 N_A, 2) 2^-256 to 12 digits;
      2^-185.39 / 2^-169.39 are nearest roundings below the value (approximate), 2^-185.38 / 2^-169.38 and the
      four-digit 2^-185.3852 / 2^-169.3852 are outward; the fresh-salt per-root figure 2^-1210.8 / 2^-1098.8 is outward.
  Y4  Content binding (E2E 6.4): the last integer Q with 8 (Q + 1)^2 N 2^-256 <= Q 2^-128 is 2^109 - 3 for N = 2^16
      and 2^101 - 3 for N = 2^24, in exact integer arithmetic, and the certified set is the interval [1, Q_max].
  Y5  Room in the budget (E2E 6.4): the largest ratio B_comb(Q) / (Q 2^-128) of the composed hash bound over
      1 <= Q <= 2^128 at both budgets, so the room left for a binding allowance (and every other end-to-end term) is
      Q 2^-128 times one minus that ratio; an allowance of Q 2^-129 fits at both budgets; with the generic binding bound
      added to B_comb the criterion holds only below a Q a little under 2^109 - 3 (computed).
  Y6  Figures of the round-14 verdict table, recomputed (RC, Lemma BB, composed, both budgets; Theorem F at 2^128;
      eps_TB per N_A). The Fork_P restatement changes no count, so every printed digit stays.
  Y7  Text: revision 9 of the E2E note, the deleted and replaced passages, Fork_P in 3.3, Lemma BB, 5.7, 6.1 and
      section 7, the QROM 9.7 passage, and no claim of human review.
"""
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


def fdec(fr):
    return DEC(fr.numerator) / DEC(fr.denominator)


# ------------------------------------------------------------------------------------------------ Y1 common weights
def policies(N):
    """Adaptive query laws: (x1, x2) -> {(domain, value): weight}. 'c' = non-branch (hidden x3), 'b' = branch (slot)."""
    def a(x1, x2):   # domain chosen by an event correlated with Good'
        return {("b", 0): F(1)} if x1 == x2 else {("c", (x1 + x2) % N): F(1)}

    def b_(x1, x2):  # a fixed non-branch point, sometimes an exposed value
        return {("c", 1): F(1)}

    def c_(x1, x2):  # a superposition over both domains, amplitudes chosen from the exposed values
        w = F(1, 3) if x1 < x2 else F(2, 3)
        return {("c", (x1 + 1) % N): w, ("b", x2): 1 - w}

    def d_(x1, x2):  # spread over every non-branch value outside the exposed ones when they differ
        if x1 == x2:
            return {("c", x1): F(1, 2), ("b", 1): F(1, 2)}
        vals = [v for v in range(N) if v not in (x1, x2)]
        return {("c", v): F(1, len(vals)) for v in vals}

    def e_(x1, x2):  # the branch domain only off Good'-compatible states, an exposed value otherwise
        return {("b", x1): F(1)} if x1 == x2 else {("c", x2): F(1, 2), ("b", (x1 * x2) % N): F(1, 2)}
    return {"a": a, "b": b_, "c": c_, "d": d_, "e": e_}


def y1():
    say("Y1  common weights: E[1_Good' ||Pi phi||^2] <= sum_D omega_D c_D / N with omega_D = Pr[w in D | Good']")
    ok = True
    for N in (5, 7):
        J = 3
        for name, pol in policies(N).items():
            pG = F(0)
            mu = F(0)
            wD = {"c": F(0), "b": F(0)}        # Pr[w in D, Good']
            wU = {"c": F(0), "b": F(0)}        # Pr[w in D]
            hitD = {"c": F(0), "b": F(0)}      # Pr[w in S, w in D, Good']
            worst = {"c": F(0), "b": F(0)}     # max over states in Good' and points of Pr[w in S | w, state, Good']
            for x1 in range(N):
                for x2 in range(N):
                    q = pol(x1, x2)
                    for (dom, v), wt in q.items():
                        wU[dom] += F(1, N * N) * wt
                    if x1 == x2:
                        continue
                    # given the state (x1, x2) in Good': x3 uniform on the N - 2 other values, s uniform on N
                    pstate = F(1, N * N) * F(N - 2, N)   # Pr[x1, x2, Good']
                    pG += pstate
                    for (dom, v), wt in q.items():
                        if dom == "c":
                            ph = F(0) if v in (x1, x2) else F(1, N - 2)
                        else:
                            ph = F(1, N)
                        worst[dom] = max(worst[dom], ph)
                        wD[dom] += pstate * wt
                        hitD[dom] += pstate * wt * ph
                        mu += pstate * wt * ph
            omega = {d: wD[d] / pG for d in wD}
            cond = {d: (hitD[d] / wD[d] if wD[d] else F(0)) for d in wD}
            ident = mu == pG * sum(omega[d] * cond[d] for d in omega)
            per_point = worst["c"] <= F(1, N - J + 1) and worst["b"] <= F(1, N)
            normal = pG <= F(N - J + 1, N)
            bound = sum(omega[d] for d in omega) * F(1, N)       # c_D = 1 in both domains
            good = ident and per_point and normal and sum(omega.values()) == 1 and mu <= bound <= F(1, N)
            # the per-domain product step: Pr[Good'] * cond_D <= c_D / N for each domain with positive weight
            prod = all(pG * cond[d] <= F(1, N) for d in omega if wD[d])
            good &= prod
            ok &= good
            differ = omega["b"] != wU["b"]
            say(f"    N = {N}, policy {name}: mu = {float(mu):.6f} <= sum omega_D c_D / N = {float(bound):.6f}: {mu <= bound};"
                f" Pr[Good'] = {float(pG):.6f} <= (N-J+1)/N = {float(F(N - J + 1, N)):.6f}; omega (non-branch, branch) ="
                f" ({float(omega['c']):.6f}, {float(omega['b']):.6f}), unconditioned ({float(wU['c']):.6f},"
                f" {float(wU['b']):.6f}), differ {differ}; per point <= c/(N-J+1), c/N: {per_point}; product step {prod}")
    check("Y1 the common-weight argument holds exactly on every toy policy (per-point conditional bounds, "
          "Pr[Good'] <= (N - J + 1)/N, weights summing to one, mu <= sum_D omega_D c_D / N <= max_D c_D / N)", ok)


# ------------------------------------------------------------------------------------------------ Y2 salt coupling
def salt_toy(caps, S, SP, K):
    """Exact law of (B_salt, Rep_K, TB_fire) in the real run and in the fresh-salt run of the capped setup.

    Labels in a fixed order (roots in order, labels in order). A candidate draws a seed uniform in SP values; real
    salt h(seed) for a lazily sampled random function h into S values; fresh salt uniform in S. Discard when the salt
    is among the root's accepted salts. Stop at completion or after K evaluations. B_salt: some salt value accepted by
    at least three labels (over all roots)."""
    order = [(r, i) for r, c in enumerate(caps) for i in range(c)]
    memo = {}

    def go(pos, acc, ev, seeds, hmap, rep, fresh, alls):
        key = (pos, acc, ev, seeds, hmap, rep, fresh, alls)
        if key in memo:
            return memo[key]
        if pos == len(order) or ev == K:
            fire = pos < len(order)
            cnt = {}
            for v in alls:
                cnt[v] = cnt.get(v, 0) + 1
            bs = any(c >= 3 for c in cnt.values())
            res = {(bs, rep, fire): F(1)}
            memo[key] = res
            return res
        r = order[pos][0]
        out = {}
        for P in range(SP):
            nrep = rep or (P in seeds)
            nseeds = tuple(sorted(set(seeds) | {P}))
            hm = dict(hmap)
            if fresh or P not in hm:
                choices = [(sv, F(1, S)) for sv in range(S)]
            else:
                choices = [(hm[P], F(1))]
            for sv, pr in choices:
                hm2 = dict(hm)
                if not fresh:
                    hm2[P] = sv
                nh = tuple(sorted(hm2.items()))
                if sv in acc[r]:
                    sub = go(pos, acc, ev + 1, nseeds, nh, nrep, fresh, alls)
                else:
                    nacc = tuple((a | frozenset([sv])) if j == r else a for j, a in enumerate(acc))
                    sub = go(pos + 1, nacc, ev + 1, nseeds, nh, nrep, fresh, tuple(sorted(alls + (sv,))))
                for k2, v2 in sub.items():
                    out[k2] = out.get(k2, F(0)) + F(1, SP) * pr * v2
        memo[key] = out
        return out

    acc0 = tuple(frozenset() for _ in caps)
    real = go(0, acc0, 0, (), (), False, False, ())
    memo.clear()
    fresh = go(0, acc0, 0, (), (), False, True, ())
    return real, fresh


def pr(law, f):
    return sum((v for k, v in law.items() if f(*k)), F(0))


def y2():
    say("Y2  the salt coupling used directly: Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt], no conditioning on not Rep_K")
    ok = True
    exceeds_seen = False
    for caps, S, SP, K in (([1, 1, 1], 2, 4, 3), ([2, 1, 1], 2, 5, 5), ([2, 1, 1], 3, 6, 5), ([2, 1, 1], 3, 5, 6),
                           ([1, 1, 1, 1], 2, 6, 4)):
        real, fresh = salt_toy(caps, S, SP, K)
        b_nr_real = pr(real, lambda b, r, f: b and not r)
        b_nr_fresh = pr(fresh, lambda b, r, f: b and not r)
        b_fresh = pr(fresh, lambda b, r, f: b)
        rep = pr(real, lambda b, r, f: r)
        b_or_r = pr(real, lambda b, r, f: b or r)
        cond = b_nr_real / (1 - rep)
        good = b_nr_real == b_nr_fresh and b_nr_real <= b_fresh and b_or_r <= b_fresh + rep
        ok &= good
        ex = cond > b_fresh
        exceeds_seen |= ex
        say(f"    caps {caps}, S = {S}, SP = {SP}, K = {K}: Pr[B_salt and not Rep_K] real = fresh = {b_nr_real}: "
            f"{b_nr_real == b_nr_fresh}; <= Pr_fresh[B_salt] = {float(b_fresh):.6f}: {b_nr_real <= b_fresh}; "
            f"Pr[B_salt or Rep_K] = {float(b_or_r):.6f} <= {float(b_fresh + rep):.6f}: {b_or_r <= b_fresh + rep}; "
            f"Pr[B_salt | not Rep_K] = {float(cond):.6f} (above Pr_fresh[B_salt]: {ex})")
    say(f"    a toy where conditioning on not Rep_K raises the B_salt probability above the fresh one: {exceeds_seen}")
    check("Y2 on every toy the coupling gives Pr[B_salt and not Rep_K] = Pr_fresh[B_salt and not Rep_K] <= "
          "Pr_fresh[B_salt] and Pr[B_salt or Rep_K] <= Pr_fresh[B_salt] + Pr[Rep_K]; on a toy where the cap can fire "
          "the conditional probability given not Rep_K exceeds the fresh one", ok and exceeds_seen)


# ------------------------------------------------------------------------------------------------ Y3 rounding
def y3():
    say("Y3  rounding of the Rep_K and per-root liveness figures")
    ok = True
    for bud, e, near, outw, four in (("I", 32, "-185.39", "-185.38", "-185.3852"),
                                     ("II", 40, "-169.39", "-169.38", "-169.3852")):
        A = 2 ** e
        rep = log2(DEC(comb(14 * A, 2))) - 256
        logp = DEC(e) - 128 + log2(1 + pw(-63))
        g = 14 * log2(DEC(14)) - 13 * log2(DEC(13)) + 13 * logp
        fresh = g + DEC(e)
        tot = log2(pw(fresh) + pw(rep))
        fresh_printed = DEC(f"{float(fresh):.1f}")
        c1 = DEC(near) < rep          # nearest rounding lies below the value: 2^near is not an upper bound
        c2 = DEC(outw) >= tot and DEC(four) >= tot and DEC(four) < DEC(outw)
        c3 = fresh_printed >= fresh   # 2^-1210.8 is an upper bound on the fresh-salt figure
        good = c1 and c2 and c3 and tot - rep < DEC("1e-50")
        ok &= good
        say(f"    budget {bud:2}: log2 C(14 N_A, 2) 2^-256 = {rep:.12f}; with the fresh-salt term {tot:.12f}; "
            f"2^{near} lies below it: {c1}; 2^{outw} and 2^{four} are upper bounds: {c2}; fresh-salt per-root "
            f"exponent {fresh:.6f}, printed {fresh_printed} (an upper bound: {c3})")
    check("Y3 2^-185.39 / 2^-169.39 are nearest roundings below the value (to be read 'approximately'); 2^-185.38 / "
          "2^-169.38 and 2^-185.3852 / 2^-169.3852 are outward; 2^-1210.8 / 2^-1098.8 are outward", ok)


# ------------------------------------------------------------------------------------------------ Y4 content binding
def certified(Q, N):
    """8 (Q + 1)^2 N 2^-256 <= Q 2^-128, in integers"""
    return 8 * (Q + 1) ** 2 * N <= Q * 2 ** 128


def y4():
    say("Y4  content binding: the last integer Q certified by the generic bound 8 (Q + 1)^2 N 2^-256 <= Q 2^-128")
    ok = True
    for le, top in ((16, 109), (24, 101)):
        N = 2 ** le
        # f(Q) = 8 N (Q + 1)^2 - Q 2^128 is convex, so the certified Q form an interval; find its right end exactly
        lo, hi = 1, 2 ** 128
        assert certified(lo, N) and not certified(hi, N)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if certified(mid, N):
                lo = mid
            else:
                hi = mid
        qmax = lo
        good = qmax == 2 ** top - 3 and certified(1, N) and not certified(2 ** top - 2, N)
        ok &= good
        say(f"    N = 2^{le}: last certified integer Q = 2^{top} - {2 ** top - qmax} (exact): {qmax == 2 ** top - 3}; "
            f"Q = 1 certified: {certified(1, N)}; Q = 2^{top} - 2 not certified: {not certified(2 ** top - 2, N)}")
    check("Y4 the last certified integer Q is 2^109 - 3 for 2^16 targets and 2^101 - 3 for 2^24; the certified set "
          "is the interval [1, Q_max]", ok)


# ------------------------------------------------------------------------------------------------ Y5, Y6 figures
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
TBC = pw(-1000)  # an upper bound on eps_TB at either budget (proof_e2_e2e8.out X2)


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
    return ((BB(B, Q, 0) + tb + dR + BF(B, Q + VF)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def scan(fun, B, tb, extra=None):
    N = 2048
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = []
    for t in ts:
        Q = pw(t)
        v = fun(B, Q, tb) + (extra(Q) if extra else 0)
        ys.append(log2(v) - t)
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= DEC("-1e-30") for i in range(1, N))
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i], convex


def y5():
    say("Y5  room in the per-query budget for a binding allowance")
    ok = True
    for bud in ("I", "II"):
        B = BUD[bud]
        mx, at, cv = scan(COMP, B, TBC)                       # max log2(B_comb / Q)
        ratio = mx + 128                                      # log2 of B_comb / (Q 2^-128) at its maximum
        room = 1 - pw(ratio)
        fits = scan(COMP, B, TBC, extra=lambda Q: Q * pw(-129))[0] < -128
        ok &= cv and fits and ratio < -8
        say(f"    budget {bud:2}: max B_comb(Q) / (Q 2^-128) = 2^{ratio:.9f} (at Q = 2^{float(at):g}); room for every "
            f"other term: Q 2^-128 (1 - 2^{ratio:.6f}), at least {float(room):.9f} Q 2^-128; an allowance Q 2^-129 fits:"
            f" {fits}")
        # B_comb plus the generic binding bound at N = 2^16: last Q (real) where the sum stays within Q 2^-128
        lo, hi = DEC(100), DEC(110)
        for _ in range(200):
            mid = (lo + hi) / 2
            Q = pw(mid)
            if COMP(B, Q, TBC) + 8 * (Q + 1) ** 2 * pw(16) * pw(-256) <= Q * pw(-128):
                lo = mid
            else:
                hi = mid
        gap = log2(pw(109) - 3) - lo
        ok &= lo < log2(pw(109) - 3)
        say(f"    budget {bud:2}: with the generic binding bound (2^16 targets) added, the sum meets Q 2^-128 only up "
            f"to Q = 2^{lo:.12f}, {gap:.3e} bit below 2^109 - 3")
    check("Y5 the composed hash bound leaves room Q 2^-128 (1 - 2^-23.97) (I) and Q 2^-128 (1 - 2^-9.00) (II); an "
          "allowance of Q 2^-129 fits at both budgets; B_comb plus the generic binding bound stops a little below "
          "2^109 - 3", ok)


def y6():
    say("Y6  figures (100 digits, eps_TB <= 2^-1000 added): every printed digit of round 14's table")
    printed = {("RC", "I"): ("-160.999999350", "-30.000000000"), ("RC", "II"): ("-136.999999997", "-22.000000000"),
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
            same = f"{v1:.9f}" == p1 and f"{v128:.9f}" == p128
            ok &= same and cv and mx <= -128
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at "
                f"2^{float(at):g}  convex {cv}  printed digits kept {same}")
    c2 = log2(COMP(BUD["II"], pw(128), TBC)) - 128
    ok &= f"{c2:.9f}" == "-143.974472112"
    bf = log2(BF(BUD["II"], pw(128) + VF))
    ok &= f"{bf:.9f}" == "-59.456893394"
    say(f"    budget II composed at 2^128: log2(B/Q) = {c2:.9f}; Theorem F B_F(2^128 + V_F) = 2^{bf:.9f}")
    for bud, e in (("I", 32), ("II", 40)):
        logp = DEC(e) - 128 + log2(1 + pw(-63))
        c = 13 * logp + log2(DEC(15) / 2) / 2 + DEC(27) / 2 * log2(DEC(14)) - 13 * log2(DEC(13))
        say(f"    budget {bud:2}: eps_TB <= 2^(c N_A), c = {c:.12f}")
        ok &= f"{c:.12f}" == ("-1243.252979590252" if bud == "I" else "-1139.252979590252")
    check("Y6 every figure of round 14's verdict table is recomputed and equal to the printed digits", ok)


# ------------------------------------------------------------------------------------------------ Y7 text
def y7():
    say("Y7  text")
    rd = lambda f: " ".join(open(os.path.join(HERE, f), encoding="utf-8").read().split())
    e = rd("PROOF-E2-E2E.md")
    q = rd("PROOF-E2-QROM.md")

    def sect(t, start, end):
        i = t.find(start)
        j = t.find(end, i + 1)
        return t[i:j] if i >= 0 and j > i else ""
    s33 = sect(e, "### 3.3 Composition", "### 3.4 ")
    s55 = sect(e, "### 5.5 Theorem RC", "### 5.6 Lemma BB")
    s56 = sect(e, "### 5.6 Lemma BB", "### 5.7 ")
    s57 = sect(e, "### 5.7 ", "### 5.8 ")
    s61 = sect(e, "### 6.1 ", "### 6.2 ")
    s64 = sect(e, "### 6.4 ", "## 7. ")
    s7 = sect(e, "## 7. (f)", "## 8. ")
    q97 = sect(q, "### 9.7 Birth binding", "## 10.")
    items = [
        ("E2E: status line says revision 9", "Status: revision 9 (2026-12-05)" in e),
        ("E2E: section 22 present", "## 22. Revision 9 (external review round 14" in e),
        ("E2E 5.5: the 'Literal form' paragraph and its mixed weights are gone", "Literal form" not in s55
         and "Written literally the weights are mixed" not in s55),
        ("E2E 5.5: common weights with c_D / (N - J + 1) and Pr[Good' | sigma] <= (N - J + 1) / N",
         "Common weights" in s55 and "c_D / (N - J + 1)" in s55 and "Pr[Good' | sigma] <= (N - J + 1) / N" in s55),
        ("QROM 9.7: the mixed-weights paragraph is gone", "The literal form uses **mixed weights**" not in q97
         and "The mixed weights sum to at most" not in q97 and "Read literally" not in q97),
        ("QROM 9.7: common weights with c_D / (N - J + 1)", "Common weights" in q97 and "c_D / (N - J + 1)" in q97),
        ("E2E 3.3: Rep_K an upper bound on the exception", "upper bound on the capped experiment's failure of premise R"
         in s33),
        ("E2E 5.5: coupling used directly, no conditioning on no repeat",
         "Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]" in s55 and "off Rep_K the salts are independent" not in s55),
        ("E2E 5.6: per-root liveness row approximate / outward", "approximately 2^-185.39 (I) and 2^-169.39 (II)" in s56
         and "2^-185.38" in s56),
        ("E2E 6.4: the automatic-body sentence is gone", "would let an attacker present a different body" not in s64),
        ("E2E 6.4: last certified integer Q = 2^109 - 3", "2^109 - 3" in s64),
        ("E2E 6.4: allowance in the same Q 2^-128 budget", "same Q 2^-128 budget" in s64),
        ("E2E 6.4: witness commitment 32-byte double SHA-256", "32-byte double SHA-256" in s64),
        ("E2E: Fork_P in 3.3, Lemma BB, 5.7, 6.1, section 7", all("Fork_P" in s for s in (s33, s56, s57, s61, s7))),
        ("E2E 3.3 and 5.6: displays read 'and not Fork_P'", "(BAD or Spoof) and not Fork_P" in s33
         and "(BAD_rest or Spoof) and not Fork_P" in s56),
        ("E2E 3.3: the conditional-on-TD opening is replaced", "Every bound of this section is conditional on premise TD"
         not in s33),
        ("E2E section 7: Theorem RC needs no ledger premise", "Theorem RC uses no ledger premise" in s7),
        ("no note claims human review", all("has been reviewed by a human" not in t for t in (e, q))),
    ]
    ok = True
    for name, good in items:
        ok &= good
        say(f"    {name}: {good}")
    check("Y7 the revision-9 passages are in place and the replaced ones are gone", ok)


if __name__ == "__main__":
    y1()
    y2()
    y3()
    y4()
    y5()
    y6()
    y7()
    say()
    say(f"{sum(PASS)} of {len(PASS)} checks pass")
