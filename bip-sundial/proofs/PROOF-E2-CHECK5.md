# Fifth check of the E2 notes (round-8 corrections and the end-to-end note)

Checked: `PROOF-E2.md` revision 7, `PROOF-E2-QROM.md` revision 5, `PROOF-E2-E2E.md` revision 1, against the work
order `REVIEW-R8.md`. Written 2026-12-05 by an AI agent acting as a hostile checker. **No human has reviewed these
notes or this check.** Own script: `proof_e2_check5.py` (`python3 -I`, standard library, written from scratch; 34 of
34 checks pass; output `proof_e2_check5.out`, byte-identical on a second run).

Categories: **error** (a statement is false), **gap** (a step or term is missing), **unclear** (correct but misleading
or out of sync), **ok** (checked, nothing found). Each finding gives a fix.

## Reruns

Every existing `proof_e2_*.py` was rerun with `python3 -I`. All exit 0 and pass (bounds, check 5/5, check3 12/12,
check4 22/22, e2e 25/25, lemmas 11/11, qrom 13/13, qrom3 26/26, r3, r4 14/14, r5 21/21, r6 18/18, r7 27/27, sim
34/34). Every saved output is byte-identical except `proof_e2_r6.out`, whose single differing line is Y5's printed
line count (now `PROOF-E2.md` 1,820 and `PROOF-E2-QROM.md` 1,008 body lines, against 1,626 and 906 when saved). That
matches both authors' explanation; no check result changed. `proof_e2_sim.out` (34/34, with S13) reproduces byte for
byte; the revision 6 output is kept as `proof_e2_sim_r6.out`.

## A. The round-8 local corrections

1. **ok: item 1, AC key point (QROM 9.3).** The three-way split (f equals an exposed f_i; f hidden with g equal to an
   exposed g; neither) is exhaustive on Good', because each value equals at most one coordinate. The omitted case is
   real: after a release at i_0, every i < i_0 has f_i hidden and g_{q(i,0)} exposed. The figures follow: 1/N for each
   of the first two cases, L/N^2 for the third, so m(1 + L/N)/N per point, and the coarse m L/N. Both are far below
   64 m L/N (2^-319 and 2^-309 against 2^-303), so eps_S' is unchanged. My own exhaustive toy (C1: four toys, N = 9
   or 10, L = 2 or 3, with and without a release) finds every point within both bounds in conditional form. The
   omitted case has positive mass in each toy with a release. *Fix:* none.

2. **ok, with one unclear phrase: item 2, Lemma L restricted (QROM 3).** The statement now names the public
   transcript and the adversary-accessible registers, and it traces out V, H, R, W, owner memory and simulator
   randomness. The factorisation sum_tau p(tau)|tau><tau| (x) Unif(A(tau)) (x) rho_A(tau) is exactly what Corollary P
   uses. The lazy-run proof is sound for those laws: the terminal slot (X_o, r(X_o)) is never read before the last key
   of X_o is exposed, even in superposition, since s_tau(X_o) < r(X_o) until then. Line 394 still says the G-run and
   the lazy run have "the same joint law of transcript and state". *Fix:* write "of the public transcript and the
   adversary-accessible registers", as the following paragraph does.

3. **ok: item 3, causal salt stop (main 4.1, 4.2).** I tried three attacks and none broke it.
   - **Adaptive salt choice.** The adversary picks sigma after seeing the public salts. The number of leading
     addresses is at most 2 for every sigma, deterministically, so the sum over alpha of
     Pr[match and alpha leads sigma] stays at most 2 · 2^-n.
   - **Overlap charges raised after T_salt.** These are not counted, and they do not need to be, because B_salt has
     already stopped the run (Pr_det[Flag] <= B_salt + B_coll + charges before T_salt).
   - **B_out, which is not a flag.** On an unflagged run T_salt is infinite, so "before T_salt" loses nothing.

   Leadership is decided at acceptance, before the address's chain values exist, so nothing is conditioned on the
   future. *Fix:* none.

4. **ok: item 4 (W10 wording).** *Fix:* none.

5. **gap: item 5, premise R is stronger than the salt bound needs, and half of it is never charged.** R has two
   clauses: (a) no two candidates of any wallets have equal root inputs; (b) no non-owner party evaluated the input
   first. Clause (b) appears in no bound. `PROOF-E2-E2E.md` 3.4 bounds it at N_T' 2^-256 per classical call. That
   meets the per-query criterion (2^-212 per call), but as a term q_T N_T' 2^-256 it would be **2^-84 at q = 2^128**
   (budget II). That is far above everything else in eps_cl, whose total there is 2^-137 (C4). Clause (b) is not
   needed. H's values at distinct owner-chosen points are i.i.d. uniform whoever queries them, and W9's acceptance
   reads only the wallet's own salts. So the triple bound holds if the conditioning is on the owner-side history
   (earlier salts and the wallet's coins) rather than the adversary's view.
   *Fix:* reduce R to clause (a), with candidate root inputs chosen without reading H at them. Restate the
   conditional law on the owner-side history. Otherwise add q_T N_T' 2^-256 to eps_cl and say it dominates at 2^128.

6. **ok: item 6, "eligible until first inclusion" (main 6).** I checked the edge cases.
   - An early confirmation makes tx* eligible by definition, and the conclusion of L2 is then trivial.
   - tx* cannot confirm at or below h*, because V4 forbids heights below (e + 1) P + M.
   - The proof's per-height argument uses exactly L5a(i), L5b and V4.

   *Fix:* none.

7. **ok: item 7, L5a(i) funding in `C_inf` at or below h* (main 6).** The shallow-fork counterexample is credited and
   runs as S13 with the real validator, and the control confirms. It is consistent: the fork starts at 24, above
   (e + 1) P - 1 = 23, so there is no Fork_alpha. *Fix:* none.

8. **ok: item 8, the intent constant (QROM 5.2).** I extracted the text of arXiv 1312.1027 myself.
   - Theorem 3.1 is C(q + 1)^3 / N.
   - Section 3.1 (M = N) gives C'(q + 2)^3 / N "using two extra queries to check".
   - Section 3.3 (M = 2^l N) ends with "epsilon < 24 C'(q + 1)^3 / N".
   - Section 3.4 rounds M/N up to a power of two.

   So 632(q + 1)^3 is the correct large-domain form, and the decision not to adopt 27(q + 2)^3 is right. I could not
   open ECCC TR12-140. The value C' = 8 pi^2 / 3, from Theorem 7.3 with d = 2q, is taken from the authors (the 2015
   paper leaves C' unspecified). Stale: QROM section 6 (line 623) still expands "(Q + N_I + 2)^3". *Fix:* change it to
   (Q + N_I + 1)^3. Confirming C' against TR12-140 is owed.

9. **ok: items 9, 10 and 11.** The tree "matches" claim is gone and the generic vulnerability is kept. The 7.2
   variant keeps B_pref (Z7). Both main-note seed sentences now carry the reviewer's wording. The public status line
   says "under review" and does not say "AI-reviewed". *Fix:* none.

10. **ok: Theorem 2 additions.** W + C <= P - M follows algebraically from the observable rule at the earliest
    release, and I recomputed the table (P = 6: 2, 1, 0, none; P = 12, M = 3: 8, 7, 6, 3; P = 12, M = 6: 5, 4, 3, 0).
    The "no assumption-free observable deadline" proof is valid in the model, which allows arbitrary withheld hash
    power. Its execution satisfies L1, L2 (vacuously), L4, L5a and L5b but not L3, which is exactly what it claims.
    *Fix:* none.

## B. `PROOF-E2-E2E.md`

11. **gap: Lemma W assumes roots independent of the oracle, but 2.1 generates R with the oracle.**
    R = SH("QW1/root", e_1 || e_2 || ...) is a random-oracle output. In the G-run, the point ("QW1/root", e) lies
    outside S, so G = H there. An adversary that guesses the entropy input e then learns R directly. Steps 3 and 4
    ("the view does not depend on the roots") therefore fail for the specification as written. They hold only for
    roots sampled outside the oracle.
    *Fix:* add the wallets' QW1/root inputs to S. P_guess then gains N_W 2^-k_in, where k_in is the min-entropy of the
    concatenated sources. A_ent must require k_in >= 320. Alternatively, specify the extractor as a separate,
    unqueried function. Either way, write which.

12. **ok, check still owed: Lemma W's reading of Ambainis, Hamburg and Unruh 2019, Theorem 3.** My recollection
    agrees with both features the note uses.
    - The square-root form holds for arbitrary joint (S, G, H, z) and non-unitary A.
    - The paper says the same result holds with B^G in place of B^H in P_guess.
    - With parallel queries the factor is the query depth and T is the whole measured set, so counting a batch of k
      as k calls is conservative.

    I could not fetch the paper (ePrint answered 403), so this is not a verification. Steps 0 to 5 are otherwise
    sound under K1 to K4: honest Der points are distinct after step 0, and H on them is independent of G.
    My script reproduces the numbers: -24.1256 / -16.1265, the criterion s >= 258 + log2 N_W, and s = 256 failing
    with or without a tweak (C3). *Fix:* quote Theorem 3 from the PDF in the note.

13. **unclear: E2E 3.3's classical sentence.** "eps_cl + q N_W 2^-s + N_W^2 2^-(s+1), which is 2^-152.0" gives the
    seed terms only. The classical total at q = 2^128, s = 320, budget II is 2^-137.00, set by the salt constant, with
    the tree term at 2^-148 (C4). *Fix:* "whose seed terms are 2^-152.0; the total is 2^-137.0".

14. **error: E2E 5.1 and its summary overstate the ledger negative.** 5.1 says "no bound below 2^-128 exists at E2's
    wait tiers under any honest-majority analysis with a non-trivial attacker". The note's own E8 table gives 2^-191.6
    at M_T = 100 against a 10 % attacker, and Nakamoto's estimate falls below 2^-128 from M_T = 67 at 10 % (203 at
    25 %; C8). *Fix:* "in Nakamoto's estimate, no tier below M_T = 67 reaches 2^-128 against a 10 % attacker, and no
    tier up to 100 does against 25 %". Keep Fork as an assumption, because the estimate ignores delay and selfish
    mining and is not a bound. Also add a 10 % assertion to E8, which tests only 25 %.

15. **gap (it strengthens the claim): F1's "not met" should rest on the attack, not on an upper bound reaching one.**
    An upper bound above one proves nothing by itself. The exact Grover success sin^2((2Q + 1) theta) against rho
    already exceeds Q 2^-128 from Q = 2^126.19 for one exposed key, from 2^94.06 for 2^32 keys and from 2^86.06 for
    2^40 keys (C5). So the failure starts much earlier than the "reaches one at 2^110.5" column suggests. The FIPS 204
    description is correct: Algorithm 1 draws a 32-byte xi, Algorithm 6 computes (rho, rho', K) = H(xi || k || l, 128)
    over a 34-byte input, and rho is in the public key. *Fix:* add a column "attack breaks the criterion from".

16. **gap: F3's security sketch omits a hiding term, and FB2 can break one-time use.** The chain values between a
    secret start and a signed position are hidden owner points, like E2's own. An O2H term of the form
    2Q sqrt(k 2^-320) belongs beside the three search terms. With k = 1 it moves 2^-59.42 to about 2^-58.43 (C6), so
    the verdict is unchanged, but the constant 24 is not an upper bound as written. The restore-state problem (FB2)
    remains open and can break one-time use.
    *Fix:* write the hiding term into the sketch, and keep "sketch". Make FB2's conservative restart (o = 3 unless
    ruled out) mandatory, and say that with h = 2 one restore leaves at most one key.

17. **ok: F3 parameters and cost.** I reproduced every figure.
    - 83 chains (len1 80, len2 3), a 3,401-byte signature and 86-byte chain inputs.
    - 921.00 vB per input and 1,033.50 vB per payment (h = 0: 900.75 / 1,013.25; w = 256: 511.00 / 623.50).
    - The exact worst-case chain-step count is 1,230, below the 1,245 the script assumes, so "<= 1,276 Keccak-f" is
      a safe overcount (C6).

    F2's crossovers (2^142.5 / 2^138.5) are right, but F2 keeps a 32-byte secret K, which K2 forbids. The note says
    so, but not in K2's terms. *Fix:* state that F2 is an exception to K2.

18. **unclear: the notes are out of sync, because they were written in parallel.**
    - E2E 1 says the main notes are "revision 6 / revision 4".
    - E2E 6 lists "the eleven local corrections" as remaining work.
    - Main 3, 4.2 item 1 and the status table still call R's discharge pending, while E2E 3.4 claims it.
    - W6 (main 1.6, Theorem 1's exclusions, the QROM exclusions) still says 256 bits, though E2E shows 256 bits fails
      the composed criterion and introduces W6'.

    *Fix:* one synchronisation pass. Replace W6 by W6' (320-bit QW1 roots) for the end-to-end statement, keep
    "seed guessing excluded" for the theorems' own terms, and update the cross-references and status rows.

19. **ok: backup and framing.** The bit budgets are right (352 = 32 x 11, 484 = 44 x 11), the bech32m form has 75
    characters, and the derivation inputs are 68 to 82 bytes in one block, none of them 34 bytes (C9). The statuses
    in E2E 6 are honest: Lemma W proved in draft and unchecked; F3 a sketch; the ledger and content binding
    assumptions; end to end "not established". *Fix:* none.

## Verdict

- **Round-8 corrections.** Ten of the eleven are made correctly. Item 5 is made, but premise R carries an uncharged
  clause that should be dropped or charged (finding 5).
- **Theorem-level figures.** Every figure reproduces independently.
- **E2E.** One error (finding 14, the ledger sentence), two substantive gaps (finding 11, the root generated through
  the oracle; finding 16, the hiding term missing from the F3 sketch) and several unclear points.
- **Not established.** End-to-end 128-bit security is still not established, as the notes say.
- **Review.** No human has reviewed any of it.
