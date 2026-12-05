# External review of PROOF-E2.md rev 11 + PROOF-E2-QROM.md rev 9 + PROOF-E2-E2E.md rev 5 (round 11, 2026-12-05)

Summary of an external reviewer's report (new conversation, plain proof-check request; the first round-11 request in
the old thread was withheld by a platform filter). Kept close to its wording. 6 min 52 s, subagents: Recovery,
Fallback, Main, Numbers, Dlemma, Consensus.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. Main delayed-path theorem under its premises | **Conditional GO** (classical + base SP/AC quantum theorem), DESC, ledger transcript premise and symbolic fallback term retained. In main §3, qualify Lemma K(b) single-release isolation as two-chain only; single-chain safety uses K(a) and the closed window. |
| 2. Fallback Theorem F | **GO after local corrections** (game order, freshness). 2^-59.46 and convexity stand. |
| 3. Wallet recovery | **GO for provenance** of accepted bindings outside Spoof. **Hold** the quantitative theorem: standalone Spoof bound and BB item 4 need repairs. |
| 4. End to end | **NO-GO** for a 128-bit claim (recovery reduction + excluded ledger events). |

Public status: "E2 has a conditional quantum proof draft for its 40-byte delayed spending path. The stateful fallback
and wallet-recovery proofs remain under review, and end-to-end 128-bit security has yet to be established."

## 1. Theorem RC
- Deterministic part passes (RC3 binds after recompute + equality; RC1 one birth per label; fixed index order).
  Provenance proved for bindings the scan accepts. Qualify §5.5: two issued descriptors can share a program without
  Spoof (RC4 declines); gap-limited scan can miss a coin; a reorg can remove funding from view.
- **False independence step (§5.5)**: two candidate leaf inputs, same label, shared subtree B, N = 2^320:
  Pr[Prog1 = Prog2] = 1/N + (1 - 1/N)/N = 2/N - 1/N^2. Good' does not exclude this leaf collision. Numerical
  ceilings may still hold under a different proof.
- **Projection**: Lemma H / Corollary P' bound is projected on Good' (multiplicity cap outside B_salt); RC display
  uses it unconditionally. Prove unprojected, or charge exceptional events. At Q = 1 salt allowances alone are
  2^-161 / 2^-137, larger than the standalone RC numbers (proof costs, not spoofing estimates).
- **Sorted branches / repeated scans**: either word of a sorted branch input can be a public B; conservative count
  2 m N_beta candidates per input (< N_A at both budgets, max in eps_S^BB unchanged). Adaptive scans: compare real
  scan with scan over issued descriptors up to first unissued match, RC4 on both sides; issuance set stops growing
  per restored root, other wallets keep creating.
- Digits reproduce (table: Spoof -222.540568 / -214.540568 / -30.000000 / -22.000000; BB -161 / -137 / -24.527598 /
  -16.530308; composed -161 / -137 / -23.972237 / -15.974472; F -185 / -169 / -59.456893). High-Q Spoof values are
  strictly above 2^-30 / 2^-22 by tiny cross terms: use "≈". Rounding the wrong way for upper bounds: Good' birthday
  -182.081841 / -166.081841; enlarged tree birthday -204.081136 / -188.081136.

## 2. BB item 4 (restore-scan values as tree targets)
- Not all need be targets, but per-label Lemma D as written is insufficient: Lemma D gives one distinguished leaf
  value; its input c(λ, β*) depends on the later choice β*. S' needs the search domain fixed by setup and the
  search oracle independent on it. Pre-issuance branch-mask answers at sort(v, B_λ) can depend on candidate leaf
  values, so joint independence (QROM §9.7) is not proved.
- **Repair**: pre-sample N_beta leaf slots per label, one distinguished; pool fixes all sorted branch inputs before
  issuance. Prove pre-issuance transcript and adversary state invariant under permutations assigning slots to births;
  at issuance assign distinguished slot to chosen birth, others by uniform bijection; specify never-issued labels.
  Residual search domain = fixed union of candidate leaf inputs and pool branch inputs; handle aliases in the hybrid,
  stop at first Spoof; budget a distinguished leaf and root per potential label incl. never-issued; show fit in N_T'.
- Charging every possible leaf/root as target: -122.54 at budget II (fails). Charging scan evaluations as extra calls
  in term (d) alone does not establish S' hypotheses.
- Statement fix: standalone BB display should bound (BAD_rest ∨ Spoof) ∩ ¬Fork, or include the fallback term.

## 3. Theorem F
- Good public seeds + Lemma H fine. **Lines 791-795** extend the F-L equality too far (adaptive digest programming
  on the unmasked side; an earlier quantum query may have support on the future digest point): apply H first,
  program the digest only in the fully masked game.
- Hidden-coordinate mass: make the factorization explicit (merge mask-table answers on hidden points with base-table
  elsewhere; exposure identifies changed answers; signing-prefix switch + one programmed exception) -> 2^-320 under
  W10-F3.
- S': withdraw the signing point before its prefix opens; unused tweaks get empty target sets; 8(q+1)^2 2^-320 has
  marked-search form; Zhandry constant fine.
- Extraction fine: V_F = 1,237 (1,230 chain + 7), mask coincidences 4,987 per leaf. Convexity correct (u = 1/Q).
- **Freshness**: F covers an intent never signed with the committed leaf during the run. If the BIP means
  "unauthorized when accepted", stop at first such acceptance and verify terminally on that history.

## 4. Lemma W step 5: correct
p P_guess|G = Pr[G_seed ∩ {x ∈ S}] = Pr[G_seed ∩ {x' ∈ S}] <= Pr[x' ∈ S]. v1 unaffected. Optional v2: call
1 + N_W^2 2^-129 an upper bound on expected max multiplicity; make tweak draw independent of entropy-input vector
or keep v1 allowance.

## 5. Reorgs
Keep the consensus window. Validate inclusion at its height s on that branch: (e+1)P + M_T <= s <= (e+2)P - 1. A spend
included at an eligible height stays valid as tip advances; if its block disconnects, re-inclusion must qualify at
the new height; mempool rechecks after disconnect and evicts if expired (Core already rechecks transactions from
disconnected blocks); W5 can register a later epoch. Use confirmation depth only for recipient settlement
confidence (consensus status for old confirmations makes validity history-dependent). Extending the window breaks
Lemma T(ii). Wallet slack: W + C <= P - M_T; at P 6, M_T 3, C 3 zero headroom; longer P buys slack. A reorg removing
only the spend can cause expiry even when the registration stays.

## 6. Remaining, in priority order
1. Close RC and BB (joint leaf/branch coupling, exceptional events, first-Spoof, per-root chronology), recompute;
   keep fallback term explicit; fixed-Λ slot-coupling figures cannot substitute for RC0.
2. Ledger: theorem bounds Pr[BAD ∩ ¬Fork]; Pr[BAD | ¬Fork] needs division by Pr[¬Fork] unless ledger agreement on
   every execution; unconditional result needs bounds on common-prefix failure, eclipse, pre-release availability of
   valid bodies, Bitcoin content binding; validity verdict must be available before record-search opening; SHA256d
   crossover (§6.4).
3. Wallet + fallback assurance: F game order + freshness; operational assumptions (320-bit conditional entropy, one
   active signer per root, durable one-time-key consumption before signature release, NIST SP 800-208).
4. Recovery availability: necessary condition h_R - e_0 P <= (L-2)P - 1 - W; liveness argument; late payments to old
   addresses.
5. D40 and 0xC8 consensus semantics, implementation, independent test vectors incl. reorgs at both window edges;
   human review of QROM reductions; state target as B(Q) <= Q 2^-128 for 1 <= Q <= 2^128.
