# Internal check 11 (hostile) of PROOF-E2.md rev 15, PROOF-E2-QROM.md rev 13, PROOF-E2-E2E.md rev 9

Date 2026-12-05. Written by an internal checking agent, not by a human. Scope: the answers to external review round 14
(`REVIEW-R14.md`, read in full, with `REVIEW-R13.md` for context). The notes were not edited. Statuses below use
"proved in draft" or "open"; nothing here is a human review.

Independent script: `proof_e2_check11.py` (standard library only), run with `python3 -I -B`; output
`proof_e2_check11.out`, **byte-identical on a second run** (SHA-256 f959ef4b...c15918), **8 of 8 checks pass**. Its
toys were written without the authors' toy code and use different models: two releases over one header view
(tau = 1 and 2), four publication times (0, 1, 2, never), a non-strict variant of the creation body, a masked pass with
arbitrary verdicts, a separate common-weight toy and a separate salt toy. The authors' `proof_e2_r15.py` and
`proof_e2_e2e9.py` were also re-run twice each: both print their saved outputs byte for byte (7 of 7 each).

## Verdict

No break. The round-14 repair (release-frozen P, internal event Fork_P, frozen truncated targets T_P(X), Lemma FP, the
restated theorems) holds on every check below, and so do the extraction, the common-weight argument, the salt
coupling, the content-binding integer and every figure. One gap of scope (Theorem 2 was not carried over), one
definitional point that Lemma FP needs, and stale or contradictory wording in all three notes. Main theorem in the
Fork_P form: **proved in draft**, now checked once internally. End to end: still **open** (NO-GO stands).

## Findings

**1. Gap: Theorem 2 still uses Theorem 1 in the semantic form, with no LP.** `PROOF-E2.md` 6, "Conclusion without
L5b" (line 2457) and its proof (line 2501): "Theorem 1 in its per-address form (no Fork_alpha, given by L4) says the
consuming transaction is not BAD outside the events of 4.2 and a forgery", with probability at most eps_cl + Adv_fb.
Since revision 15 the per-address inclusion is proved for not Fork_P,alpha (section 4, the parenthesis after "Per
address"); it reaches not Fork_alpha only on LP0 (Lemma FP). L4 gives not Fork_alpha, not not Fork_P,alpha. So
Theorem 2's probabilistic conclusion needs LP0 as well, which it does not state, and revision 15 did not edit
section 6. In revision 14 the blanket sentence at the end of 2.2 (line 1211: section 0, 6 and 7 statements "also
assume premise TD, or TV with CB, on every execution") covered it; that sentence was not updated either and now
contradicts revision 15's "no ledger premise" reading. Fix: "except on not LP0, with probability at most
eps_cl + Adv_fb", i.e. Pr[an unauthorised consumption of an owner coin at a member address and LP0] <= eps_cl + Adv_fb
under L1 to L5a and L4; update line 1211 to the Fork_P / LP form. No figure changes.

**2. Unclear (definition Lemma FP needs): "published before tau" in body* is not said to be strict.** 2.2 (line 843)
defines body*(h) as the first valid block "published before tau"; P_rho, TD, TV and AV are read strictly before
tau_rho (Lemma FP, line 1150, says so for TD, TV and AV only). Lemma FP is false if body* is read "at or before tau":
K4 finds 14,992 LP0 pairs where Fork_P differs from the non-strict Fork (example: at h1 the only candidate published
before tau_1 is judged invalid before tau_1, so TD(b) gives a placeholder, while a valid candidate published at exactly
tau_1 would be the non-strict body*). On LP (with AV) the difference is 0 in the toy, but the charge
Pr[BAD] <= B(Q) + Pr[Fork or not LP0] uses LP0. Fix: one word, "strictly before tau", in the definition of V(tau),
body* and Fork (and F1's "created after tau" is then its complement).

**3. Error (contradiction inside QROM): 5.2 (c) keeps "so this item, and Theorems 1-Q and 1-Q', are conditional on
TD"** (line 687). The revision-13 insertion says the old text "is kept; it is what T_P(X) equals on real traces in
LP0", but this sentence is a claim about the theorems, and section 0 now states them with no ledger premise. Delete
or mark it as revision 12's statement.

**4. Error (stale status across notes).** (a) `PROOF-E2.md` says `PROOF-E2-E2E.md` "(revision 8) is not edited by this
revision; its displays still print the semantic Fork" (line 56, the 2.2 "Scope of the restatement" paragraph, the
open list of section 12, 14.16); E2E revision 9 now exists and restates them. (b) `PROOF-E2-QROM.md` header (line 102)
and section 28 (line 1909) say the 9.7 recovery edits "are not made by this revision", but 9.7 now contains the
common-weight text, inserted by the E2E revision-9 pass without a QROM revision bump or a saved copy of QROM
revision 13 as it stood before that edit. E2E section 22 discloses this; QROM itself does not. Bump QROM to 13b or
14 and update its header and section 28; update the four places in the main note.

**5. Nit: residual semantic Fork / T* wording in the main note** (the blanket "Scope of the restatement" sentence covers
the meaning, but a reader cannot tell): 4.2 item 6 "T*(X) is fixed before it" (line 1970); the 4.3 remark on a false
claimed inclusion, "the bound eps_cl + Adv_fb on BAD and not Fork stands" and "if they disagree, that is Fork", with
body*(h_r) (lines 2058-2061; should be Fork_P and P_{rho}(h_r)); section 5's display of the bound with "not Fork" (line
2107); section 7's opening "rests on Theorem 1 and so, since revision 14, on premise TD or TV with CB" (line 2563);
section 0 says "unless Fork_P happens ... or one of the events below" and then lists "Fork" as the first event. E2E
Lemma IA (6.4, a sketch) still ends on Fork(rho_g). None of these is in a game proof: every game-level terminal event
I found carries Fork_P (main 4.2 item 6, 4.3; QROM 5.1, 5.2 (c), 5.3, 9.4, 9.5, 9.7; E2E 3.3, 5.6, 5.7, 6.1, 7).

**6. Unclear: Lemma W's admissible class does not name what Fork_P reads.** E2E 3.1 (line 379) defines admissible
events by "the final public classical transcript (the chain, the mempool history, every released value), the
adversary-accessible registers, the owner's Der values and its own randomness, and H outside D_QW1", and still says
"BAD and not Fork are admissible". Fork_P reads the honest validators' verdicts with their times, publication times
and the signer's header views. 3.3 (revision 9) asserts these are "public transcript and owner state"; that is
plausible (verdicts use H outside D_QW1 by K4, and header views are functions of delivered messages), but 3.1's class
should list them, and the sentence should name Fork_P, so that Lemma W's step 3/4 preservation argument visibly covers
them. Not a break.

**7. Nit: "slightly below 2^109 - 3" understates the integer gap.** E2E 6.4 (line 2416): with the generic binding
bound in place of an assumption, B_comb(Q) + 8 (Q + 1)^2 2^16 2^-256 <= Q 2^-128 holds up to 2^(109 - 1.672e-13)
(I) and 2^(109 - 4.274e-11) (II) (K7, agreeing with Y5): about 2^66.03 and 2^74.03 integers below 2^109. "Last
certified integer 2^109 - 3" is right for the binding bound alone; the open lists and status rows that quote it as the
end-to-end limit should say "for the binding term alone" or give the combined value.

## Round-14 items, one by one (no finding unless listed above)

| Round-14 item | Check result |
|---|---|
| Freeze P per release (strictly before tau_g; union of stored field targets at t(X)) | Correct as written (2.2). K3: the unfrozen procedure U (rho1's view read at tau2) differs from body*(rho1) on 11,024 TD runs and 13,128 LP0 runs, on 0 LP runs; a late final block agrees with U on 26,016 pairs (A2 fails for U). The frozen P_rho never fails A2. Strictness: finding 2. |
| "Transcript determination holds only under TD" must add TV with CB | Done (line ~853). |
| Fork_P in the detached, masked and seed games; T_P(X) truncated to 6,553 per height | Done in every game proof found (finding 5 lists the non-game residue). Truncation is in the definition, so |T_P(X)| <= 64 N_e outside B_coll on every transcript. |
| Extraction A2, B1, B2 for Fork_P with no premise | Correct. A2: a block created after tau_2 cannot equal a candidate published strictly before tau_2 (its creation would be earlier) nor a placeholder. B1: R_max is oracle-free (262,144 bytes = 6,553 records), so the ordinal is below 6,553 in any game. B2 is the definition. K3 masked pass: 3,371,008 runs with arbitrary verdicts, 20,226,048 checks, 0 failures, while P_rho differs from body* on 4,349,024 (run, release). |
| Lemma FP: Fork_P = Fork on real traces in LP0 | **Holds** in my own exhaustive toy (two releases, 325,952 runs, 977,856 pairs): P_rho = body* on all 53,024 LP0 runs at both releases, Fork_P(rho) = Fork(rho) on every pair (K1), with the strict reading (finding 2). AV is not needed, as claimed. Off LP0 the events differ both ways (71,968 and 1,132 pairs). |
| Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q); stopped experiment no longer needed | Correct. The first inequality is run by run (Lemma FP); the second is the theorems with no premise; Pr[BAD] <= B(Q) + Pr[Fork or not LP0] needs no stopping time. K2: Fork_P outside Fork or not LP0 on 0 pairs; not LP0 with TD on 0 runs; not LP0 with TV and CB on 0 runs; Fork outside CPF or not AV or not CB on 0 (pair, release). Theorem 2 was not carried over (finding 1). |
| BAD(iii) scope (main 2.4) | Correct: only the fallback-leaf disjunct is in Forge^acc; the other-tree disjunct goes to Lemma M / (d) / B_treeown, as 4.3 step 1 already did. |
| Delete mixed weights; common weights | Done in E2E 5.5 and QROM 9.7. The algebra holds: E[mass given Good', sigma] = sum_D omega_D Pr[hit given D, Good', sigma]; each non-branch term times Pr[Good' given sigma] <= (N - J + 1)/N is at most c_D/N; the branch term is at most c_D/N; weights sum to one. K5: on an exact toy where the query reads a signal correlated with not Good' (v1 in {v2, v3}), the best policy gives 1/4, 6/25, 2/9 for N = 4, 5, 6, below max c/N = 1/2, 2/5, 1/3, and every per-point bound holds. |
| Rep_K an upper bound; coupling used directly | Done. K6: on four exact capped-setup toys, Pr[B_salt and not Rep] is equal in the capped and fresh runs and at most Pr_fresh[B_salt]; on all four Pr[B_salt given not Rep] exceeds Pr_fresh[B_salt] (0.5 vs 10/27, for example), confirming that revision 8's conditional step was invalid and that the coupling form is the right one. |
| Per-root liveness row; outward roundings | Correct: log2 C(K, 2) 2^-256 = -185.385290156 (I) / -169.385290156 (II); 2^-185.39 is a nearest rounding below the value, 2^-185.38 and 2^-185.3852 are upper bounds; both below delta_R = 2^-185 / 2^-169. |
| Content binding: remove the sentence; Q = 2^109 - 3; allowance in the same budget; 32-byte SHA256d | Done. 8 (Q + 1)^2 2^16 <= Q 2^128 holds exactly up to Q = 2^109 - 3 and fails for the next 999 integers (2^101 - 3 for 2^24 targets); reaches 1 at 2^118.5 / 2^114.5. Q 2^-129 fits at both budgets. Combined crossover: finding 7. |
| Figures | All reproduced independently at 110 digits (K7): RC -160.999999350 / -136.999999997 (Q = 1), -30.000000000 / -22.000000000 (2^128); BB -24.527598014 / -16.530308199; composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 (I, at 2^128) and -136.999999997 (II, at Q = 1); budget II at 2^128 -143.974472112; B_F(2^128 + 1,237) = 2^-59.456893394; eps_TB per N_A -1243.252979590252 / -1139.252979590252; N_e = 943,632; record terms 2^-166.152135 / 2^-35.152135. Criterion met for these hash bounds at both budgets. |

## What stays open

The ledger bound Pr[Fork or not LP0] (common prefix, eclipse, AV, CB, the body-selection premise); Bitcoin content
binding beyond the binding term's crossover; wallet and device premises; recovery liveness; D40 and 0xC8
specification and tests; the SHAKE256 / QROM instantiation; independent human review. The revision-15/13/9 changes
have now been checked once internally (this file) and by no human.
