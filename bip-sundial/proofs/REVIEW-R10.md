# External review of PROOF-E2.md rev 10 + PROOF-E2-QROM.md rev 8 + PROOF-E2-E2E.md rev 4 (round 10, 2026-12-05)

Summary of an external reviewer's report (answer to the narrower proof-check request; it rendered after a
platform filter banner), kept close to its wording. Supersedes REVIEW-R10-partial.md.

**VERDICT 1, theorem's own terms: conditional GO retained** under its stated premises, including DESC and the
revised published-body definition of Fork. Target-count change does not invalidate the bound. Claims about how
Fork relates to the previous definition and to header common prefix need correction.

**VERDICT 2, Theorem F: not yet correct as written.** No concrete forgery against randomised F3 in the intended
canonical experiment. Numerical bound and per-query arithmetic correct; proof needs the hypothesis, coupling,
extraction and timing repairs below.

**VERDICT 3, end to end: NO-GO.** Recovery scan does not discharge DESC; optional Lemma W variant (v2) false under
its written entropy premise; recovery and ledger composition incomplete.

## 1. Theorem F

| Step | Assessment |
|---|---|
| 0 distinct public seeds | correct (Pr[not Good_P] <= N_fb^2 2^-257) |
| 1 projected Lemma H | correct, if exposure record and allowed owner operations defined precisely; mu_k <= 2^-320 -> 2Q 2^-160 |
| 2 Lemma F-L | exact coupling can justify it, but owner-policy premise needed (broad W9 reading makes it false) |
| 3 randomised target | correct under FB-R, with consistent programming H(x_o) = t_o made explicit |
| 4 Lemma S' | applicable with an explicit fixed domain and account of all honest oracle evaluations |
| 5 extraction | zero-length-chain error and unresolved verification-timing issue |
| 6 final inequality | correct if preceding bounds established |

- **F-L coupling:** auxiliary experiment sampling all labelled owner chain coordinates independently, programming
  H_{P,o,k,j}(c_j) = c_{j+1} per tweak, same for key commitments and node outputs; mask hidden inputs; switch to
  programmed value on exposure. State: exposure concerns labelled coordinates (numerical equality is not a release);
  a public output (e.g. R_fb) can have hidden inputs, do not call a published node value hidden. No extra
  owner-value collision term needed.
- **Policy counterexample to F-L under broad W9:** generate two candidate leaves, keep the first whose c_0 at
  (o,k) = (0,0) has first bit 0, publish which; query that candidate's chain tweak at 0^320 -> hit probability
  3/(2N) instead of 1/N. Not a forgery. Fix: candidate acceptance, timing, signing-index selection and release
  decisions must not disclose predicates of unreleased F3 coordinates or randomisers; self-tests only
  always-passing recomputation/equality checks; make W10 apply to F3 explicitly, W9 subordinate.
- **Randomised target:** "replace the digest by t_o" must mean consistent programming of the owner point,
  including later responses at x_o.
- **S' domain:** D = {non-owner chain, key, node inputs} U {all well-formed digest inputs}; owner digest point
  selected adaptively and withdrawn before its prefix opens. Honest evaluations confined to programmed owner points
  and the permitted signing operation, or counted in Q. Then S' with singleton targets, lambda = 2^-320; factor 8
  consistent with Zhandry 2 lambda d^2, d = 2q, and the one-call simulation. Forger-chosen randomiser covered.
- **Extraction A (zero-length walk):** digit 15 gives a zero-length walk for an unsigned key. Repair: use the
  first checksum chain k = 80: sum (15 - d_i) <= 1200 = 0x4B0, leading checksum digit <= 4, positive length.
  Previously signed key: checksum argument already gives positive length. No parameter or bound changes.
- **Extraction B (verification timing):** extraction assumes signing status fixed during the verification
  analysed. Under call-by-call interleaving (digest evaluated while prefix masked, owner signs a different intent,
  chain computations continue after exposure) a rare transcript escapes step 5.3's open digest target hit
  (digest-mask coincidences excluded from B_mask). Gap in event inclusion, not a useful forgery. Fix: specify a
  standard terminal verification experiment with signing history fixed, justify the reduction, or prove the
  classical verifier atomic, or handle interleavings; count extra verification queries.
- **Constants:** B_mask count 4*83*15 + 4 + 3 = 4987.
  B_F(Q) = (sqrt(8(Q+1)^2 2^-320 + 4987 N_fb 2^-320) + 2Q 2^-160)^2 + N_fb^2 2^-257.
  N_fb = 2^36: log2 B_F(1) = -185, log2 B_F(2^128) = -59.456893394, max log2 B_F/Q = -185;
  N_fb = 2^44: -169, -59.456893394, -169. Bound crossover about 2^157.728. B_F(Q)/Q convex on Q > 0, so endpoint
  check covers the whole interval.
- **Assumptions:** at most one signing intent per one-time key globally; independent ideal Der outputs incl. the
  randomiser; FB-R and no earlier informative owner evaluation on the true digest prefix; no disclosure through
  secret-dependent F3 selection or scheduling; exact validation (o < 4, lengths, encodings); the clarified
  verification experiment; all non-owner calls in Q; ROM. A_dev is what enforces one-time use; RC5 / RC6 effective
  for that invariant under A_dev.

## 2. Recovery: RC3 does not establish DESC (most consequential)

- With public B (setup) and G (creation), anyone builds A(e_0) = Branch40(Leaf40(0xC6, G || le24(e_0) || pcode), B)
  for any eligible birth epoch: different program, same secret chain.
- **Counterexample** (single chain, Lambda 1, P 6, M_T 3): original device issues A with e_0 = 100, unfunded;
  attacker funds A' with e'_0 = 90; original device lost; restored device scans, sees only A', adopts it;
  registers a spend of A' in epoch 101, releases g_12 (101 - 90 + 1) at height 614; payer funds A at 615; attacker
  registers a theft intent for A in epoch 102 at 616, spends at 621. Epoch 102 of A needs g_3, computed from g_12.
  Reviewer checked it with the 40-byte SHAKE256 steps. No clone, rollback, OTS reuse, fork or hash break. RC4
  detecting the second birth later cannot revoke disclosed values.
- Not a violation of RC1 as an invariant; RC3/RC4 do not enforce it, so recovery does not discharge DESC.
- **Repair:** authenticated equality RecoveredDesc(lambda) = OriginallyIssuedDesc(lambda): authenticated
  provenance of the originally issued descriptor (e.g. a trusted pre-loss descriptor record), fail closed when
  unavailable. Else withdraw "root-only backup + RC3 scan safely restores delayed-path spending".
- **Smaller points:** (a) 5.4: W1 does not forbid computing a future-epoch owner record beforehand; old and restored
  device may both create one for the same coin and epoch: preserve history, exclude outstanding records, or prove
  the multiplicity case (no theft found). (b) A_dev allows one active device per root; RC2's disjoint label ranges
  do not satisfy it. (c) DESC wording: "no derivation label is reassigned to a different address or creation
  descriptor" (restoration recomputes labels). (d) RC5/RC6 handle fallback-key reuse under A_dev, do not
  authenticate the delayed-path descriptor.

## 3. Lemma W

- Step 4 coupling correct (D' = D_run on G_seed, fresh ideal table otherwise; p P_right|G <= Pr_ideal[E]); AHU
  Thm 3 supports the ingredients; conditioning on G_seed permitted.
- **Step 5:** still uses a false independence claim off G_seed. Fix with the step-4 coupling: with x' the coupled
  ideal query, p P_guess|G = Pr[G_seed and x' in S] <= Pr[x' in S] <= N_W 2^-k_in + N_W 2^-s (default untweaked
  v1). Displayed figures unchanged.
- **Optional v2 false under average A_ent.** Counterexample: N_W = 2^32, 330-bit independent inputs, each wallet's
  input disclosed with probability 2^-321; real Pr[E] = 2^-289 vs claimed bound about 2^-315. Fix: keep N_W in the
  source-input term, or bound an adversarially selected wallet, or a pointwise conditional entropy premise.
- **Optional max form unproved:** toy with root space 8, 16 inputs, reveal w.p. 1/16: guessing 31/256 < 1/8 but
  hit 23/128 > 1/8. Keep the sum form.

## 4. Lemma IA

- Record count survives: |T*_field| <= P_alpha * 6553 = N_e <= 943,632; |T*(X)| <= 64 N_e; bodies are in the public
  transcript before exposure, so S' applies. No new defect.
- **Fork is redefined, not merely enlarged:** body A created first and kept private, B published, chain uses B:
  old Fork holds, new does not. Say "Fork redefined with published bodies; theorem proved directly for it".
- **Body availability is a separate premise:** a body published only after release puts a no-divergence,
  no-binding-failure execution in Fork; "every Fork = removal of >= M_T + 1 checked blocks or an eclipse" no
  longer exhaustive.
- **First published vs actual valid body:** garbage body with a genuine header triggers Fork without a break;
  describe accurately or use valid published bodies.

## 5. Priority order (reviewer)

1. Repair descriptor recovery: authenticated original-descriptor provenance, or fail closed.
2. Complete Theorem F: independent-coordinate coupling, forbid hidden F3 selection predicates, define S' domain
   and honest evaluations, fix unsigned-chain extraction, settle verification timing.
3. Correct Lemma W: coupled query in step 5; keep v1 sum form; withdraw or strengthen v2 and max.
4. Prove the recovery trace satisfies the main theorem's premises (outstanding future records, owner state).
5. Ledger premises stated accurately (Fork redefinition, body availability); unconditional end-to-end figures
   need bounds on excluded ledger events; Bitcoin's content binding outside E2's bound.
6. Keep the scope explicit: ROM, A_ent, A_dev, population budgets, ledger assumptions; quantum side information
   on the entropy source outside the wallet lemma.

## Reviewer's public status

"E2 has a conditional QROM proof draft for its delayed path; the randomized fallback and recovery composition
still require corrections, so end-to-end 128-bit security has not been established."
(Public use: no reviewer or AI mention; "proof draft, under review".)
