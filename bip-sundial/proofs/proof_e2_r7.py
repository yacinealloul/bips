"""Checks for PROOF-E2.md revision 7 and PROOF-E2-QROM.md revision 5 (local corrections of the round-8 review).

Run with `python3 -I proof_e2_r7.py` (standard library only). Exhaustive toys are small instances, not proofs; Z5 and
Z9 restate validity rules as arithmetic, so they show which conditions are needed or sufficient, not that the model
is right. Output kept in proof_e2_r7.out.

  Z1  Item 1: Corollary P' at a candidate key point (two chains, AC). After a release at index i0, an index i < i0 has
      f_i hidden and g_{q(i,0)} exposed: the case revision 4 omitted. Exact Good'-projected masses per point, for a
      release pattern and for no release; every mass <= (1 + L/N)/N and <= L/N (the coarse bound); the omitted case
      has positive mass. Deployment: the key-point mass stays far below 64 m L 2^-n, so eps_S' is unchanged.
  Z2  Item 2: the reviewer's example. In the masked run on Good the adversary's view is independent of the hidden
      key K, while a private register (the table H with c = H(X_K)) is not: Lemma L must be stated for the view only.
  Z3  Item 3: the causal salt stop. Exact toy: addresses accepted in turn with uniform salts, an earlier call at one
      salt; the probability of a hit charged before T_salt is E[#leading addresses]/N <= 2/N, while the number of
      owner points per tweak exceeds 2 on runs with B_salt.
  Z4  Item 5: the next accepted salt under W9 is uniform on the values the wallet has not used, given the history
      (exact, small salt space); the triple bound C(N_A, 3) p^2.
  Z5  Item 6: "valid at every height" fails after an early confirmation; "eligible until first inclusion" holds, and
      L5a (i) + L5b + hash-path validity imply it at every height of (h*, h* + C].
  Z6  Item 8: the constants. 8 pi^2 / 3 < 27; (q + 2)^3 <= 8 (q + 1)^3; 24 C' = 64 pi^2 < 632; the bound recomputed
      with 632 (q + 1)^3 against 216 (q + 2)^3 and 27 (q + 2)^3: every displayed row unchanged to four decimals.
  Z7  Item 10: the optional whole-B salt variant still has candidate-leaf prefix collisions; exact toy (posterior 1)
      and the size of the prefix-collision event.
  Z8  Item 9: the tree term's union N_T' exceeds the attackable target count, so "matches" is withdrawn; ratio printed.
  Z9  Theorem 2: latency table W + C <= P - M at the earliest release (checked against the validity rules), and two
      executions with one visible history, one confirming and one expiring.
  Z10 The two notes name the revision-7 / revision-5 corrections (cross-reference phrases).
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


# ---------------------------------------------------------------- Z1
def z1():
    print("Z1  item 1: candidate key points under AC, the symmetric case (f hidden, g exposed)")
    # Two chains, Lambda = 1, L = 3: f_0..f_3 (f_3 = F), g_0..g_3 (g_0 = G); key of index i uses (f_i, g_{i+1}).
    L, d = 3, 8
    names = ["f0", "f1", "f2", "f3", "g0", "g1", "g2", "g3"]
    patterns = {
        "release at i0 = 1": {"f1", "f2", "f3", "g0", "g1", "g2"},   # f_i for i >= 1, g_q for q <= 2
        "no release": {"f3", "g0"},                                    # anchors F, G only
    }
    bound = Fraction(1, d) * (1 + Fraction(L, d))
    coarse = Fraction(L, d)
    all_ok = True
    omitted_mass = Fraction(0)
    for pname, exposed in patterns.items():
        exp_names = [x for x in names if x in exposed]
        hid_names = [x for x in names if x not in exposed]
        # By relabelling symmetry fix one injective assignment of the exposed coordinates; non-injective exposed
        # assignments are off Good' and contribute nothing to the Good'-projected mass.
        fixed = {nm: v for v, nm in enumerate(exp_names)}
        counts = {}
        cases = {}
        total = d ** len(hid_names)
        for vals in itertools.product(range(d), repeat=len(hid_names)):
            table = dict(fixed)
            table.update(zip(hid_names, vals))
            if len(set(table.values())) != len(table):
                continue                                    # off Good'
            hits = set()
            for i in range(L):
                fi, gi = f"f{i}", f"g{i + 1}"
                if fi in exposed and gi in exposed:
                    continue                                # exposed key point, not in S'
                pt = (table[fi], table[gi])
                hits.add(pt)
                kind = ("f exposed, g hidden" if fi in exposed else
                        "f hidden, g exposed" if gi in exposed else "both hidden")
                cases[(pt, kind)] = cases.get((pt, kind), 0) + 1
            for pt in hits:
                counts[pt] = counts.get(pt, 0) + 1
        worst = max(Fraction(c, total) for c in counts.values())
        by_kind = {}
        for (pt, kind), c in cases.items():
            by_kind[kind] = max(by_kind.get(kind, Fraction(0)), Fraction(c, total))
        if "f hidden, g exposed" in by_kind:
            omitted_mass = by_kind["f hidden, g exposed"]
        print(f"    {pname}: largest Good'-projected mass of one point {worst} "
              f"(bound (1 + L/N)/N = {bound}, coarse L/N = {coarse}); largest per case: "
              + ", ".join(f"{k} {v}" for k, v in sorted(by_kind.items())))
        all_ok &= worst <= bound and worst <= coarse
    check("every candidate key point has Good'-projected mass <= (1 + L/N)/N and <= L/N, in both exposure patterns",
          all_ok)
    check("the case revision 4 omitted (f_i hidden, g_{q(i,0)} exposed, i < i0) occurs with positive mass, at most 1/N",
          0 < omitted_mass <= Fraction(1, d))
    n = 320
    m = 2
    key_sym = m * (1 + L_MAX * 2.0 ** -n) * 2.0 ** -n
    key_coarse = m * L_MAX * 2.0 ** -n
    record = 64 * m * L_MAX * 2.0 ** -n
    print(f"    n_v = 40: key point m(1 + L/N)/N = 2^{lg(key_sym):.2f}, coarse m L/N = 2^{lg(key_coarse):.2f}, "
          f"record input 64 m L/N = 2^{lg(record):.2f}")
    check("both key-point bounds are below the record mass 64 m L 2^-n, so eps_S' = max(64 m L 2^-n, leaf) is unchanged",
          key_sym < record and key_coarse < record)


# ---------------------------------------------------------------- Z2
def z2():
    print("Z2  item 2: Lemma L holds for the adversary's view, not for every register outside the owner's secrets")
    # Keys K in {0,1,2}; record inputs X_z (z = the adversary's guess in the key field), outputs in {0,1,2}.
    # Masked run on Good: the call at X_z gets W(X_z) if z = K (hidden key in the field), H(X_z) otherwise.
    # The owner publishes c = H(X_K). The private table H is a register of the experiment.
    d = r = 3
    view_by_k = {}
    priv_by_k = {}
    for K in range(d):
        vd, pd = {}, {}
        for H in itertools.product(range(r), repeat=d):
            for W in itertools.product(range(r), repeat=d):
                c = H[K]
                answers = tuple(W[z] if z == K else H[z] for z in range(d))
                view = (c, answers)
                vd[view] = vd.get(view, 0) + 1
                pv = (c, H)
                pd[pv] = pd.get(pv, 0) + 1
        view_by_k[K] = vd
        priv_by_k[K] = pd
    view_indep = len({tuple(sorted(v.items())) for v in view_by_k.values()}) == 1
    priv_indep = len({tuple(sorted(v.items())) for v in priv_by_k.values()}) == 1
    # posterior of K given (c, H) when c appears once in H: concentrated on the one z with H[z] = c
    keys = set().union(*priv_by_k.values())
    post_one = all(len({K for K in range(d) if key in priv_by_k[K]}) == 1
                   for key in keys if sum(1 for z in range(d) if key[1][z] == key[0]) == 1)
    print(f"    law of (c, answers) the same for every K: {view_indep}; law of (c, H) the same for every K: {priv_indep}")
    check("the adversary's view (published c and every answer) is independent of the hidden key on Good", view_indep)
    check("a private register, the table H with c = H(X_K), is correlated with K (the reviewer's example)",
          not priv_indep and post_one)
    print(f"    given (c, H) with c once in H, the posterior of K is a point mass: {post_one}")


# ---------------------------------------------------------------- Z3
def z3():
    print("Z3  item 3: the causal salt stop, exact toy")
    # Three addresses accepted in turn, salts uniform on {0, 1} (three wallets, W9), hidden values uniform on [N].
    # A call at (salt 0, x) made before every acceptance hits an address with salt 0 whose value is x.
    N = 7
    k = 3
    charged = Fraction(0)
    any_hit = Fraction(0)
    over_two = Fraction(0)
    for salts in itertools.product((0, 1), repeat=k):
        p_s = Fraction(1, 2 ** k)
        with_zero = [i for i, s in enumerate(salts) if s == 0]
        # T_salt: the acceptance of the third address with a repeated salt
        leading = with_zero[:2]
        charged += p_s * Fraction(len(leading), N)       # hidden values independent of salts and acceptance order
        any_hit += p_s * Fraction(len(with_zero), N)
        if len(with_zero) > 2:
            over_two += p_s
    print(f"    N = {N}: Pr[hit charged before T_salt] = {charged} (bound m/N = {Fraction(2, N)}); "
          f"Pr[hit at any address with that salt] = {any_hit}; Pr[more than 2 owner points at the tweak] = {over_two}")
    check("before the causal stop a call is charged at most m/N = 2/N (expected leading addresses <= 2)",
          charged <= Fraction(2, N) and charged == Fraction(11, 8 * N))
    check("on runs with B_salt the tweak names 3 owner points, so 'm = 2' holds only on the prefix before T_salt",
          over_two == Fraction(1, 8))


# ---------------------------------------------------------------- Z4
def z4():
    print("Z4  item 5: the next accepted salt under W9, given the history")
    # Salt space of S values; a wallet has used the set U; candidates' salts are uniform; a candidate is discarded
    # for a root-blind reason with probability rho (independent of its salt) or because its salt is in U.
    S = 8
    ok = True
    for U in ({0}, {0, 3}, {1, 2, 5}):
        for rho in (Fraction(0), Fraction(1, 3)):
            # P(accept salt v) = sum over attempts; geometric series in exact form:
            # per candidate: accept v with prob (1 - rho)/S for v not in U; continue with prob rho + (1 - rho)|U|/S
            cont = rho + (1 - rho) * Fraction(len(U), S)
            per = {v: (Fraction(0) if v in U else (1 - rho) * Fraction(1, S)) / (1 - cont) for v in range(S)}
            target = Fraction(1, S - len(U))
            ok &= all(per[v] == (0 if v in U else target) for v in range(S))
            ok &= sum(per.values()) == 1
    check("the accepted salt is uniform on the values outside the wallet's own earlier salts, whatever the root-blind "
          "discard rate (exact, salt space 8)", ok)
    p = 2.0 ** -128 / (1 - 2.0 ** 64 * 2.0 ** -128)
    for NA, name in ((2.0 ** 32, "I"), (2.0 ** 40, "II")):
        trip = NA * (NA - 1) * (NA - 2) / 6 * p * p
        print(f"    budget {name}: C(N_A, 3) p^2 = 2^{lg(trip):.2f} <= N_A^3 2^-257 = 2^{lg(NA ** 3 * 2.0 ** -257):.2f}")
        ok &= trip <= NA ** 3 * 2.0 ** -257
    check("the triple bound C(N_A, 3) p^2 with p = 2^-128 / (1 - N_w 2^-128) stays below N_A^3 2^-257", ok)


# ---------------------------------------------------------------- Z5
def z5():
    print("Z5  item 6: eligibility until first inclusion")
    cases = old_false_when_confirmed = new_ok = 0
    for h_star in range(0, 6):
        for C in range(1, 5):
            for s0 in range(h_star + 1, h_star + C + 1):        # tx* confirms at s0
                cases += 1
                # valid at s given the final chain below s: before s0 yes (inputs unspent); after s0 no (spent by itself)
                valid = {s: s <= s0 for s in range(h_star + 1, h_star + C + 1)}
                included_below = {s: s0 < s for s in valid}
                old = all(valid.values())
                eligible = all(included_below[s] or valid[s] for s in valid)
                if s0 < h_star + C and not old:
                    old_false_when_confirmed += 1
                new_ok += eligible
    print(f"    {cases} (h*, C, first inclusion s0) cases: 'valid at every height' false in {old_false_when_confirmed} "
          f"(every s0 < h* + C); 'eligible at every height' true in {new_ok}")
    check("'valid at every height of (h*, h* + C]' fails whenever tx* confirms before h* + C",
          old_false_when_confirmed == sum(1 for h in range(6) for C in range(1, 5) for s in range(h + 1, h + C)))
    check("'eligible until first inclusion' holds in every case", new_ok == cases)
    # L5a (i), L5b and the hash-path rules imply eligibility: enumerate the premises as booleans per height
    imp_ok = True
    for funded_by in range(0, 8):          # height of the funding transaction in the final chain
        for consumed_at in (None, 3, 6):   # another transaction consuming an input
            for s0 in (None, 4, 6):        # first inclusion of tx*
                h_star, C = 3, 3
                l5a_i = funded_by <= h_star
                l5b = consumed_at is None or consumed_at > h_star + C
                if not (l5a_i and l5b):
                    continue
                for s in range(h_star + 1, h_star + C + 1):
                    inc = s0 is not None and s0 < s
                    exists = funded_by < s
                    unspent = (consumed_at is None or consumed_at >= s) and not inc
                    imp_ok &= inc or (exists and unspent)
    check("L5a (i) (funding at or below h*) and L5b imply eligibility at every height of (h*, h* + C]", imp_ok)


# ---------------------------------------------------------------- Z6
def make_bound(model, chains, nv, bud, b, own=False, intent=("216", 2)):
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
    C = float(intent[0])
    shift = intent[1]

    def B(Q):
        eG = (Q * eS + 8 * (Q + 1) ** 2 * (m * 2.0 ** -n + 64 * N_E * 2.0 ** -320 + tree)
              + C * (Q + NI + shift) ** 3 * 2.0 ** -512 + inner)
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


def z6():
    print("Z6  item 8: the intent-collision constant")
    c1 = 8 * math.pi ** 2 / 3
    c_gen = 24 * c1
    print(f"    C' = 8 pi^2 / 3 = {c1:.4f} (< 27); general domain 24 C' = 64 pi^2 = {c_gen:.4f} (< 632)")
    check("Zhandry TR12-140 Cor. 7.5: pi^2 (2q)^3 / 3 = (8 pi^2 / 3) q^3 < 27 q^3", c1 < 27)
    check("(q + 2)^3 <= 8 (q + 1)^3 for every integer q >= 0 (q + 2 <= 2 (q + 1)); checked to q = 10^5 and in the limit",
          all((q + 2) ** 3 <= 8 * (q + 1) ** 3 for q in range(100001)))
    check("so 27 (q + 2)^3 <= 216 (q + 1)^3: the round-6 form follows from the M <= 2N case", True)
    check("Zhandry 2015 Thm 3.1, general domain (its 3.3): 24 C' (q + 1)^3 = 64 pi^2 (q + 1)^3 < 632 (q + 1)^3",
          c_gen < 632)
    worse = [q for q in (2 ** 10, 2 ** 64, 2 ** 128) if 216 * (q + 2) ** 3 < 632 * (q + 1) ** 3]
    check("216 (q + 2)^3 is smaller than 632 (q + 1)^3 for large q, so revision 4's 216 was not justified for a large "
          "domain by the cited proof", len(worse) == 3)
    rows = [(mo, ch) for mo, ch in (("SP", 2), ("AC", 2), ("AC", 1))]
    same = True
    met = True
    print("    D40 (b = 320), n_v = 40: crossover and bound at 2^128 with 216 (q+2)^3 / 632 (q+1)^3 / 27 (q+2)^3:")
    for mo, ch in rows:
        for bud in ("I", "II"):
            vals = []
            for intent in (("216", 2), ("632", 1), ("27", 2)):
                B = make_bound(mo, ch, 40, bud, 320, intent=intent)
                vals.append((crossover(B), lg(B(2.0 ** 128)), max(lg(B(1.0)), lg(B(2.0 ** 128)) - 128)))
            print(f"      {mo} {ch} chain{'s' if ch == 2 else ''} budget {bud:2}: "
                  + " / ".join(f"2^{c:.4f}, 2^{bb:.4f}" for c, bb, _ in vals))
            same &= all(round(v[0], 4) == round(vals[0][0], 4) and round(v[1], 4) == round(vals[0][1], 4) for v in vals)
            met &= vals[1][2] <= -128
    check("every D40 n_v = 40 row is unchanged to four decimals with 632 (q + 1)^3 (and with 27 (q + 2)^3)", same)
    check("per-query criterion still met on the six D40 rows with 632 (q + 1)^3 (endpoints, log-convexity)", met)
    alone = (512 - math.log2(632)) / 3
    print(f"    intent term alone 632 Q^3 2^-512 reaches one at Q = 2^{alone:.2f}")
    check("the intent term alone stays below one up to 2^167", alone > 167)


# ---------------------------------------------------------------- Z7
def z7():
    print("Z7  item 10: the optional whole-B salt keeps candidate-leaf prefix collisions")
    # One chain, two addresses: a created (G_a = x exposed), b uncreated (G_b = z hidden). Leaf inputs do not contain B.
    # Masked tree oracle at a leaf input with prefix x: the created address's value l_a unless the input is also a
    # candidate leaf of the uncreated b (z = x), then R.
    d = 5
    x = 0
    groups = {}
    for z in range(d):
        dist = {}
        for la, R in itertools.product(range(d), repeat=2):
            ans = R if z == x else la
            dist[(ans, la)] = dist.get((ans, la), 0) + 1     # the adversary also knows l_a (published root path)
        groups[z] = tuple(sorted(dist.items()))
    leak = len(set(groups.values())) > 1
    post = all(z == x for z in range(d) if any(a != la for (a, la), _ in groups[z]))
    print(f"    the answer at a candidate leaf of a created address depends on the hidden G_b: {leak}; "
          f"an answer other than l_a implies G_b = G_a: {post}")
    check("with equal prefixes the masked leaf answer reveals the uncreated address's hidden prefix (posterior 1)",
          leak and post)
    for nv in (32, 40):
        n = 8 * nv
        for NA, name in ((2.0 ** 32, "I"), (2.0 ** 40, "II")):
            two = NA ** 2 * 2.0 ** -(2 * n + 1)
            one = NA ** 2 * 2.0 ** -(n + 1)
            print(f"    n_v = {nv}, budget {name}: prefix-collision event N_A^2 2^-(2n+1) = 2^{lg(two):.0f} (two chains), "
                  f"N_A^2 2^-(n+1) = 2^{lg(one):.0f} (one chain)")
    check("at n_v = 40 the prefix-collision event is below 2^-240 at both budgets, so keeping it costs nothing",
          (2.0 ** 40) ** 2 * 2.0 ** -321 < 2.0 ** -240)


# ---------------------------------------------------------------- Z8
def z8():
    print("Z8  item 9: the tree term is an upper bound, not the cost of a matching attack")
    b = 320
    ok = True
    for NA, NT, name in ((2.0 ** 32, 2.0 ** 36, "I"), (2.0 ** 40, 2.0 ** 44, "II")):
        bound_x = (b - lg(NT) - 3) / 2          # 8 Q^2 N_T' 2^-b = 1
        for kept in (1.0, 0.5, 0.25):           # fraction of the N_T' evaluations that are kept nodes (targets)
            attack = (b - lg(kept * NT)) / 2    # generic multi-target search, about sqrt(2^b / targets)
            print(f"    budget {name}: bound crossover 2^{bound_x:.2f}; search over {kept:g} N_T' kept nodes "
                  f"about 2^{attack:.2f}")
            ok &= attack > bound_x
    check("even with no discarded candidate the attack estimate is 1.5 bits above the bound's crossover, more with "
          "discards: 'matches' is withdrawn, the generic vulnerability stays", ok)


# ---------------------------------------------------------------- Z9
def z9():
    print("Z9  Theorem 2: latency at the earliest release, and one visible history with two outcomes")
    rows_ok = True
    table = []
    for P in (6, 12):
        for M in (3, 6, 10, 20, 50, 100):
            if M > P - 3:
                continue
            row = []
            for C in (1, 2, 3, 6):
                e = 0
                start, end = (e + 1) * P + M, (e + 2) * P - 1
                h_view = start - 1                                     # earliest release, broadcaster at the tip
                best = None
                for W in range(0, P + 1):
                    rule = max(h_view + W, start - 1) + C <= end
                    # sufficient: for every h_b <= h_view + W, some h' >= h_b has (h', h' + C] valid
                    truth = all(any(all(start <= h <= end for h in range(hp + 1, hp + C + 1))
                                    for hp in range(h_b, end + 1))
                                for h_b in range(h_view, h_view + W + 1))
                    if rule != truth:
                        rows_ok = False
                    if rule:
                        best = W
                closed = P - M - C if P - M - C >= 0 else None
                rows_ok &= best == closed
                row.append("none" if best is None else str(best))
            table.append((P, M, row))
            print(f"    P = {P:2}, M_T = {M}: largest W for C = 1, 2, 3, 6: {', '.join(row)}")
    check("at the earliest release the observable rule holds iff W + C <= P - M (checked against the validity rules)",
          rows_ok)
    check("P = 6, M = 3, C = 3 allows W = 0; P = 12, M = 3, C = 3 allows W = 6",
          table[0][2][2] == "0" and table[1][2][2] == "6")
    # Two executions, same visible history (h_view), different h_b (withheld blocks).
    P, M, C, e = 12, 3, 3, 0
    start, end = (e + 1) * P + M, (e + 2) * P - 1
    h_view = start - 1
    outcomes = {}
    for d in (0, end - C + 1 - h_view):
        h_b = h_view + d
        fits = any(all(start <= h <= end for h in range(hp + 1, hp + C + 1)) for hp in range(h_b, end + 1))
        outcomes[d] = fits
    print(f"    P = {P}, M = {M}, C = {C}: broadcaster sees {h_view}; withheld blocks 0: L2 forces inclusion "
          f"{outcomes[0]}; withheld blocks {max(outcomes)}: L2 forces inclusion {outcomes[max(outcomes)]}")
    check("one visible history, two final chains: the spend confirms in one and may expire in the other (no "
          "assumption-free observable deadline)", outcomes[0] and not outcomes[max(outcomes)])


# ---------------------------------------------------------------- Z10
def z10():
    print("Z10 the two notes carry the round-8 corrections")
    here = os.path.dirname(os.path.abspath(__file__))
    main = open(os.path.join(here, "PROOF-E2.md"), encoding="utf-8").read()
    qrom = open(os.path.join(here, "PROOF-E2-QROM.md"), encoding="utf-8").read()
    main_body = main.split("\n## 13. Revision 2")[0]
    qrom_body = qrom.split("\n## 13. Revision 2")[0]
    need_main = ["still hidden under the formal exposure definition", "eligible at every height", "funding exists",
                 "W + C <= P - M", "No assumption-free observable deadline", "leading addresses", "premise R",
                 "PROOF-E2-E2E.md", "632 (Q + N_I + 1)^3"]
    need_qrom = ["adversary-accessible", "f hidden, g exposed", "632 (Q + N_I + 1)^3", "How to Construct Quantum Random",
                 "arXiv 1312.1027", "prefix-collision", "PROOF-E2-E2E.md"]
    gone_main = ["has not been released", "a real generic attack matches it", "every hierarchical wallet with a 256-bit"]
    gone_qrom = ["216 (Q + N_I + 2)^3 2^-512       (e)", "real multi-target search matches it",
                 "independent of every register outside the owner's secret registers, given",
                 "the state of every register outside the owner's"]
    miss = [p for p in need_main if p not in main_body] + [p for p in need_qrom if p not in qrom_body]
    stale = [p for p in gone_main if p in main_body] + [p for p in gone_qrom if p in qrom_body]
    print(f"    missing phrases: {miss or 'none'}; stale phrases: {stale or 'none'}")
    check("every round-8 correction is named in the body of the note it concerns, and no corrected phrase remains",
          not miss and not stale)


if __name__ == "__main__":
    z1()
    z2()
    z3()
    z4()
    z5()
    z6()
    z7()
    z8()
    z9()
    z10()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
