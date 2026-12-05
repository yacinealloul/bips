"""Checks for PROOF-E2-E2E.md revision 8 and PROOF-E2-QROM.md revision 12 (external review round 13, recovery and TB).

Run with `python3 -I -B proof_e2_e2e8.py` (standard library only); a second run prints the same bytes.

  X1  The TB prefix event. With A = N_A and K = 14 A, the setup is stopped at its completion or at the K-th candidate
      evaluation; TB_fire (evaluation K + 1 is needed) is decided by that prefix. On exact toys (seeds P uniform in a
      set of SP values, salts given by a lazily sampled random function of P, discards on a repeated salt of the
      root): Pr[Rep_K] <= C(K, 2) / SP; Pr[TB_fire and not Rep_K] is the same in the real run and in the run with a
      fresh salt per candidate (the coupling until a repeat); hence Pr[TB_fire] <= Pr[Rep_K] + Pr_fresh[TB_fire].
      A last toy shows why the bounded-count allowance cannot be applied to the uncapped run: seeds can repeat after
      the cap fired, and the uncapped repeat probability exceeds C(K, 2) / SP.
  X2  The sharper discard bound. Pr_fresh[at least 13 A discards among the first 14 A candidates] <=
      e_{13A}(q_1, ..., q_{14A}) = p^(13A) [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2), with q_j = p/2 for j <= A/2 and p
      after; checked against the exact probability on toys and against the old union C(14A, 13A) p^(13A). The
      coefficient bound at x = 13 gives eps_TB <= 2^(c A) with c = 13 log2 p + (1/2) log2(15/2) + (27/2) log2 14
      - 13 log2 13, for every even A; c is computed to 100 digits at both budgets and compared with -1242.803 and
      -1138.803; the old per-A exponent is printed too (it is above them).
  X3  The optional per-root rule (not adopted): its liveness figure, recomputed, with the repeated-seed term.
  X4  Recovery figures with eps_TB added (uncapped RC (ii), Lemma BB, composed): Q = 1, Q = 2^128, the maximum of
      log2(B/Q) on a grid, convexity; and, for comparison, a second charge of the prefix repeat outside the salt term.
  X5  The salt-term absorption ratio: exact at both budgets, and "less than 0.33333340" for every N_A >= 2^32.
  X6  Bitcoin content binding (E2E 6.4): where the generic bound 8 (Q + 1)^2 N 2^-256 stops certifying the per-query
      criterion and where it reaches 1, for N = 2^16 and 2^24.
  X7  Text: the round-13 edits are in the two notes and the replaced phrases are gone.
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


def log2f(fr):
    """log2 of a positive Fraction, exactly enough for printing"""
    return log2(DEC(fr.numerator)) - log2(DEC(fr.denominator))


# ------------------------------------------------------------------------------------------------ X1 prefix event
def prefix_toy(caps, S, SP, K):
    """Exact joint law of (TB_fire, Rep_K) for the real run and the fresh-salt run.

    Labels are taken in a fixed order (roots in order, labels in order). A candidate draws a seed P uniform in SP
    values; in the real run its salt is h(P) for a random function h (lazily sampled: a new seed gets a fresh uniform
    salt, a repeated seed its earlier salt); in the fresh run every candidate gets a fresh uniform salt. A candidate
    is discarded when its salt is among the accepted salts of its root. The run stops at completion or after K
    evaluations; TB_fire = stopped after K evaluations with a label left; Rep_K = two of those evaluations have the
    same seed."""
    order = [(r, i) for r, c in enumerate(caps) for i in range(c)]
    memo = {}

    def go(pos, acc, counts, ev, rep, fresh):
        # returns {(fire, rep): probability}
        key = (pos, acc, counts, ev, rep, fresh)
        if key in memo:
            return memo[key]
        if pos == len(order):
            out = {(False, rep): F(1)}
        elif ev == K:
            out = {(True, rep): F(1)}
        else:
            out = {}
            r, i = order[pos]
            nseen = sum(counts)

            def add(prob, res):
                for k, v in res.items():
                    out[k] = out.get(k, F(0)) + prob * v

            def step(salt, new_counts, new_rep, prob):
                if salt in acc:
                    add(prob, go(pos, acc, new_counts, ev + 1, new_rep, fresh))
                else:
                    nxt = pos + 1
                    nacc = acc | {salt}
                    if nxt < len(order) and order[nxt][0] != r:
                        nacc = frozenset()
                    add(prob, go(nxt, frozenset(nacc), new_counts, ev + 1, new_rep, fresh))

            # a new seed
            pn = F(SP - nseen, SP)
            if pn:
                for v in range(S):
                    c2 = list(counts)
                    c2[v] += 1
                    step(v, tuple(c2), rep, pn / S)
            # a repeated seed whose salt is v
            for v in range(S):
                if counts[v]:
                    pr = F(counts[v], SP)
                    if fresh:
                        for w in range(S):
                            step(w, counts, True, pr / S)
                    else:
                        step(v, counts, True, pr)
        memo[key] = out
        return out

    real = go(0, frozenset(), tuple([0] * S), 0, False, False)
    memo.clear()
    fresh = go(0, frozenset(), tuple([0] * S), 0, False, True)
    return real, fresh


def uncapped_repeat_lower(caps, S, SP, tmax):
    """Lower bound on Pr[two candidates of the uncapped run have the same seed]: before the first repeat the seeds are
    distinct and the salts fresh, so Pr[first repeat at candidate t] = Pr_fresh[T >= t] prod_{i<t}(1 - (i-1)/SP)
    (t - 1)/SP; summed for t <= tmax."""
    # law of T in the fresh run, truncated: label with a earlier accepted salts of its root is geometric
    dist = {0: F(1)}
    for c in caps:
        for a in range(c):
            q = F(a, S)
            new = {}
            for tot, pr in dist.items():
                k = 1
                while tot + k <= tmax:
                    new[tot + k] = new.get(tot + k, F(0)) + pr * q ** (k - 1) * (1 - q)
                    k += 1
            dist = new
    # Pr[T >= t] for t <= tmax, from the truncated law (the missing mass is at T > tmax, so this is a lower bound)
    total = F(0)
    surv = F(1)
    for t in range(1, tmax + 1):
        p_ge_t = sum((pr for tot, pr in dist.items() if tot >= t), F(0))
        if t >= 2:
            total += p_ge_t * surv * F(t - 1, SP)
        surv *= (1 - F(t - 1, SP)) if t >= 2 else 1
    return total


def x1():
    say("X1  the TB prefix event: K = 14 A in the notes; generic K on exact toys")
    ok = True
    some_fire = False
    for caps, S, SP, K in (([2], 2, 16, 4), ([2, 1], 2, 24, 4), ([2, 1], 3, 40, 6), ([3], 3, 64, 6), ([2, 2], 3, 64, 6)):
        real, fresh = prefix_toy(caps, S, SP, K)
        pr_rep = sum((v for (f, r), v in real.items() if r), F(0))
        pr_rep_f = sum((v for (f, r), v in fresh.items() if r), F(0))
        fire_norep_r = real.get((True, False), F(0))
        fire_norep_f = fresh.get((True, False), F(0))
        fire_r = fire_norep_r + real.get((True, True), F(0))
        fire_f = fire_norep_f + fresh.get((True, True), F(0))
        allow = F(comb(K, 2), SP)
        t_rep = pr_rep <= allow and pr_rep == pr_rep_f
        t_coup = fire_norep_r == fire_norep_f
        t_sum = fire_r <= pr_rep + fire_f
        ok &= t_rep and t_coup and t_sum
        some_fire |= fire_norep_r > 0 and pr_rep > 0
        say(f"    caps {caps}, S = {S}, SP = {SP}, K = {K}: Pr[Rep_K] = {float(pr_rep):.6f} <= C(K,2)/SP = "
            f"{float(allow):.6f}: {t_rep}; Pr[TB_fire and not Rep_K] real = fresh = {fire_norep_r}: {t_coup}; "
            f"Pr[TB_fire] = {float(fire_r):.6f} <= {float(pr_rep + fire_f):.6f}: {t_sum}")
    ok &= some_fire
    caps, S, SP, K = [4], 4, 1024, 8
    lb = uncapped_repeat_lower(caps, S, SP, 160)
    allow = F(comb(K, 2), SP)
    exceeds = lb > allow
    ok &= exceeds
    say(f"    uncapped run, caps {caps}, S = {S}, SP = {SP}: Pr[some repeated seed] >= {float(lb):.6f} > "
        f"C(K,2)/SP = {float(allow):.6f} at K = {K}: {exceeds} (seeds repeat after the cap fired)")
    for bud, e in (("I", 32), ("II", 40)):
        A = 2 ** e
        Kb = 14 * A
        lhs = log2(DEC(comb(Kb, 2))) - 256
        dR = 2 * log2(DEC(16 * A)) - 257
        ok &= lhs <= dR
        say(f"    budget {bud:2}: Pr[Rep_K] <= C(14 N_A, 2) 2^-256 = 2^{float(lhs):.4f} <= N_T'^2 2^-257 = "
            f"2^{float(dR):.4f} (the delta_R allowance): {lhs <= dR}")
    check("X1 Rep_K within C(K,2)/SP and the delta_R allowance; the run couples to fresh salts until a repeat; "
          "Pr[TB_fire] <= Pr[Rep_K] + Pr_fresh[TB_fire]; the bounded-count allowance does not bound the uncapped run",
          ok)


# ------------------------------------------------------------------------------------------------ X2 sharper bound
def exact_fire(caps, S, cap_factor=14):
    """Exact Pr[total candidates > cap_factor N] with a fresh uniform salt per candidate (salt set of S values)."""
    N = sum(caps)
    lim = cap_factor * N
    dist = {0: F(1)}
    over = F(0)
    for c in caps:
        for i in range(c):
            q = F(i, S)
            new = {}
            for tot, pr in dist.items():
                k = 1
                while tot + k <= lim:
                    new[tot + k] = new.get(tot + k, F(0)) + pr * q ** (k - 1) * (1 - q)
                    k += 1
                over += pr * q ** (k - 1)
            dist = new
    return over


def coef_new(A):
    """[x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2), exactly (A even)."""
    h = A // 2
    return sum((F(comb(h, i), 2 ** i) * comb(27 * A // 2, 13 * A - i) for i in range(0, h + 1)
                if 0 <= 13 * A - i <= 27 * A // 2), F(0))


def x0_bound_log2_per_A(logp, x0=13):
    """per-A log2 of p^(13A) (1 + x0/2)^(A/2) (1 + x0)^(27A/2) / x0^(13A)"""
    return 13 * logp + log2(1 + DEC(x0) / 2) / 2 + DEC(27) / 2 * log2(1 + DEC(x0)) - 13 * log2(DEC(x0))


def x2():
    say("X2  the sharper discard bound p^(13A) [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2), evaluated at x = 13")
    ok = True
    # (a) exact probability <= new union <= old union, on toys with fresh salts (p = A / S, A even)
    for caps, S in (([1, 1], 3), ([2, 2], 16), ([3, 1], 16), ([4], 12), ([2, 2, 2], 24), ([3, 3], 24)):
        A = sum(caps)
        p = F(A, S)
        ex = exact_fire(caps, S)
        new = p ** (13 * A) * coef_new(A)
        old = comb(14 * A, 13 * A) * p ** (13 * A)
        x13 = p ** (13 * A) * F(15, 2) ** (A // 2) * 14 ** (27 * A // 2) / F(13) ** (13 * A)
        good = ex <= new <= old and new <= x13
        ok &= good
        exs = "0" if ex == 0 else f"2^{float(log2f(ex)):.3f}"
        say(f"    caps {caps}, {S} salt values (A = {A}): exact {exs} <= new 2^{float(log2f(new)):.3f} <= old "
            f"2^{float(log2f(old)):.3f}; x = 13 form 2^{float(log2f(x13)):.3f}: {good}")
    # (b) the coefficient bound at x = 13 against the exact coefficient, and the exact per-A exponents (budget I's p)
    logpI = DEC(-96) + log2(1 + pw(-63))
    cI = x0_bound_log2_per_A(logpI)
    prev = None
    mono = True
    lines = []
    for A in (2, 4, 8, 16, 32, 64, 128):
        ex_per = (log2f(coef_new(A)) + 13 * A * logpI) / A
        ok &= ex_per <= cI
        if prev is not None:
            mono &= ex_per > prev
        prev = ex_per
        lines.append(f"A={A}: {float(ex_per):.6f}")
    say("    budget I's p, exact per-A exponent A^-1 log2(p^(13A) [x^(13A)] ...): " + ", ".join(lines))
    say(f"    every one <= the x = 13 value {float(cI):.6f} (the x = 13 form is a bound for every even A, not a limit);"
        f" increasing in A: {mono}")
    ok &= mono
    # (c) both budgets, 100 digits
    res = {}
    for bud, e, target in (("I", 32, DEC("-1242.803")), ("II", 40, DEC("-1138.803"))):
        logp = DEC(e) - 128 + log2(1 + pw(-63))
        old_ent = 14 * log2(DEC(14)) - 13 * log2(DEC(13)) + 13 * logp
        new = x0_bound_log2_per_A(logp)
        gain = log2(DEC(15) / 28) / 2
        res[bud] = new
        good = new <= target and old_ent > target
        ok &= good and abs((new - old_ent) - gain) < DEC("1e-60")
        say(f"    budget {bud:2}: old union, entropy form, per A: {old_ent:.12f} (above {target}: the old second "
            f"inequality was false)")
        say(f"    budget {bud:2}: new bound, per A:                   {new:.12f} <= {target}: {new <= target}; "
            f"gain (1/2) log2(15/28) = {gain:.12f} per A")
    # (d) p grows with N_A: the per-A exponent c(N_A) is increasing, so the budget figure holds for every even
    # N_A up to the budget's value
    inc = True
    last = None
    for e in (1, 8, 16, 24, 32, 40):
        c = x0_bound_log2_per_A(DEC(e) - 128 + log2(1 + pw(-63)))
        if last is not None:
            inc &= c > last
        last = c
    ok &= inc
    say(f"    c(N_A) = 13 log2(N_A 2^-128 (1 + 2^-63)) + (1/2) log2(15/2) + (27/2) log2 14 - 13 log2 13 is increasing in "
        f"N_A: {inc}")
    say("    printed (exponents rounded up, toward zero): eps_TB <= 2^(-1243.252 N_A) (I) and 2^(-1139.252 N_A) (II)")
    ok &= res["I"] <= DEC("-1243.252") and res["II"] <= DEC("-1139.252")
    check("X2 the sharper bound holds on every toy; the x = 13 evaluation gives eps_TB <= 2^(-1243.252 N_A) (I) and "
          "2^(-1139.252 N_A) (II), hence <= 2^(-1242.803 N_A) and 2^(-1138.803 N_A); the old exponent was above them",
          ok)
    return res


# ------------------------------------------------------------------------------------------------ X3 per-root rule
def x3():
    say("X3  the optional per-root rule (not adopted): a liveness figure")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        A = 2 ** e
        logp = DEC(e) - 128 + log2(1 + pw(-63))
        g = 14 * log2(DEC(14)) - 13 * log2(DEC(13)) + 13 * logp   # per-cap exponent at cap N_A, an upper bound
        fresh = g + DEC(e)                                         # union over at most N_A roots
        rep = log2(DEC(comb(14 * A, 2))) - 256
        tot = log2(pw(fresh) + pw(rep))
        ok &= fresh < DEC("-1000") and tot < rep + DEC("1e-50")
        say(f"    budget {bud:2}: fresh salts: some root stops with probability <= 2^{float(fresh):.1f}; a repeated "
            f"seed among the at most 14 N_A evaluations: <= 2^{float(rep):.2f}; together <= 2^{float(tot):.2f}")
    check("X3 the per-root liveness figure is 2^-1210.8 (I) / 2^-1098.8 (II) under fresh salts, and 2^-185.39 / "
          "2^-169.39 once a repeated seed is counted", ok)


# ------------------------------------------------------------------------------------------------ X4 figures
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
TBC = pw(-1000)  # an upper bound on eps_TB at either budget (X2)


def parts(B):
    NA, NT = B["NA"], B["NT"]
    eS = max(64 * M * L * NPV, NA, M * NBETA, 2 * M * NBETA) * pw(-n)
    ng = (NA * NBETA * (L + KK)) ** 2 * pw(-(n + 1))
    bs = NA ** 3 * pw(-257)
    tr = (NT + 2 * NA * NBETA) ** 2 * pw(-(b + 1))
    sp = NX * NA * NBETA * pw(-n)
    return eS, ng, bs, tr, sp


def RC(B, Q, tb):
    """Theorem RC (ii): capped display with tb = 0, uncapped with tb = eps_TB"""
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
    """3.3: ( sqrt( B_E2^BB + eps_TB + delta_R + B_F(Q + V_F) ) + 2 Q sqrt(eps_seed) )^2 + delta_seed"""
    NW = B["NW"]
    es = NW * (pw(-320) + pw(-320))
    ds = NW ** 2 * (pw(-321) + pw(-321))
    dR = B["NT"] ** 2 * pw(-257)
    return ((BB(B, Q, 0) + tb + dR + BF(B, Q + VF)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def scan(fun, B, tb):
    N = 2048
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = [log2(fun(B, pw(t), tb)) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= DEC("-1e-30") for i in range(1, N))
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i], convex


def x4():
    say("X4  recovery figures with eps_TB explicit (uncapped E_ideal), 100 digits; eps_TB <= 2^-1000 at either budget")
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
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at 2^{float(at):g}"
                f"  convex {cv}  printed digits kept {same}")
    c2 = log2(COMP(BUD["II"], pw(128), TBC)) - 128
    say(f"    budget II composed: log2(B/Q) at Q = 2^128 = {c2:.6f}")
    ok &= f"{c2:.6f}" == "-143.974472"
    # comparison only: the prefix repeat charged a second time, outside the salt term
    say("    comparison (not the adopted accounting): Rep_K charged once more, C(14 N_A, 2) 2^-256 added outside")
    worst = DEC(0)
    for bud, e in (("I", 32), ("II", 40)):
        B = BUD[bud]
        extra = DEC(comb(14 * 2 ** e, 2)) * pw(-256)
        for name in ("RC", "BB", "composed"):
            fun = funs[name]
            v1 = log2(fun(B, DEC(1), TBC + extra))
            d = v1 - log2(fun(B, DEC(1), TBC))
            worst = max(worst, d)
            mx, at, cv = scan(fun, B, TBC + extra)
            ok &= mx <= -128 and cv
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f} (moves by {float(d):.2e} bit)  max log2(B/Q) {mx:.9f}  convex {cv}")
    ok &= worst < DEC("1e-7")
    check("X4 with eps_TB explicit every printed recovery digit stays (RC uncapped, BB, composed, both budgets); "
          "convex; criterion met; a second charge of Rep_K would move the Q = 1 exponents by less than 1e-7 bit", ok)


# ------------------------------------------------------------------------------------------------ X5 ratio
def x5():
    say("X5  salt-term absorption: [C(N_A,3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257] / [N_A^3 2^-257] at N_T' = 16 N_A")
    ok = True
    for bud, e in (("I", 32), ("II", 40)):
        A = 2 ** e
        r = F(2 * comb(A, 3), A ** 3) * F(2 ** 63 + 1, 2 ** 63) ** 2 + F(256 * A * A, A ** 3)
        r_pref = F(2 * comb(A, 3), A ** 3) * F(2 ** 63 + 1, 2 ** 63) ** 2 + F(2 * comb(14 * A, 2), A ** 3)
        good = r < F(33333340, 10 ** 8) and r_pref < r and (bud != "I" or r > F(33333339, 10 ** 8))
        ok &= good
        say(f"    budget {bud:2}: ratio = {DEC(r.numerator) / DEC(r.denominator):.15f}; with the prefix count "
            f"C(14 N_A, 2) 2^-256 in place of N_T'^2 2^-257: {DEC(r_pref.numerator) / DEC(r_pref.denominator):.15f}")
    # every N_A >= 2^32: ratio(A) <= (1 + 2^-63)^2 / 3 + 256 / A <= (1 + 2^-63)^2 / 3 + 2^-24
    ub = F(2 ** 63 + 1, 2 ** 63) ** 2 / 3 + F(1, 2 ** 24)
    good = ub < F(33333340, 10 ** 8)
    ok &= good
    say(f"    every N_A >= 2^32: ratio <= (1 + 2^-63)^2 / 3 + 2^-24 = {DEC(ub.numerator) / DEC(ub.denominator):.15f}"
        f" < 0.33333340: {good}; the old 'at most 0.33333339' is false at budget I")
    check("X5 the ratio is less than 0.33333340 for every N_A >= 2^32 (0.333333392705147 at budget I)", ok)


# ------------------------------------------------------------------------------------------------ X6 content binding
def x6():
    say("X6  content binding: generic bound 8 (Q + 1)^2 N 2^-256 against the criterion Q 2^-128")
    ok = True
    for le, exp_cross, exp_one in ((16, 109, DEC("118.5")), (24, 101, DEC("114.5"))):
        N = pw(le)
        Mx = pw(128) / (8 * N)          # criterion holds iff (Q + 1)^2 / Q <= Mx
        qstar = ((Mx - 2) + ((Mx - 2) ** 2 - 4).sqrt()) / 2
        q_one = (pw(256) / (8 * N)).sqrt() - 1
        lq, l1 = log2(qstar), log2(q_one)
        # (Q + 1)^2 / Q is increasing for Q >= 1, so the criterion fails for every Q in (Q*, 2^128]
        after = 8 * (qstar * 2 + 1) ** 2 * N * pw(-256) > qstar * 2 * pw(-128)
        ok &= abs(lq - exp_cross) < DEC("1e-9") and abs(l1 - exp_one) < DEC("1e-9") and after
        say(f"    N = 2^{le}: per-query criterion certified only up to Q* = 2^{lq:.12f}; the bound reaches 1 at "
            f"Q = 2^{l1:.12f}")
    check("X6 the generic content-binding bound stops certifying the per-query criterion near 2^109 (N = 2^16) and "
          "2^101 (N = 2^24), and reaches 1 near 2^118.5 and 2^114.5", ok)


# ------------------------------------------------------------------------------------------------ X7 text
def x7():
    say("X7  text")

    def read(name):
        return open(os.path.join(HERE, name), encoding="utf-8").read()

    qrom, e2e = read("PROOF-E2-QROM.md"), read("PROOF-E2-E2E.md")
    flat = lambda s: " ".join(s.split())
    fq, fe = flat(qrom), flat(e2e)
    tests = [
        ("E2E: revision 8 in the status line", "Status: revision 8" in fe),
        ("E2E: section 20 present", "## 20. Revision 8" in e2e),
        ("E2E: prefix event Rep_K and K = 14 N_A in 5.6", "Rep_K" in fe and "K = 14 N_A" in fe),
        ("E2E: sharper bound in 5.6", "(1 + x/2)^(A/2) (1 + x)^(27A/2)" in fe and "-1243.252" in fe),
        ("E2E: eps_TB inside the square root of 3.3",
         "sqrt( B_E2^BB(Q) + eps_TB + delta_R + B_F(Q + V_F) )" in fe),
        ("E2E: uncapped RC (ii) display with eps_TB", "+ eps_TB" in fe and "in the capped experiment E_ideal^TB" in fe),
        ("E2E: ratio 'less than 0.33333340'", "less than 0.33333340" in fe
         and "the left side is at most 0.33333339 times the right" not in fe),
        ("E2E: salt-domain weighting in 5.5", "measured query-domain probabilit" in fe and "admissible salt setup" in fe),
        ("E2E: DP post-issuance wording (another label)", "including a slot of another label" in fe),
        ("E2E: 'freezes the coin for good' replaced",
         all(x not in fe for x in ("freezes the coin for good, and so does", "is frozen for good, since",
                                   "later coins are frozen for good", "freezes that address's coins for good"))
         and fe.count("leaves no eligible epoch for this restore") >= 4),
        ("E2E: 6.4 per-query crossover near 2^109", "2^109" in fe and "explicit Bitcoin binding assumption" in fe),
        ("QROM: revision 12 in the status line", "Status: revision 12" in fq),
        ("QROM: section 26 present", "## 26. Revision 12" in qrom),
        ("QROM: salt-domain weighting in 9.7", "measured query-domain probabilit" in fq and "admissible salt setup" in fq),
        ("QROM: DP post-issuance wording (another label)", "including a slot of another label" in fq),
        ("QROM: TB prefix and sharper bound in 9.7", "Rep_K" in fq and "-1243.252" in fq),
        ("QROM: no unqualified old exponent claim in 9.7",
         "C(14 N_A, 13 N_A) (N_A 2^-128 (1 + 2^-63))^(13 N_A) <= 2^(-1242.8 N_A)" not in fq),
    ]
    ok = True
    for name, t in tests:
        say(f"    {name}: {t}")
        ok &= t
    check("X7 the round-13 edits are in both notes and the replaced passages are gone", ok)


x1()
x2()
x3()
x4()
x5()
x6()
x7()
say()
say(f"{sum(PASS)} of {len(PASS)} checks pass")
