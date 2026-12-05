# External review of PROOF-E2.md rev 15 + PROOF-E2-QROM.md rev 13 + PROOF-E2-E2E.md rev 9 (round 15, 2026-12-06)

Summary of an external reviewer's report (same conversation as rounds 11-14, 3 min 42 s). Kept close to its wording.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. Main theorem | **GO** under its model for the internal ¬Fork_P bound and the semantic joint bound with LP0. Correct the residual conditional-probability claims before public circulation. |
| 2. Theorem F | **GO** under its ideal-oracle, population and one-time-state premises, both freshness games. |
| 3. Wallet recovery | **GO** for RC provenance and its quantitative Spoof bound. Discovery and post-loss spending liveness separate. |
| 4. End to end | **NO-GO** for an unconditional claim. Hash components meet the per-query criterion; ledger, binding and device obligations unpriced. |

"I found no further blocking mathematical step in the reviewed hash bounds under their stated premises."

Public status: "E2's draft hash-security proofs meet the stated 128-bit per-query criterion under explicit model
assumptions. End-to-end Bitcoin security remains unproved, and the drafts await independent human review."

## 1. Fork_P, extraction, Lemma FP: correct
- Freeze at the right time; each field keeps its own snapshot. Every game computes the same predicate from its own
  classical records, so masked verdicts need not match real validity.
- A2, B1, B2 correct; truncation gives <= 6,553 per height on every transcript. The sharper total 64 N_e = 60,392,448
  also uses one owner identity per field on Good/Good' (or outside B_coll in the classical proof): say so.
- Lemma FP correct (upward induction; mixed alternatives; AV unnecessary for the equality).
- Pr[E ∩ ¬Fork ∩ LP0] <= Pr[E ∩ ¬Fork_P] <= B(Q); Fork_P ⊆ Fork ∪ ¬LP0 on real traces, so Pr[E] <= B(Q) +
  Pr[Fork ∪ ¬LP0]. **No stopped-experiment proof needed** (confirmed). Remaining obligation: bound that union.
- **Error to fix (exposition)**: main lines ~984-994 and E2E lines ~2267-2272 divide by Pr[¬Fork] while dropping LP0.
  Correct form: Pr[BAD | ¬Fork] <= (B(Q) + Pr[¬Fork ∩ ¬LP0]) / Pr[¬Fork]. Even perfect agreement with the final chain
  can coexist with a late verdict.
- Main §4 per-address paragraph: put ¬Fork_P,α in its leading statement.
- Theorem 2: authorization conclusion sound as a joint bound with LP0 and its hypotheses incl. L4; deterministic
  inclusion under L1-L5b stands separately.
- QROM §5.2(c): narrow one sentence: before X opens another input Y may be open, so an earlier verdict can depend on
  F(Y); S4' needs the verdict in the recorded history and the target fixed before F(X) is used (the construction
  satisfies this).

## 2. Recovery, repeats, numbers: correct
- Common-weight proof correct. Precision: use the actual j = j(s) in both normalization factors; keep the population
  bound J for the birthday estimate (or pad the table explicitly).
- Rep_K and cap charges correct; outward rounding correct; cap-tail exponents -1243.252979590 / -1139.252979590.
- Figures reproduced (RC, BB, composed -23.972236621 / -15.974472112, max log2(B/Q) -151.972236621 / -136.999999997).
- Content binding: binding term alone passes through Q = 2^109 - 3 (inequality reduces to Q + 2 + 1/Q <= 2^109);
  with B_comb, deficits 2^66.02776338 / 2^74.02552789; passing set an interval. These are crossovers of a fixed-target
  estimate; pricing CB for adversarially chosen headers and valid bodies needs a reduction (BIP 141 witness
  commitment, 32-byte double-SHA256).

## 3. Hash-security results
No further blocking step. Theorem F and the §2.4 split correct (a different-tree opening need not imply Forge^acc; both
events can occur on one trace). RC needs no ledger premise; applying the spending theorem to a restored wallet still
uses device assumptions and NV(W). **E2E §5.5**: qualify "two restores bind the same X whenever it remains on-chain":
the pair must also remain in the scan range and pass the uniqueness tests.

## 4. Priorities before end to end
1. Price Pr[Fork ∪ ¬LP0] over population and horizon (per-tier common prefix, signer eclipse, timely bodies and
   verdicts).
2. Bitcoin content binding within the remaining budget (valid-body binding reduction or quantitative assumption);
   binding, ledger, device and hash terms must fit the same Q 2^-128 for every Q.
3. Wallet premises and recovery scope; recovery liveness open.
4. D40, 0xC8 verifier, wallet and consensus behaviour vs the model, SHAKE256/QROM assumption, human review.
