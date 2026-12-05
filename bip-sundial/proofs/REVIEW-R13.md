# External review of PROOF-E2.md rev 13 + PROOF-E2-QROM.md rev 11 + PROOF-E2-E2E.md rev 7 (round 13, 2026-12-05)

Summary of an external reviewer's report (same conversation as rounds 11-12, 6 min 1 s). Kept close to its wording.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. Main theorem | **Conditional GO** under pre-opening transcript determination of body* and the other model premises. TV as currently quantified does not establish that property. |
| 2. Theorem F | **GO** for both freshness games; 2^-59.456893394 at Q = 2^128 reproduced; final-chain fallback violation contained in Forge^acc (which also counts mempool-only acceptances). |
| 3. Wallet recovery | **GO for RC(i). Quantitative GO for RC(ii) and the recovery part of BB with the local edits below.** Endpoint figures survive. Recovery liveness open. |
| 4. End to end | **NO-GO** for an unconditional 128-bit claim. The composed hash bound meets the per-query criterion under the repaired premises; ledger, Bitcoin binding and device assumptions remain material. |

Public status: "E2's draft hash proofs meet the stated 128-bit per-query criterion under explicit model assumptions.
End-to-end Bitcoin security remains unproved, and the drafts await independent human review."

## 1. Projected mass and C/D reference run: closes the round-12 gap
- Projection on Γ, table swap (product law preserved given the pool set; M and Ref agree as oracles through first
  Spoof on Γ), mass in Ref (2 m N_beta / 2^n) all correct; proof correctly avoids uniformity after conditioning on
  ¬B_treeown+.
- **Clarification for both notes**: E2E 5.5 relaxes to Good' alone for non-branch domains then uses m = 2 for chain
  and record inputs. Retain the good-salt restriction in every term using m (or use the dummy queries of salt-halted
  runs). For a fixed admissible salt setup, weight each domain bound by its measured query-domain probability under the
  reference distribution given Good' (weights sum to one); Corollary P' gives the normalization, so the max is
  justified for adaptive quantum queries: mu_k^Γ <= N_A / 2^n.
- DP post-issuance wording: a branch stays masked if any unheld slot has that sorted input, including a slot of
  another label (the formal rule already says so).

## 2. TB charge: correct in substance, two derivation fixes
- **Prefix event**: with A = N_A, K = 14A, stop at setup completion or the K-th candidate evaluation. Repeated public
  candidate seed P in that prefix <= C(K,2) 2^-256 <= delta_R; until a repeat, candidates couple to fresh salts;
  whether evaluation K+1 is needed is decided by the prefix. E2E 5.6 currently applies a bounded-count birthday
  allowance to R over an uncapped run (could repeat after the cap fired).
- **Numeric**: A^-1 log2[C(14A,13A) p^(13A)] = -1242.802747431049 (I) / -1138.802747427047 (II), so the second <= in
  5.6 (to -1242.803 / -1138.803) is false. Either print 2^-1242.8 A / 2^-1138.8 A, or prove the sharper bound: in the
  first A/2 trials discard probability <= p/2, so bound by p^(13A) [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2),
  evaluated at x = 13: improves by (15/28)^(A/2), over 0.45 bits per A.
- Put eps_TB explicitly in the uncapped RC(ii) display and inside the ideal-probability square root in E2E 3.3 before
  Lemma W (the 5.5 display labels the capped formula E_ideal).
- Salt-absorption ratio: write "less than 0.33333340" (budget I gives 0.333333392705147).
- Figures reproduced: RC -160.999999350 / -136.999999997 at Q = 1, ≈-30 / ≈-22 at 2^128; BB -24.527598014 /
  -16.530308199; composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 (I, at 2^128) /
  -136.999999997 (II, at Q = 1); budget II at 2^128 -143.974472112. Log-log convexity argument holds.

## 3. RC, adaptive scans, N_X
RC(i) correct as written. I_root ∩ R_t with identical RC4 tests valid through first Spoof. The N_X quantifier is now
sufficient (applies to unhalted Ref). Coinc' ⊆ ¬Good' ∪ B_treeown+ fine. RC(ii) premises accepted with the
cap-prefix and display corrections. Replace "freezes the coin for good" with "leaves no eligible epoch for this
restore" where only the current restore tip is used.

## 4. Ledger, TV/AVT, reorgs
- Fork ⊆ CPF ∪ ¬AV ∪ ¬CB correct (F2 + W2). Uniform CP(min M_T) suffices.
- **TV/AVT quantifier gap (main remaining proof gap)**: main 2.2 defines body* by publication order. A published first,
  B second, same header and prefix; before release B has a public positive verdict, A's is pending; TV and AVT hold
  but the transcript does not determine body* (A if valid, else B). CB failure allowed; a second valid body need not
  cause Fork.
- **Repair**: by each relevant opening, require a public positive verdict on the selected body and public negative
  verdicts on all earlier published candidates under that header, on the recursively established prefix; specify
  deterministic publication ordering; if a placeholder is possible, specify how the transcript establishes it. This
  gives the measurability Lemma C and QROM S4' use. A probabilistic charge still needs the stopped-experiment proof
  (open in 2.2).
- R3 right. R4: recipient settlement depth counts confirmations on the current active branch; former confirmations may
  be kept as history.

## 5. What still separates this from end-to-end 128-bit
1. Close the ledger proof: strengthened body selection, stopped form, population-wide bounds for common-prefix
   failure, signer eclipse, timely availability (the model supplies no numerical guarantee).
2. Bitcoin content binding: E2E 6.4's generic 8(Q+1)^2 2^16 / 2^256 reaches 1 near 2^118.5 but stops certifying the
   per-query criterion near 2^109. Needs a stronger argument or an explicit Bitcoin binding assumption.
3. Wallet premises and recovery scope (root entropy and side information, persistent one-time signing state,
   anti-cloning/rollback, NV(W)); recovery liveness open; irrevocable state update before signature release (RFC 8554
   style requirement).
4. Implementation: specify and test D40 and the 0xC8 verifier, check wallet and consensus code against the model, state
   the SHAKE256/QROM instantiation assumption, independent human cryptographic and consensus review.
