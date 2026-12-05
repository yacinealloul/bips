# External review of PROOF-E2.md rev 4 + PROOF-E2-QROM.md rev 2 (round 7, 2026-12-05)

Summary of an external reviewer's report, kept close to its wording. Verdict: "No: these revisions are not yet
correct proof drafts establishing the stated 128-bit claim for D40 with n_v = 40. The rejection is based on specific
mathematical and specification defects, principally the false exact-independence claims. It is not based merely on
the absence of human review." No efficient theft attack found on the revised protocol. "The revised protocol remains
a credible research candidate. The new counter mask, owner-record withdrawal treatment, format correction, and release
deadline are substantial improvements. The candidate-collision repair appears numerically affordable at 320 bits, and
the cost calculation survives this review."

## What the reviewer accepts

- Counter mask: fixes the round-6 mechanism. No collision-free counterexample from hidden-set hits, shared owner keys,
  partial group disclosure, overlapping owner commitments, or later verification against the owner's H_c commitment.
  Honest commitment c = H_c(X_o) = W_c(X_o, r(X_o)): terminal slot unread under W1; identical owner inputs share the
  cached value.
- Lemma A / A' (setup programming, pre-sampling every candidate key under AC) reasonable in principle.
- Lemma H accepted under its hypotheses (read-only setup/exposure registers, input-controlled projectors, common
  inter-query circuits; Minkowski averaging sound). It cannot supply a missing independence argument.
- Lemma S' : no collision-free counterexample; Zhandry 2012 Thm 7.2 degree-2q gives the 8 lambda q^2 bound.
- One-call phase construction valid (XOR u0, Hadamards, one Boolean call for the phase b(x)<k, u0 xor u1>, undo).
- Lemma D credible under explicit disjointness: candidate-leaf input sets disjoint across addresses; no owner
  evaluation reads C6 candidate slots before creation; creation choices do not read hidden values; slots masked until
  creation; leaf/branch domains separated. Needs the collision-aware formulation.
- Constant 216 is supportable: Zhandry 2012 Thm 7.3 gives pi^2 (2q)^3 / 3 < 27 q^3; the 2015 collision reduction adds
  two verification queries -> C (q+2)^3 / N. Add the derivation and references.
- Release deadline t_rel + C <= (e+2)P - 1 with t_rel >= (e+1)P + M - 1, M = max_k M_k; earliest release gives
  C <= P - M. No-Fork at every relevant release at each member address is the right repair.
- Protocol cases: no further bypass from copied records, boundary races, re-registration, any-authentic-record rule.
- Format O correct as an ordinary P2MR leaf. D40 fits BIP-141's 2-40-byte envelope (unused witness version), needs a
  full consensus spec and activation. Byte counts confirmed: W_O,dual 206, W_O,single 126, W_D40,dual 133,
  W_D40,single 93; D40 single spend input 64.25 vB; batch-100 registration 40/4 + 407/100 = 14.07 vB;
  1-in/2-out D40 = 64.25 + 2*51 + 10.5 + 14.07 = 190.82 vB (actual tx rounds 176.75 -> 177, so 191.07).

## Remaining errors and fixes (reviewer's table)

1. **Blocking, SP Lemma L:** claims unconditional iid independence on collision histories. Example: two addresses
   with the same permitted salt and chain position, f^A_{L-1} = x exposed, f^B_{L-1} = z hidden; query
   Step_f(x, sigma, L-1): answer F_A if z != x, mask-table value if z = x, so an answer != F_A reveals z = x. Already
   inside SP's B_coll (no missing probability), but the lemma as stated is false. Fix: prove conditional
   exchangeability on a defined Good event (owner-value table injective), sampling without replacement, and apply a
   Good-projected hybrid: p_Good = (N)_Z / N^Z <= (N-Z+1)/N, mu_k^Good <= 64m p_Good/(N-Z+1) <= 64m/N (same for the
   64mL AC term; two-coordinate leaf term with 1/((N-Z+2)(N-Z+1))). Define the simulator on bad branches too.
2. **Blocking, AC Lemma L':** counterexample. One address, single chain, Lambda = 1, origin e0 >= 1, index i = L-2,
   e' = e0 + L - 2. a = U(alpha, e', L-2) is the chosen key, b = U(alpha, e', L-1) an unchosen candidate masked from
   setup. Owner publishes c = H_c(X_a) while a hidden; then releases index L-2, exposing g_{L-1} (candidates with index
   <= L-2), while b's identity needs g_L and stays hidden. Adversary computes a, rebuilds X_a, queries the masked
   record oracle: if b != a, G_c(X_a) = c; if b = a, the member field also holds b's hidden identity, s < r, answer
   W(X_a, s), independent of c. So G_c(X_a) != c implies b = a (probability ~2^-n on non-colliding branches); the
   posterior of b is concentrated at a. AC's B_coll (section 9.2) covers t_alpha and chain values only, not equality
   between candidate outputs U(alpha, e', i). Two-chain version also works after a suitable earlier release. Refutes
   the exact lemma, not necessarily the final inequality (64mL 2^-n has slack). Fix: include all candidate outputs in
   the Good (injective) table. Collision count J <= N_A 2^24 L + N_A K; budget II J < 2^74, Pr <= J^2 / 2^321
   < 2^-173 (budget I < 2^-189).
3. **Definition error:** under AC the counters count candidate identities, so r(x), s(x) can exceed 64 (crude max
   64mL). Define all branches, expand the range, or exclude aliases through the repaired experiment.
4. **Blocking, classical Fact G (main section 4.1):** two-query counterexample. Query a candidate record input X_z
   before the owner creates its record; owner creates X_K (K hidden); query X_z again: same H_c value if z != K,
   fresh separate-table value if z = K, so a mismatch (prob 2^-n (1 - 2^-320)) reveals K = z. If instead the earlier
   call is masked because the point will become an owner input, a causal construction is owed. Fix: write the actual
   chronological first-bad / stopped experiment with its programming-overlap rule and re-derive the event bounds;
   drop unconditional Fact G. Also QROM section 8 discards classical runs after B_pre but main 4.1 does not define it.
5. **Coupling:** main 4.1 change (2) gives every owner evaluation a fresh value even on repeats. Memoize identical
   points; distinguish repetition from accidental aliasing.
6. **Liveness:** the "without L5" corollary is false: L5 also carries non-conflict validity (e.g. an nLockTime that
   is invalid throughout the window: L1-L4 hold, nothing confirms, no input consumed). Split L5a (non-conflict
   validity and inclusion-fee premises throughout) and L5b (no input consumed); the alternative conclusion drops only
   L5b. For a group, invoke the common global bad-event union (no factor of group size).
7. **Model clarification:** L3 uses the signer's checked-view tip, L2's broadcast tip is ambiguous. P=6, M=3, C=3,
   e=0: signer at tip 8 meets the local deadline while the network is at 20. Require h_broadcast + C <= (e+2)P - 1 on
   the inclusion chain, or with a proved signer lag Delta: t_rel + Delta + C <= (e+2)P - 1.
8. **Salt distribution:** Pr[B_salt] <= N_A^3 2^-257 assumes accepted salts are uniform; owner tree generation may
   choose/regenerate/discard candidates. Replacing N_A by N_T' = 2^44 gives 2^-125, which fails the residual
   criterion. Fix: specify the generation policy (with duplicate rejection), or assume global uniqueness explicitly,
   or bound over candidates, or adopt the whole-B salt.
9. **Small lemma mismatch:** S1' requires w(x) < t(x); AC withdraws the chosen leaf at creation = opening. Allow
   w <= t with withdrawal first at equality.
10. **Claim correction:** the low-cost single-chain headline inherits two-chain numbers. Reviewer's recomputation
    (D40, n_v 40, crossover log2 Q / log2 bound at Q = 2^128): SP I 140.4993 / -24.9986; SP II 136.5000 / -17.0000;
    AC two chains I 140.4980 / -24.9959, II 136.4999 / -16.9998; AC single chain I 140.2646 / -24.5292,
    II 136.2652 / -16.5303. Label all figures "crossovers of the displayed upper bound" (64 N_e and N_T' unions are not
    realizable target sets; N_T' includes discarded candidates). Define the per-query criterion over 1 <= Q <= 2^128
    and check B(Q)/Q.

## Suggested design simplification (needs a new proof)

Use the whole-B salt and put an explicit relative index i = e - e0 in both the key-derivation input and each implicit
record-member tweak (no witness bytes). Outside B-root collisions, (B, e, i) names one candidate identity, so equal
candidate outputs at different indices cannot alias and the factor L in the key/record membership argument can
disappear.

## Headline wording

"D40, n_v 40, single chain, +23.9 %" is a correct modeled weight comparison if the caption says: 1 input, 2 D40
outputs, batch-100 registration, no fee ladder, 407 vB carrier, delayed path without retries or fallback. Not yet a
"full 128-bit option" headline. Weight comparison is not a guarantee of the same fee percentage (different fee rates).

## Reviewer's public status

"E2 models delayed, signature-free payments at about 191 vB with batch-100 registration, but its classical and
quantum security proofs remain under revision, and end-to-end 128-bit post-quantum security is not yet established."
