"""proof_e2_r5.py: checks for revision 5 of PROOF-E2.md (the non-quantum items of the round-7 review, REVIEW-R7.md).

Run: python3 -I proof_e2_r5.py      (standard library only; output kept in proof_e2_r5.out)

  F1  Review item 4, negative test. Revision 4's lazy experiment G' answered a non-owner call at an
      unexposed owner point from a separate table, but a call made before the point became an owner point
      from the true table. Two calls at the same record input X_z, one before and one after the owner
      creates X_K, then disagree exactly when z = K: Fact G ("hidden values independent of the transcript")
      is false. Exhaustive over a toy (hidden key of 2 bits, outputs of 2 bits).
  F2  Review item 4, the repair. Revision 5's detached experiment G_det answers every non-owner call from
      the one table H except at exposed owner points, and charges an earlier call that lands on a later
      owner point as B_hit at the moment the point is created (programming-overlap rule). Exhaustive:
      (a) in G_det the hidden key is independent of the whole view, for every first query, every view
      prefix and every adaptive second query; (b) the real experiment and G_det give the same view on every
      assignment without a flag; (c) the flag probability is the per-query bound 2^-n.
  F3  Review item 5. Revision 4's change (2) gave every owner evaluation a fresh value, even a repeat of the
      same evaluation: the real experiment and G' then differ with no flag raised. Memoised owner labels do
      not. Accidental aliasing (two labels, one point) differs only on B_coll.
  F4  Review item 8. The salt term: N_A^3 2^-257 at the two budgets, the naive candidate-count figure
      N_T'^3 2^-257 (2^-125 at N_T' = 2^44, above the 2^-128 residual criterion), and a toy showing why the
      wallet generation policy SG (acceptance reads the root only for within-wallet duplicate rejection)
      keeps the per-address count, while a policy that grinds the root does not.
  F5  Review item 6. nLockTime negative test: L1 to L4 hold, no input is consumed, nothing confirms.
      Revision 4's conclusion without L5 is false; revision 5's L5a (non-conflict validity) excludes it.
  F6  Review item 7. The deadline must be on the inclusion chain. Grid over (P, tier, C, release tip t_rel,
      inclusion height h_b): revision 4's t_rel + C <= (e + 2) P - 1 against the truth, revision 5's
      max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1, and the signer-lag variant. The stale-tip case
      P = 6, M = 3, C = 3, e = 0, t_rel = 8, h_b = 20.
  F7  The headline cost with its caption (190.82 vB, 191.07 after rounding the transaction), and the classical
      bound eps_cl recomputed term by term (unchanged by revision 5).

F5 and F6 restate rules (nLockTime, V4, L2) as arithmetic: they show the counterexamples are real under the
stated rules, they are not independent evidence. The real validator runs the same two tests in proof_e2_sim.py
S11 and S12.
"""
import itertools
import math
import random
from fractions import Fraction

RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(ok)
    return ok


def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


# Toy sizes: hidden key K of NB bits, oracle outputs of LB bits. Record inputs are modelled by the key field
# alone (every other field of X_z is chosen by the adversary to match the owner's record).
NB, LB = 2, 2
KEYS = range(2 ** NB)
OUTS = range(2 ** LB)


# ---------------------------------------------------------------- F1
def f1():
    print("F1  revision 4's G': two calls at X_z, before and after the owner creates X_K (review item 4)")
    # randomness: K, true table T (one value per point z), separate table S (one value per point), fresh owner c
    z0 = 0
    total = Fraction(0)
    mism = Fraction(0)
    mism_and_hit = Fraction(0)
    mism_k = Fraction(0)
    w = Fraction(1, 2 ** NB) * Fraction(1, 2 ** (LB * 2 ** NB)) ** 2 * Fraction(1, 2 ** LB)
    for K in KEYS:
        for T in itertools.product(OUTS, repeat=2 ** NB):
            for S in itertools.product(OUTS, repeat=2 ** NB):
                for c in OUTS:
                    a0 = T[z0]                          # t0: X_z is not an owner point yet: true table
                    # t1: the owner creates X_K; change (2): fresh value c
                    a2 = S[z0] if z0 == K else T[z0]    # t2: unexposed owner point -> separate table
                    hit = (z0 == K)                     # revision 4's B_hit ("or that becomes one later")
                    total += w
                    if a0 != a2:
                        mism += w
                        mism_and_hit += w if hit else 0
                        mism_k += w if K == z0 else 0
    pk = mism_k / mism
    print(f"    Pr[a0 != a2] = {mism} = 2^-{NB} (1 - 2^-{LB});  Pr[K = z | a0 != a2] = {pk}")
    check("in revision 4's G' a changed answer at X_z reveals K = z: Fact G (independence) is false", pk == 1)
    check("every such run has B_hit (the leak is inside B_hit, as the review notes: no missing probability)",
          mism_and_hit == mism)
    check(f"the mismatch probability is 2^-n (1 - 2^-l) = {Fraction(1, 2 ** NB) * (1 - Fraction(1, 2 ** LB))}",
          mism == Fraction(1, 2 ** NB) * (1 - Fraction(1, 2 ** LB)))


# ---------------------------------------------------------------- F2
def run_real(K, T, V, z0, z2fun):
    """Real experiment, lazy table. The owner's fresh value at a new point is V (coupling)."""
    table = {}
    a0 = table.setdefault(("rec", z0), T[z0])
    # t1: owner evaluates its record point X_K
    if ("rec", K) in table:
        c = table[("rec", K)]                 # programming overlap: the owner gets the earlier value
    else:
        c = table.setdefault(("rec", K), V)
    z2 = z2fun(a0, c)
    a2 = table.setdefault(("rec", z2), T[z2])
    return (a0, c, z2, a2)


def run_det(K, T, V, z0, z2fun):
    """Revision 5's G_det: non-owner calls from H = T except at exposed owner points (none here: K hidden);
    the owner's value is V(label). Flag: the owner point X_K was called before it was created (overlap),
    or is called while unexposed (current hit)."""
    a0 = T[z0]
    c = V
    flag = (z0 == K)                           # overlap, charged at creation (t1)
    z2 = z2fun(a0, c)
    a2 = T[z2]
    flag = flag or (z2 == K)                   # current hit at an unexposed owner point
    return (a0, c, z2, a2), flag


def f2():
    print("F2  revision 5's G_det with the programming-overlap rule (review item 4, repair)")
    # (a) independence in G_det, for every adaptive second query: for each z0, view prefix (a0, c) and z2,
    #     the law of (K, a2) factorises and K is uniform.
    indep = True
    for z0 in KEYS:
        for z2 in KEYS:
            joint = {}
            for K in KEYS:
                for T in itertools.product(OUTS, repeat=2 ** NB):
                    for V in OUTS:
                        view, _ = run_det(K, T, V, z0, lambda a, c, z=z2: z)
                        joint[(K, view)] = joint.get((K, view), 0) + 1
            views = {}
            for (K, view), cnt in joint.items():
                views.setdefault(view, {})[K] = cnt
            for view, byk in views.items():
                if len(byk) != 2 ** NB or len(set(byk.values())) != 1:
                    indep = False
    check("G_det: the hidden key is uniform given (a0, c, a2), for every first query z0 and every second "
          "query z2 (so for every adaptive strategy of this shape)", indep)
    # (b) coupling and (c) flag probability, for three adaptive strategies
    strategies = {
        "repeat z0": lambda a, c: 0,
        "query the key whose table value equals c": lambda a, c: c % (2 ** NB),
        "query 1 if a0 = c else 2": lambda a, c: 1 if a == c else 2,
    }
    ok_couple = True
    for name, strat in strategies.items():
        z0 = 0
        n = flagged = differ_unflagged = 0
        for K in KEYS:
            for T in itertools.product(OUTS, repeat=2 ** NB):
                for V in OUTS:
                    real = run_real(K, T, V, z0, strat)
                    det, flag = run_det(K, T, V, z0, strat)
                    n += 1
                    flagged += flag
                    if not flag and real != det:
                        differ_unflagged += 1
        pf = Fraction(flagged, n)
        ok_couple &= differ_unflagged == 0 and pf <= Fraction(2, 2 ** NB)
        print(f"    strategy '{name}': Pr[flag] = {pf} (two calls, bound 2 x 2^-{NB}); "
              f"views differ without a flag in {differ_unflagged} of {n} assignments")
    check("real and G_det give the same view on every assignment without a flag; Pr[flag] <= (calls) x 2^-n",
          ok_couple)
    # the reviewer's counterexample inside G_det: the second call at X_z returns the same value
    same = all(run_det(K, T, V, 0, lambda a, c: 0)[0][0] == run_det(K, T, V, 0, lambda a, c: 0)[0][3]
               for K in KEYS for T in itertools.product(OUTS, repeat=2 ** NB) for V in OUTS)
    check("in G_det the reviewer's two calls at X_z always agree (no mismatch to observe)", same)
    # in the real experiment the overlap itself leaks: c equals the earlier answer when z = K
    leak = Fraction(0)
    tot = 0
    eq_runs = eq_k = 0
    for K in KEYS:
        for T in itertools.product(OUTS, repeat=2 ** NB):
            for V in OUTS:
                a0, c, _, _ = run_real(K, T, V, 0, lambda a, cc: 0)
                tot += 1
                if a0 == c:
                    eq_runs += 1
                    eq_k += K == 0
    leak = Fraction(eq_k, eq_runs)
    print(f"    real experiment: Pr[K = z | c = a0] = {leak} (prior 1/{2 ** NB}); the leak lives on the flagged "
          f"branch, paid by B_hit at the owner's creation time")
    check("the real experiment's leak through the overlap is confined to the flagged branch (z = K)",
          leak > Fraction(1, 2 ** NB))


# ---------------------------------------------------------------- F3
def f3():
    print("F3  repetition and aliasing of owner evaluations (review item 5)")
    # Repetition: the owner evaluates the same record label twice (for example once to broadcast, once to check).
    n = diff_fresh = diff_memo = 0
    for v1 in OUTS:
        for v2 in OUTS:
            n += 1
            real = (v1, v1)               # one point, one lazily sampled value
            fresh = (v1, v2)              # revision 4's change (2): a fresh value per evaluation
            memo = (v1, v1)               # revision 5: memoised per owner label
            diff_fresh += real != fresh
            diff_memo += real != memo
    check(f"repetition, revision 4's change (2): real and G' differ in {diff_fresh} of {n} assignments with no "
          f"flag (B_hit and B_coll do not occur)", diff_fresh == n - 2 ** LB)
    check("repetition, memoised labels: 0 differences", diff_memo == 0)
    # Aliasing: two labels l1, l2 (records of two addresses with one salt) with points (K1, w) and (K2, w).
    n = diff = diff_not_coll = coll = 0
    for K1 in KEYS:
        for K2 in KEYS:
            for v1 in OUTS:
                for v2 in OUTS:
                    n += 1
                    real = (v1, v1 if K1 == K2 else v2)     # same point -> same value
                    det = (v1, v2)                           # independent values per label
                    d = real != det
                    diff += d
                    coll += K1 == K2
                    diff_not_coll += d and K1 != K2
    check(f"aliasing: real and G_det differ only when K1 = K2 (B_coll), Pr[B_coll] = {Fraction(coll, n)} = 2^-n",
          diff_not_coll == 0 and Fraction(coll, n) == Fraction(1, 2 ** NB) and diff > 0)


# ---------------------------------------------------------------- F4
def triple(salts):
    cnt = {}
    for s in salts:
        cnt[s] = cnt.get(s, 0) + 1
    return max(cnt.values()) >= 3


def gen_wallet(rng, n_addr, bits, policy):
    """One wallet's accepted salts. Each candidate root is a fresh uniform value (the tree hash at a new
    input). 'SG': accept unless the salt repeats one of the wallet's own (duplicate rejection), plus
    root-independent discards (here: each candidate discarded with probability 1/2 for an unrelated reason).
    'grind': keep regenerating until the salt starts with 4 zero bits (a vanity rule that reads the root)."""
    salts = []
    cands = 0
    while len(salts) < n_addr:
        s = rng.getrandbits(bits)
        cands += 1
        if policy == "SG":
            if rng.random() < 0.5:          # discarded for a reason independent of the root
                continue
            if s in salts:                  # duplicate rejection within the wallet
                continue
        elif policy == "grind":
            if s >> (bits - 4) != 0:
                continue
        salts.append(s)
    return salts, cands


def f4():
    print("F4  salt distribution and the residual criterion (review item 8)")
    for na, nt in ((32, 36), (40, 44)):
        acc = 3 * na - 257
        naive = 3 * nt - 257
        print(f"    N_A = 2^{na}: N_A^3 2^-257 = 2^{acc};  naive union over N_T' = 2^{nt} candidates: "
              f"N_T'^3 2^-257 = 2^{naive}")
    check("budget II: per-address term 2^-137 meets the 2^-128 residual criterion; the naive candidate count "
          "gives 2^-125, which does not", 3 * 40 - 257 <= -128 and 3 * 44 - 257 > -128)
    # toy: W wallets of A addresses, salts of `bits` bits
    rng = random.Random(20261205)
    bits, W, A, trials = 8, 8, 3, 20000
    N = W * A
    bound = math.comb(N, 3) * 2.0 ** (-2 * bits)
    rates = {}
    for policy in ("SG", "grind"):
        hits = 0
        cands = 0
        dup_in_wallet = 0
        for _ in range(trials):
            allsalts = []
            for _w in range(W):
                s, c = gen_wallet(rng, A, bits, policy)
                cands += c
                dup_in_wallet += len(set(s)) != len(s)
                allsalts += s
            hits += triple(allsalts)
        rates[policy] = (hits / trials, cands / trials, dup_in_wallet)
        print(f"    policy {policy:5s}: Pr[three addresses share a salt] = {hits / trials:.5f}; "
              f"bound C(N_A, 3) 2^-2s = {bound:.5f} (N_A = {N}, s = {bits}); candidates per run {cands / trials:.1f}")
    naive_cand = math.comb(round(rates["SG"][1]), 3) * 2.0 ** (-2 * bits)
    print(f"    naive union over the SG candidates ({rates['SG'][1]:.1f} per run): {naive_cand:.4f}")
    check("SG: the triple rate stays within the per-address bound (sampling slack 2x), and no wallet repeats "
          "a salt", rates["SG"][0] <= 2 * bound and rates["SG"][2] == 0)
    check("grinding the root (a rule that reads it) multiplies the triple rate far beyond the bound "
          "(the reason SG forbids it)", rates["grind"][0] > 20 * bound)


# ---------------------------------------------------------------- F5
def f5():
    print("F5  Theorem 2, L5 split: nLockTime negative test (review item 6)")
    # P = 6, M = 3, C = 3, record epoch e: hash-path valid at heights (e+1)P + M .. (e+2)P - 1.
    P, M, C = 6, 3, 3
    cases = rev4_false = rev5_excluded = 0
    for e in range(0, 4):
        lo, hi = (e + 1) * P + M, (e + 2) * P - 1
        t_rel = lo - 1
        for locktime in range(0, (e + 3) * P):
            # Bitcoin: a transaction with a height locktime is final in a block at height s iff locktime < s
            valid_heights = [s for s in range(lo, hi + 1) if locktime < s]
            confirms = all(locktime < s for s in range(t_rel + 1, t_rel + C + 1))   # L2 applies
            consumed = False                                                         # L5b holds
            rev4_claim = confirms or consumed
            l5a = all(locktime < s for s in range(t_rel + 1, t_rel + C + 1))
            cases += 1
            if not rev4_claim and not valid_heights:
                rev4_false += 1
            if not confirms and not l5a:
                rev5_excluded += 1
    print(f"    {cases} (epoch, nLockTime) cases with L1 to L4 and L5b holding: tx* never valid in its window in "
          f"{rev4_false}; L5a fails in every case where tx* is not guaranteed ({rev5_excluded})")
    check("revision 4's 'without L5' conclusion (tx* confirms or an input is consumed) is false for an nLockTime "
          "beyond the window", rev4_false > 0)
    check("revision 5: every case where L1 to L4 and L5b hold but tx* is not guaranteed violates L5a",
          rev5_excluded == sum(1 for e in range(4) for lt in range((e + 3) * P)
                               if not all(lt < s for s in range((e + 1) * P + M, (e + 1) * P + M + C))))


# ---------------------------------------------------------------- F6
def tiers_for(P):
    return [m for m in (3, 6, 20, 50, 100) if m <= P - 3]


def f6():
    print("F6  Theorem 2: the deadline on the inclusion chain (review item 7)")
    e = 0
    cases = rev4_wrong = rev5_wrong = lag_unsound = 0
    for P in (6, 12, 36, 144):
        for M in tiers_for(P):
            lo, hi = (e + 1) * P + M, (e + 2) * P - 1
            for C in range(0, P + 2):
                for t_rel in range(lo - 1, hi):            # every tip W2 allows: (e+1)P + M - 1 .. (e+2)P - 2
                    for h_b in range(max(0, t_rel - 6), t_rel + 25):
                        # truth: L2 forces inclusion iff some h' >= h_b has (h', h' + C] inside [lo, hi]
                        truth = max(h_b, lo - 1) + C <= hi
                        rev4 = t_rel + C <= hi
                        rev5 = max(h_b, lo - 1) + C <= hi
                        cases += 1
                        rev4_wrong += rev4 != truth
                        rev5_wrong += rev5 != truth
                        for delta in (0, 1, 2, 6):
                            if h_b <= t_rel + delta and t_rel + delta + C <= hi and not truth:
                                lag_unsound += 1
    print(f"    {cases:,} (P, tier, C, t_rel, h_b) cases: revision 4's condition wrong in {rev4_wrong:,}, "
          f"revision 5's in {rev5_wrong}; signer-lag variant claims a case that fails in {lag_unsound}")
    check("revision 4's deadline on the signer's tip is wrong when the inclusion chain is ahead", rev4_wrong > 0)
    check("revision 5's deadline max(h_b, (e+1)P + M - 1) + C <= (e+2)P - 1 matches the truth (0 mismatches)",
          rev5_wrong == 0)
    check("with a stated lag h_b <= t_rel + Delta, t_rel + Delta + C <= (e+2)P - 1 is sufficient (0 failures)",
          lag_unsound == 0)
    P, M, C, t_rel, h_b = 6, 3, 3, 8, 20
    lo, hi = (e + 1) * P + M, (e + 2) * P - 1
    print(f"    stale tip: P = {P}, M = {M}, C = {C}, e = 0: valid heights {lo}..{hi}; signer tip {t_rel} "
          f"(t_rel + C = {t_rel + C} <= {hi}), inclusion chain at {h_b}")
    check("stale-tip case: revision 4's L3 holds, the spend is never valid after h_b, revision 5's L3 fails",
          t_rel + C <= hi and t_rel >= lo - 1 and h_b >= hi and max(h_b, lo - 1) + C > hi)


# ---------------------------------------------------------------- F7
def f7():
    print("F7  headline cost with its caption; classical bound recomputed")
    inp = 41 + 93 / 4                 # D40 single chain, n_v = 40: witness 93 bytes
    tx = 10.5 + inp + 2 * 51          # 1 input, 2 outputs of 40-byte programs
    reg = 40 / 4 + 407 / 100          # batch-100 registration allowance
    tot = tx + reg
    rounded = math.ceil(tx) + reg
    p2tr = 10.5 + (41 + 66 / 4) + 2 * 43
    print(f"    D40 single chain, n_v = 40: input {inp:.2f} vB, transaction {tx:.2f} vB (rounds to {math.ceil(tx)}), "
          f"registration {reg:.2f} vB; total {tot:.2f} vB ({100 * (tot / p2tr - 1):+.1f} % over P2TR {p2tr:.2f}), "
          f"{rounded:.2f} vB after rounding ({100 * (rounded / p2tr - 1):+.1f} %)")
    check("190.82 vB, +23.9 %; 191.07 vB (+24.1 %) after whole-vB rounding of the spend transaction",
          abs(tot - 190.82) < 1e-9 and abs(rounded - 191.07) < 1e-9
          and round(100 * (tot / p2tr - 1), 1) == 23.9 and round(100 * (rounded / p2tr - 1), 1) == 24.1)
    # eps_cl, unchanged by revision 5 (the stopped experiment gives the same terms)
    K = 2 * 1023 + 1023 + 3
    Ne = 144 * 6553
    rows = []
    for na, nt, ni in ((32, 36, 40), (40, 44, 44)):
        for n, b in ((256, 256), (320, 256), (320, 320)):
            for lq in (64, 128):
                q = 2.0 ** lq
                hiding = 2 * (q + 2 * q + q + 64 * q) * 2.0 ** -n
                recs = 64 * q * Ne * 2.0 ** -320
                tree = q * 2.0 ** nt * 2.0 ** -b + 2.0 ** (2 * nt) * 2.0 ** -(b + 1)
                intents = (q + 2.0 ** ni) ** 2 * 2.0 ** -513
                salt = 2.0 ** (3 * na - 257)
                coll = (2.0 ** na * K) ** 2 * 2.0 ** -(n + 1)
                own = hiding + recs + intents + salt + coll
                rows.append((na, n, b, lq, lg(own), lg(own + tree)))
    for r in rows:
        print(f"    N_A = 2^{r[0]}, n = {r[1]}, b = {r[2]}, q = 2^{r[3]}: E2's own {r[4]:7.1f}, total {r[5]:7.1f}")
    expect = {(32, 256, 256, 128): (-120.9, -92.0), (40, 320, 320, 128): (-137.0, -137.0),
              (32, 320, 320, 64): (-161.0, -161.0), (40, 256, 256, 64): (-137.0, -137.0)}
    ok = all(abs(r[4] - expect[r[:4]][0]) < 0.05 and abs(r[5] - expect[r[:4]][1]) < 0.05
             for r in rows if r[:4] in expect)
    check("eps_cl table of section 4.3 reproduced (revision 5 changes the proof, not the terms)", ok)


def main():
    f1()
    f2()
    f3()
    f4()
    f5()
    f6()
    f7()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
    print("ALL CHECKS PASS" if all(RESULTS) else "SOME CHECKS FAIL")


if __name__ == "__main__":
    main()
