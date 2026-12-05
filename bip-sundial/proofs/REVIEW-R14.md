# External review of PROOF-E2.md rev 14 + PROOF-E2-QROM.md rev 12 + PROOF-E2-E2E.md rev 8 (round 14, 2026-12-05)

Summary of an external reviewer's report (same conversation as rounds 11-13, 4 min 15 s). Kept close to its wording.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. Main theorem | **Conditional GO** with the release-frozen P predicate carried through the hybrids. TD and TV with CB are each sufficient on real traces. The written proof should make the terminal-event substitution explicit. |
| 2. Theorem F | **GO** (deterministic Q cap + 1,237 terminal calls; 2^-59.456893394 at Q = 2^128). |
| 3. Wallet recovery | **GO for RC(i) and the quantitative RC(ii) bound.** Common-weight proof and prefix coupling establish the figures. Standalone RC does not need TD; BB inherits the main theorem's ledger qualification. |
| 4. End to end | **NO-GO** for an unconditional claim. Modeled hash components meet the per-query criterion; ledger, content-binding and device risks not bounded together. |

Public status: "E2's draft hash-security bounds meet its 128-bit per-query target under explicit assumptions.
End-to-end Bitcoin security remains unproved, and the drafts await independent human review."

## 1. TD, TV with CB, procedure P: correct (height-by-height induction)
- Under TD the selected candidate is both the first valid and the first positively judged; placeholder rule covers all
  three cases. Under TV with local CB a positive verdict identifies the unique valid candidate. Mixed premises fine; P
  never needs to know which holds. Precise A/B claim: a TV run where P is wrong must violate local CB (another run with
  the same transcript can satisfy CB).
- **Freeze P per release**: for a field whose relevant release is rho_g, use only the signer's header view,
  publications and verdicts strictly before tau_g; at the later opening t(X) union the stored field targets (else a
  placeholder at an early release can acquire a body before a second field opens). Lemma C already indexes views
  correctly; main 2.2 "before the opening" must use that release index; its sentence "transcript determination holds
  only under premise TD" must add TV with CB.
- **Carry the selector through the terminal event (main remaining edit)**: QROM 5.2(c) uses the transcript target but
  5.1, 5.3 and 9.5 still use the semantic Fork in the masked terminal event; a real-ledger premise does not identify
  the two bodies in a game where validators get masked answers. **Repair**: internally define Fork_P by comparing
  final blocks with the release-frozen P views; use it in detached, masked and seed games; form T_P(X) from those
  views, truncated to the first 6,553 ordinals per height on every transcript. Extraction: A2 (block created after
  release cannot equal a body published at release); B1 (agreement with P view puts the commitment in T_P(X)); B2
  (disagreement gives Fork_P by definition); target still <= 64 N_e. On real traces satisfying L, Fork_P = Fork, so
  Pr[BAD ∩ ¬Fork ∩ L] <= Pr[BAD ∩ ¬Fork_P] <= B(Q). Avoids conditioning the oracle on CB. Ledger failure probability
  remains a separate obligation.

## 2. TB prefix and sharper tail: correct
- log2[C(K,2) 2^-256] = -185.385290156 / -169.385290156, inside delta_R. Uncapped repeat <= birthday allowance +
  eps_TB.
- Sharper count: -1243.252979590252 / -1139.252979590252 per A; 2^-1243.252 A / 2^-1139.252 A valid.
- Wording: §3.3 call Rep_K an **upper bound** on the exception (repeated seed necessary, fallback root must also
  match). §5.5: use the coupling directly, Pr[B_salt ∩ ¬Rep_K] <= Pr_fresh[B_salt] (conditioning on no repeat through
  a salt-dependent stopping length does not preserve independent salts). Optional per-root liveness row: "approximately
  2^-185.39 / 2^-169.39" or outward-rounded 2^-185.38 / 2^-169.38.

## 3. Recovery weighting, fallback, figures
- **Delete the "literal mixed weights" paragraph** in E2E 5.5 and QROM 9.7. Use omega_D = Pr_Ref[w ∈ D | Good', s];
  Corollary P' gives c_D/(N - J + 1) and Pr[Good' | s] <= (N - J + 1)/N, product <= c_D/N; branch c_D/N given Good';
  common weights sum to one: mu_k^Γ <= N_A/2^n. Replacing weights by Pr[w ∈ D | s] is not justified for adaptive
  queries.
- **BAD(iii) scope (main 2.4)**: only the committed-fallback-leaf disjunct is contained in Forge^acc (strictly); the
  other-tree disjunct is charged to tree-opening events (E2E 4.7 and main 4.3 already split correctly; no term changes).
- R4 and "no eligible epoch for this restore" correct. Figures reproduced: RC -160.999999350 / -136.999999997 (Q = 1),
  ≈-30 / ≈-22; BB -24.527598014 / -16.530308199; composed -23.972236621 / -15.974472112; max log2(B/Q)
  -151.972236621 (I, 2^128) / -136.999999997 (II, Q = 1). Both budgets meet B(Q) <= Q 2^-128 with these edits.

## 4. Priorities
1. Ledger: write the release-frozen terminal predicate through the games; bound CPF, signer eclipse, timely
   availability of bodies and verdicts over all releases. TV-with-CB improvement is an inclusion between unions, it
   does not order sums of individual probabilities.
2. Content binding within the total budget: for 2^16 targets the last certified integer Q is 2^109 - 3; reaches one
   near 2^118.5. **Remove the earlier sentence implying a second preimage of one node automatically supplies a
   different valid body** (the later paragraph identifies the missing step). Any binding allowance must leave room in
   the same Q 2^-128 budget. Witness commitment is 32-byte double-SHA256.
3. Device and recovery premises; discovery and spending liveness after loss open; irrevocable state update before
   signature release.
4. BIP and implementation: D40, 0xC8, wallet behaviour, test vectors against the proof; SHAKE256/QROM assumption;
   independent human review.
