# External review of PROOF-E2.md rev 12 + PROOF-E2-QROM.md rev 10 + PROOF-E2-E2E.md rev 6 (round 12, 2026-12-05)

Summary of an external reviewer's report (same conversation as round 11, plain proof-check request, 5 min 22 s).
Kept close to its wording.

## Verdicts

| Claim | Verdict |
|---|---|
| 1. Main theorem | **Conditional GO** (base intent safety under SP/AC, wallet and ledger-transcript premises). Birth-bound extension: DP passes; projected mass correction preserves budget II. |
| 2. Theorem F | **GO** for both freshness games (Forge^end and Forge^acc) under one-time signing and ideal-oracle premises. |
| 3. Wallet recovery | **GO for provenance**; **quantitative GO after the specified proof corrections**; charged endpoints survive; general recovery liveness open. |
| 4. End to end | **NO-GO**: excluded ledger events and operational assumptions unbounded. |

Public status: "E2 has a conditional quantum intent-safety proof draft for its 40-byte delayed path and stateful
fallback. The wallet-recovery proof needs one further correction, and end-to-end 128-bit security remains
unestablished."

## 1. Lemma DP and budget II
- Order of hybrids correct (Lemma H between Aux' and M with real leaf values; pool only evaluates the RHS).
- Permutation argument works (pre-issuance query operation invariant, incl. superpositions; RC3' gives scan ordering;
  TB justifies the smaller target count).
- **Gap (E2E §5.5 lines 1344-55, §5.6 lines 1483-86)**: after an issuance, unissued slot values are treated as
  independent of adversary registers. False on a collision event: issued slot s1, unheld sibling s2, z = sort(s1, B),
  issued program p = H(z); if s2 = s1 the "at least one unheld slot" rule keeps z masked and a query returns R(z);
  an answer != p reveals s2 = s1. Good' allows it; also across labels. Putting not B_treeown+ in the terminal event E
  does not put it in the per-call masses mu_k of Lemma H.
- **Accepted correction**: project Lemma H on Γ = Good' ∩ ¬B_salt ∩ ¬B_treeown+, for every query mass incl. the
  classical hidden-call event. For the mass calculation, run the issued-only scan without stopping on Spoof, with two
  independent branch tables C, D: before a branch opens answer from C; at issuance of z publish D(z) and switch to
  D(z). Couple to M by C = R, D = H on setup-fixed pool branch inputs and C = H, D = R elsewhere (F3 subtree pool
  partition fixed independently, swap preserves the joint law). On Γ, reference and M agree up to first Spoof; in
  the unhalted reference an unheld slot never determines an answer or scan output. Bound surviving good mass by the
  reference mass; keep salt multiplicity restriction; branch component <= 2 m N_beta / 2^n; chain/key via Corollary
  P' Good' normalization; gives N_A / 2^n without claiming i.i.d. slots after conditioning.
- Charge the tree exception once outside the hybrid: r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2, so the printed BB
  expression stays a conservative upper bound. No need to count all scan values as targets.
- Amend extraction at E2E line 1576: a leaf call at an uncreated candidate of another label receives R and belongs to
  hidden-call event (a).
- Figures recomputed: charged RC -160.999999350 / -136.999999997 / ≈-30 / ≈-22; BB -160.999999350 /
  -136.999999997 / -24.527598014 / -16.530308199; composed -160.999999178 / -136.999999997 / -23.972236621 /
  -15.974472112; F ≈-185 / ≈-169 / -59.456893394. Budget II composed max log2(B/Q) ≈ -137 at Q = 1, -143.974472 at
  2^128: **criterion met with the corrected mass proof and TB**. Revision 6 as written does not establish that step.
  TB must be a cap on the experiment (N_T' = 16 N_A: at most 14 N_A candidate subtree evaluations in total plus two
  reserved values per label).

## 2. Charged Theorem RC
- Deterministic provenance and the Coinc' split correct; B_treeown+ covers repeated pool branch inputs incl.
  cross-label sorted pairs; union bound N_X N_A N_beta / 2^n follows off Coinc'; handles the 2/N - 1/N^2 example.
  Still needs the projected mass correction.
- Edits: (a) Spoof = "there exists a scanned view containing such a program" (line 1275 wording "some program in every
  chain view" may describe a different event). (b) Scan_I at time t uses I_root ∩ R_t (range actually examined:
  height, hints, gap limits), identical RC4 tests, N_X cap enforced in the comparison run; delete unqualified "never
  withdrawn" (line 1419). (c) State W9/W10, population and concrete F3 subtree premises for RC(ii); charge delta_R in
  E_ideal or absorb it: C(N_A,3)(1+2^-63)^2 2^-256 + N_T'^2 2^-257 <= N_A^3 2^-257 at N_T' = 16 N_A, N_A >= 2^32.

## 3. Theorem F: GO for Forge^end and Forge^acc
Signed(leaf, t) monotone; end-freshness implies freshness at acceptance; first fresh acceptance a classical stopping
time; Q a deterministic cap before stopping plus <= 1,237 terminal calls. For composition, define main §2.4's
"without a valid owner signature" in terms of intent authorization at acceptance; F proves freshness of an intent,
not distinct signature bytes for an already signed intent.

## 4. Reorgs and ledger wording
- R1, R2, R5 correct; R4 correct when depth refers to the spend's former confirmations; keep M_T explicit.
- **R3**: replace "an evicted spend is dead" with: "After a disconnect, re-evaluate the inputs, registration pointer
  and full epoch window for next-block inclusion on the active branch. If the attempt expires on that branch, the
  wallet may register for a later eligible epoch under W5." (a later tip can restore eligibility).
- Joint-probability wording correct.
- Ledger details: (i) the union bound needs Fork ⊆ listed ledger failures; main lines 804-805 state the reverse
  direction. (ii) Timely availability of the validity verdict is a separate premise (valid body published before
  release but verified afterwards, no Fork): add a combined availability-and-timeliness term or charge it separately.
  A uniform CP(min M_T) suffices and can be stronger than CP(M_T) per tier.

## 5. Priorities
1. Finish quantitative recovery: projected mass argument in both notes, scan ranges and hypotheses, single collision
   charge through RC and BB.
2. Bound ledger events over population and horizon (common prefix, eclipse, pre-release availability, timely
   verdicts, content binding; SHA256d crossover limit; a single-release confirmation estimate cannot discharge it).
3. Wallet assumptions and recovery scope (320-bit entropy; one active signer, durable one-time-key consumption,
   anti-rollback/cloning; NV(W); spend window necessary only; liveness open; RC8 half-window only for coins meeting
   the age invariant at loss; late deposits and reorganised sweeps can violate it).
4. Connect to Bitcoin: D40 and 0xC8 semantics, independent consensus vectors at both window edges, implementation
   and human cryptographic review; keep the ideal-oracle result distinct from a deployment guarantee.
