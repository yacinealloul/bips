# Sealed epochs (E2): end-to-end items (wallet derivation, fallback, recovery, ledger)

Status: revision 10 (2026-12-06), written by an AI agent. **No human cryptographer or Bitcoin Core developer has
reviewed this note.** Revision 1 answered the "End-to-end work" section of the round-8 external review
(`REVIEW-R8.md`). An AI agent checked revision 1 (`PROOF-E2-CHECK5.md`); revision 2 answered that check (section 9).
The round-9 external review (`REVIEW-R9.md`) examined revision 2; revision 3 answered it (section 10). A sixth AI check
(`PROOF-E2-CHECK6.md`) examined revision 3; revision 4 answered it (section 11). The round-10 external review
(`REVIEW-R10.md`) examined revision 4 together with `PROOF-E2.md` revision 10 and `PROOF-E2-QROM.md` revision 8.
**Revision 5** (kept as `PROOF-E2-E2E-r5.md`; revision 4 as `PROOF-E2-E2E-r4.md`, revisions 1 to 3 as `-r1`, `-r2`, `-r3`) answered
the round-10 items that belong to this note, in the reviewer's priority order (section 12): recovery first (the
reviewer's alternative-birth attack is written out and run, then repaired by **birth binding** with a recovery theorem),
then the Theorem F repairs, then Lemma W. The main notes are revised by another author; where this revision needs a
change there (the DESC wording, the counts of Lemma BB in the AC proof), it says so and does not make it. A draft of
revision 5 (kept as `PROOF-E2-E2E-r5-draft.md`) was checked once by an AI agent, `PROOF-E2-CHECK7B.md`: no break, no
error, three gaps (the reason given for not counting the restore scan's tree values as targets, the time-dependent
masked set of Theorem RC, the unquantified recovery window) and several unclear points. The **final pass** of
revision 5 answers every finding (section 13, script `proof_e2_r11b.py`); no figure moves. **The final pass's own
changes have not been checked by anyone, and no human has checked any of it.**

**Revision 6** (kept as `PROOF-E2-E2E-r6.md`) answers the recovery items of external review round 11 (its items 1 and 2;
section 14), which held the quantitative recovery theorem: Theorem RC loses a false independence step (two candidate
programs of one label are equal with probability 2/N - 1/N^2, not 1/N) and now charges the exceptional events it used
(not Good', B_salt, B_treeown+), handles sorted-branch aliases and adaptive repeated scans (5.5); Lemma BB's item 4 is
rebuilt as **Lemma DP**, a pre-sampled pool of leaf slots per label with permutation invariance before issuance (5.6),
and its display now bounds (BAD_rest or Spoof) and not Fork; two exponents that rounded the wrong way are corrected.
Script `proof_e2_e2e6.py` (output `proof_e2_e2e6.out`). Only section 5 and the places that quote it change in that
part. **A second part of revision 6** (section 15, script `proof_e2_r12.py`, output `proof_e2_r12.out`, made together
with `PROOF-E2.md` revision 12) answers round 11's other items for this note: Theorem F (4.7) applies Lemma H first and
programs the digest only in the fully masked game, writes out the hidden-coordinate mass factorization, withdraws the
signing point before its prefix opens and gives unused tweaks empty target sets, and states freshness exactly, with
the variant "unauthorized when accepted" (Forge^acc); the ledger claim (6.1) is restated as a bound on
Pr[BAD and not Fork], with what a conditional or unconditional statement would need; Lemma W's optional v2 (3.1, 3.2,
K5) gets the reviewer's wording. No figure moves. Both parts of revision 6 were then checked once by an internal
check (`PROOF-E2-CHECK8.md`: no break; three gaps, one error, two unclear points, nits). **A third part of revision 6**
(section 16, script `proof_e2_r12b.py`, output `proof_e2_r12b.out`, made together with `PROOF-E2.md` revision 12's
second part and `PROOF-E2-QROM.md` revision 10's second part) answers every finding: Lemma H is applied between Aux'
and the masked run with real leaf values, and Lemma DP only evaluates its right-hand side (5.5, 5.6); the tree step
names the hidden pool branch input case; a new rule RC3' (any scan counts as a restore) states the premise behind
Lemma DP's D2; the stale route through Lemma BCP is no longer called valid; the classical row is recomputed for birth
binding with a restore scan; rounding and stale text are fixed. No displayed figure of the adopted design moves. **The
third part has not been checked by anyone, and no human has checked any part of revision 6.**

**Revision 7** (kept as `PROOF-E2-E2E-r7.md`; section 17, script `proof_e2_e2e7.py`, output `proof_e2_e2e7.out`, made together with
`PROOF-E2-QROM.md` revision 11) makes the correction that external review round 12 specified and accepted for the
quantitative recovery proof. Round 12 found that revision 6, after an issuance, treated the unissued slot values as
independent of the adversary's registers, which is false on a pool collision (an unheld slot that repeats the issued
one keeps the issued branch input masked, and an answer there other than the issued program reveals it). Revision 7
projects Lemma H on Gamma = Good' and not B_salt and not B_treeown+ for every query mass, including the classical
hidden-call event, and computes the masses and the Spoof term in an unhalted issued-only **reference run Ref** with two
branch tables (5.5 steps 2 and 4); charges the tree exception once outside the hybrid (5.6); amends the tree step's
extraction (a leaf call at the candidate leaf input of an uncreated pair of another label is a hidden call); restates
Spoof, the comparison scan Scan_I and the premises of Theorem RC (ii); absorbs delta_R in the salt term; and makes the
budget premise TB a cap on the experiment. **No figure moves**; every digit was recomputed and matches round 12's
(H4). Revision 7 has not been checked by anyone, and no human has checked any of it.

**A third part of revision 7** (section 19, script `proof_e2_r13b.py`, output `proof_e2_r13b.out`, made together with
the second parts of `PROOF-E2.md` revision 13 and `PROOF-E2-QROM.md` revision 11) answers the ninth internal check
(`PROOF-E2-CHECK9.md`), which examined revision 7 with those two revisions: no break, no wrong figure, the projected
mass argument correct and complete up to its findings, every digit reproduced independently. Its findings for this
note: the budget cap TB exists only in the analysis experiment, so Lemma W did not carry it to real wallets (a gap; its
firing is now **charged**, eps_TB <= 2^(-1242.8 N_A) at budget I and 2^(-1138.8 N_A) at budget II, instead of being
called a liveness loss); the cap N_X was justified only for the comparison run, not for the unhalted reference run
(unclear; N_X is now **a rule of every run**); two sentences of 5.5 and 5.6 were wrong as worded (an unheld slot is
uniform for V in Good', not unconditionally; Coinc' lies in B_treeown+ or not Good', not in B_treeown+ alone); what
the toys of `proof_e2_e2e7.py` can detect; stale wording in the header and section 7. **No figure moves.** The third
part has not been checked by anyone, and no human has checked any of it.

**Revision 8** (kept as `PROOF-E2-E2E-r8.md`; section 20, script `proof_e2_e2e8.py`, output `proof_e2_e2e8.out`, made together with
`PROOF-E2-QROM.md` revision 12) answers the recovery and TB items of external review round 13, which
examined revision 7 (all three parts) with `PROOF-E2.md` revision 13 and `PROOF-E2-QROM.md` revision 11. Its verdicts:
main theorem **conditional GO** under pre-opening transcript determination of body* (premise TV as quantified does not
give it; `PROOF-E2.md` owns that item); Theorem F **GO**; recovery **GO for RC(i)** and **quantitative GO for RC(ii)
and the recovery part of Lemma BB with local edits**; end to end **NO-GO** (ledger, Bitcoin binding, device). Revision
8 makes those edits: the TB charge rests on a **prefix event** (stop at setup completion or at the K-th candidate
evaluation, K = 14 N_A; a repeated public seed in the prefix is the capped experiment's failure of premise R; until a
repeat the candidates couple to fresh salts), and the birthday allowance that revision 7 applied to the uncapped run is
removed; revision 7's exponent -1242.803 did not follow from its own union bound (the union gives -1242.8027 per N_A),
and a **sharper bound is proved** instead, eps_TB <= 2^(-1243.252 N_A) (budget I) and 2^(-1139.252 N_A) (budget II),
which implies the printed 2^(-1242.803 N_A) and 2^(-1138.803 N_A); eps_TB is written in the uncapped display of Theorem
RC (ii) and inside the square root of 3.3; the salt restriction is kept in every mass term that uses m, with the domain
weights stated; Lemma DP's post-issuance rule names unheld slots of other labels; the absorption ratio is "less than
0.33333340"; "freezes the coin for good" becomes "leaves no eligible epoch for this restore"; 6.4 says where the generic
content-binding bound stops certifying the per-query criterion (near 2^109). **No printed recovery digit moves.**
Revision 8 has not been checked by anyone, and no human has checked any of it.

**A second part of revision 8** (section 21, script `proof_e2_r14b.py`, output `proof_e2_r14b.out`, made together with
the second parts of `PROOF-E2.md` revision 14 and `PROOF-E2-QROM.md` revision 12) answers the tenth internal check
(`PROOF-E2-CHECK10.md`: no break, no wrong figure). Its findings for this note: revision 8 never stated premise TD,
though Lemma BB, 3.3 and the composed figures are re-counts of Theorem 1-Q', which `PROOF-E2.md` revision 14 made
conditional on TD (an error; 3.3, 5.6, 5.7, 6.1 and section 7 now state the condition, with TV with CB as the second
sufficient premise that the main note's second part proves in draft); 3.4 item 2 and a parenthetical of 3.3 still
applied delta_R to the uncapped run (a gap of justification; the statement is true through the prefix event, which
they now cite); the X1 toy's cap of 2A, the x = 13 evaluation point and the count of discards are stated precisely
(nits). **No figure moves.** The second part has not been checked by anyone, and no human has checked any of it.

**Revision 9** (this file; section 22, script `proof_e2_e2e9.py`, output `proof_e2_e2e9.out`; revision 8 is kept as
`PROOF-E2-E2E-r8.md`) answers the items of external review round 14 that concern this note. Round 14 examined
`PROOF-E2.md` revision 14, `PROOF-E2-QROM.md` revision 12 and this note's revision 8 (both parts). Its verdicts: main
theorem **conditional GO** with the release-frozen P predicate carried through the hybrids; Theorem F **GO**; recovery
**GO for RC(i) and the quantitative RC(ii) bound**; end to end **NO-GO**. Revision 9 makes six edits. (1) The paragraph
of 5.5 step 2 on "literal" **mixed weights** is deleted, here and in `PROOF-E2-QROM.md` 9.7; both give instead the
**common-weight** argument: one weight omega_D = Pr_Ref[w in D | Good', sigma] per domain, Corollary P''s conditional
bound c_D / (N - J + 1) times Pr[Good' | sigma] <= (N - J + 1) / N for the non-branch domains, c_D / N given Good' for
the branch domain, so mu_k^Gamma <= N_A 2^-n. (2) 3.3 calls Rep_K an **upper bound** on the capped experiment's failure
of premise R. (3) 5.5 bounds **Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]** by the fresh-salt coupling directly,
without conditioning on no repeat. (4) The per-root liveness figure of 5.6 reads "approximately 2^-185.39 / 2^-169.39",
with the outward-rounded bounds 2^-185.38 / 2^-169.38; three other prints of the same quantity are rounded outward.
(5) 6.4 drops the sentence that made a second preimage of one node supply a different body, states the last certified
integer **Q = 2^109 - 3** for 2^16 targets (of the binding term alone), requires any explicit binding allowance to fit in the same Q 2^-128 budget,
and names the witness commitment as a 32-byte double SHA-256. (6) Following `PROOF-E2.md` revision 15 and
`PROOF-E2-QROM.md` revision 13, the bounds of 3.3, Lemma BB (5.6), 5.7, 6.1 and section 7 are restated for the
**internal event Fork_P** (section 1): they bound (BAD or Spoof) and not Fork_P with no ledger premise, and hence
(BAD or Spoof) and not Fork and LP (Lemma FP); Theorem RC uses no ledger premise. **No figure moves.** Revision 9's
first part was checked once internally (`PROOF-E2-CHECK11.md`: no break), and no human has checked any of it.

**Revision 10** (this file; section 24, script `proof_e2_r16.py`, output `proof_e2_r16.out`; revision 9 with its second
part kept as `PROOF-E2-E2E-r9.md`; made with `PROOF-E2.md` revision 16 and `PROOF-E2-QROM.md` revision 14) answers the
items of external review round 15 that concern this note. Round 15 examined revision 9 (both parts) with `PROOF-E2.md`
revision 15 and `PROOF-E2-QROM.md` revision 13. Its verdicts: main theorem **GO** under its model
for the internal not Fork_P bound and the semantic joint bound with LP0; Theorem F **GO**; recovery **GO** for RC
provenance and its quantitative Spoof bound (discovery and post-loss spending liveness separate); end to end **NO-GO**
for an unconditional claim (hash components meet the per-query criterion; ledger, binding and device obligations
unpriced); no further blocking mathematical step. Revision 10 makes four expository edits. (1) 6.1 no longer divides
B_comb(Q) alone by Pr[not Fork]: **Pr[BAD | not Fork] <= (B_comb(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]** for
positive Pr[not Fork], since perfect agreement with the final chain can coexist with a late verdict; 6.2 says that its
eps_av and eps_bind cover not LP0. (2) 5.5's common-weight argument uses the actual j = j(sigma) in both normalization
factors, and J only for the birthday estimate. (3) 5.5's sentence on two restores binding the same X is qualified: X
on chain, the pair in the scan range, and the uniqueness tests passed. (4) 6.4 says that the content-binding
crossovers are those of a fixed-target estimate, and that pricing CB for adversarially chosen headers and valid
bodies needs a reduction through the BIP 141 witness commitment (open). Section 7's public status line follows round
15. **No figure moves.** Revision 10 has not been checked by anyone, and no human has checked any of it.

**A second part of revision 9** (section 23, script `proof_e2_r15b.py`, output `proof_e2_r15b.out`; made with the second
parts of `PROOF-E2.md` revision 15 and `PROOF-E2-QROM.md` revision 13) answers check 11's points on this note. (1) 3.1's
admissible class now names what Fork_P reads (block publication events with their times, honest validators' verdicts
with their times and prefixes, the signer's header views) and says that **BAD and not Fork_P** are admissible
(finding 6). (2) Lemma IA's sketch (6.4) ends on Fork_P(rho_g) of the release-frozen view, and on Fork(rho_g) on LP0,
with bodies published strictly before the release (finding 5). (3) 6.4 no longer calls the end of the certified range
"slightly below 2^109 - 3": with the composed hash bound added to the generic binding bound, the real crossover is
2^(109 - 1.672e-13) (I) and 2^(109 - 4.274e-11) (II), and the last certified integer lies about 2^66.03 (I) and
2^74.03 (II) below 2^109; 2^109 - 3 is the binding term's own limit, and the status rows say so (finding 7, G3).
Revision 9's first part is kept as `PROOF-E2-E2E-r9-part1.md`. **No figure of a bound moves.** The second part has not
been checked by anyone, and no human has checked any of it.

Round 10's verdict on revision 4, for context: the theorem's own terms, **conditional GO retained**; Theorem F **"not
yet correct as written"** (no forgery found, arithmetic right; hypothesis, coupling, extraction and timing repairs
needed); **end to end NO-GO**: the recovery scan does not discharge DESC (a counterexample), the optional v2 form of
Lemma W is false under its written entropy premise, and recovery and ledger composition are incomplete. Statuses used
here: **proved in draft** (a proof is written here, checked by no one), **sketch** (the shape of the argument, steps
missing), **specification** (a design choice), **assumption** (stated, not provable), **withdrawn**, **not met**.

What this note claims (numbers from `proof_e2_e2e5.py`, output `proof_e2_e2e5.out`, for the final pass
`proof_e2_r11b.out`, for revision 6 `proof_e2_e2e6.out`, for revision 7 `proof_e2_e2e7.out` and `proof_e2_r13b.out`,
for revision 8 `proof_e2_e2e8.out`, and for revision 9 `proof_e2_e2e9.out`; earlier figures from
`proof_e2_e2e3.out`, `proof_e2_r10.out`, `proof_e2_e2e.out` and `proof_e2_r8.out`):

- **(a) Wallet root and derivation: specification** (section 2). A 40-byte root computed once from entropy inputs
  with at least k_in = 320 bits of min-entropy, under assumption A_ent; a versioned 32-word backup; one derivation
  function. **Revision 5:** the address secret's label now includes the address's birth (e_0, pcode, chain variant),
  rule RC0 (2.3, 5.4); no on-chain byte changes.
- **(b) Lemma W: proved in draft** (section 3). Revision 5 rewrites step 5 through the step-4 coupled query x' (the
  round-10 repair); the v1 sum form and its figures are unchanged. **Revision 4's v2 form and the max form are
  withdrawn** under A_ent as stated (the reviewer's counterexample: real 2^-289 against about 2^-315 claimed; a toy
  where the max form fails, 23/128 > 1/8); v2 is restated with N_W kept in the source-input term, and both old forms
  are restated under a stronger pointwise premise A_ent^pw. Composed with the single-chain D40 bound at
  s = k_in = 320: **2^-23.973593 (budget I) and 2^-15.974477 (budget II) at Q = 2^128** for revision 4's design (the
  round-9 reviewer's recomputation); with revision 5's birth binding (Lemma BB's re-count), the recovery event Spoof
  and Theorem F's terminal calls charged, **2^-23.972237 and 2^-15.974472**; max log2 B(Q)/Q = -151.972 / ≈ -137.0;
  criterion met.
- **(c) F3 fallback: Theorem F repaired, figures unchanged** (section 4). Revision 5 writes out the
  independent-coordinate coupling behind Lemma F-L, adds the policy premise W10-F3 (no choice may depend on an
  unreleased F3 value; the reviewer's counterexample gives a hit probability 3/(2N) instead of 1/N), makes the
  randomised target a consistent programming, fixes Lemma S''s domain, makes every key's extraction use a chain of
  positive length (checksum chain k = 80), and states the theorem for a terminal verification with the signing
  history fixed, charging its V_F = 1,237 calls (the draft said 1,236 and missed the intent hash; check 7B):
  **Pr[Forge] <= B_F(Q + V_F)**, still **2^-59.46 at Q = 2^128 and 2^-185 (I) / 2^-169 (II) at Q = 1**, criterion met.
  F3 stays a **stateful** fallback under A_dev. **Revision 6 (round 11: "GO after local corrections"):** Lemma H is
  applied before any programming and the digest is programmed only in the fully masked game; the mass factorization,
  the search targets and the withdrawal order are explicit; freshness is defined exactly, and the bound also covers
  Forge^acc, a spend whose intent was not signed when it was accepted (4.7); figures unchanged.
- **(d) Recovery: specification and a recovery theorem proved in draft** (section 5). The round-10 attack (the attacker
  funds A' = Branch40(Leaf40(0xC6, G || le24(90) || pcode), B) with the public anchor G of an unfunded genuine address
  of birth 100; the restored scan adopts A'; its release of g_12 opens epoch 102 of A) is written out and runs at full
  size (V1). **Repair: birth binding (RC0).** With the birth in the secret label, a program built from public anchors
  with another birth matches nothing the restored wallet computes, so **Theorem RC: RecoveredDesc = OriginallyIssuedDesc
  for every label the scan binds, except on an event Spoof**. **Revision 6 (round 11):** the Spoof bound now charges
  the events its proof stops on, so it is **about 2^-161 (I) / 2^-137 (II) at Q = 1** (the salt allowance; proof costs,
  not spoofing estimates) and **≈ 2^-30 / 2^-22 at Q = 2^128**, max log2(Pr/Q) -158.0 / ≈ -137.0 (criterion
  met); revision 5's 2^-222.5 / 2^-214.5 at Q = 1 is withdrawn as an unconditional bound. **Revision 7 (round 12):** Lemma H is projected on Gamma and its masses and the Spoof term are bounded through an unhalted issued-only reference run with two branch tables, instead of claiming that unheld slots stay independent of the adversary after an issuance; same digits. Lemma BB carries Theorem 1-Q' to birth-bound secrets by a re-count (headline
  +0.0014 bit at budget I), with the restore scan's tree values handled by the pool coupling Lemma DP (revision 6;
  without it budget II would fail, -122.54); a slot coupling that a first draft of revision 5 said left every constant
  unchanged doubles one per-call mass once the restore scan is counted, and is not used (5.6). Outstanding records are excluded by a rule W1' and a first restored epoch e_R, under a
  network premise NV(W); RC2 is aligned with A_dev (one active device per root); section 5.7 proves in draft that the
  recovery trace satisfies the main theorem's premises, under A_dev and NV(W). **What a restore recovers (final pass,
  check 7B finding 4):** only coins of addresses whose delayed-path window is still open, since RC6 forbids the
  fallback after a restore. The window is L P_alpha blocks from birth: **42.6 days at Lambda = 1, P = 6 and 10.6 days
  at Lambda = 4, P = 6** (up to 2.8 years at P = 144); a restore after that window leaves no eligible epoch for this
  restore for that address's coins, late payments included (revision 8: judged from the current restore tip only). A sweep rule (RC8) keeps half a window at a loss only for coins that met its age invariant at
  the loss (late deposits and reorganised sweeps can violate it; revision 7, second and third parts); liveness after a
  restore is still not proved. **Revision 7, third part (check 9):** the analysis cap TB is charged (eps_TB, 5.6
  item 4) and N_X is a rule of every run (5.5); no digit moves.
- **(e) ML-DSA: corrected in revision 3** (section 4.2, 4.3); unchanged.
- **(f) Ledger: assumption** (section 6). Revision 5 corrects the wording about Fork: it is **redefined** with the
  first valid published body (not merely enlarged), body availability (AV) and content binding (CB) are separate
  premises, and only under both is Fork a reorganisation or an eclipse (Fact F2 of `PROOF-E2.md` 2.2). **Revision 6:**
  every bound here is on the joint probability Pr[BAD and not Fork]; revision 5's sentence that read as a conditional
  probability is withdrawn, and 6.1 says what Pr[BAD | not Fork] or an unconditional Pr[BAD] would need. **Second part
  of revision 8:** every bound of this note that rests on Theorem 1-Q' (Lemma BB, 3.3, the composed figures) is
  conditional on premise TD, or TV with CB, of `PROOF-E2.md` 2.2 (6.1). **Revision 9 (external review round 14):**
  following `PROOF-E2.md` revision 15, those bounds are restated for the internal event Fork_P (the final chain against
  the release-frozen views; section 1): Pr[(BAD or Spoof) and not Fork_P] <= the bound with no ledger premise, hence
  Pr[(BAD or Spoof) and not Fork and LP] <= the same bound by Lemma FP; Pr[Fork or not LP0] is not bounded (6.1).
- **(g) End to end: still not established** (section 7).

## 1. Notation and the criterion

`PROOF-E2.md` (revision 10, the one round 10 reviewed; revision 11 for Fork, AV, CB and the DESC wording; revision 12
for Lemma K(b), the ledger statement and the reorganisation rule of its 1.8) and `PROOF-E2-QROM.md` (revision 8;
revision 10's section 9.7 for birth binding and Lemma DP) give the specification, the model and
the bounds used here. SH(d, m, n) is the first n bytes of SHAKE256(byte(len(d)) || d || m).
B_E2(Q) is the whole displayed bound of Theorem 1-Q (SP) or 1-Q' (AC) for format D40 at n_v = 40, constants
included, with Adv_fb^Q kept apart. **Q counts every oracle call made by anyone other than the owner** (the
adversary's quantum calls and the validators' and relays' classical calls; `PROOF-E2-QROM.md` section 0). Budget I:
N_A = 2^32 (sum of address caps assigned at setup), N_T' = 2^36 tree-hash evaluations, N_I = 2^40 intents; budget II:
2^40, 2^44, 2^44. N_W wallets: 2^32 with budget I, 2^40 with budget II. N_fb, the number of F3 leaves, is at most
N_T' (one per candidate). Revision 5 adds N_beta, the number of births per label fixed at setup (2.3, RC0):
N_beta <= 2^20 x 44 = 2^25.46, and N_X <= 2^40, the number of distinct D40 programs that restore scans compare, over
**every chain view any scan reads** (blocks later reorganised away included; final pass, check 7B finding 7; 5.5).

**Per-query criterion:** B(Q) <= Q 2^-128 for every 1 <= Q <= 2^128. Every bound here is built from polynomials in Q
with nonnegative coefficients by square roots, sums, products and squares, so log2(B(Q)/Q) is convex in log2 Q and
the endpoints decide (`PROOF-E2-QROM.md` section 6; each script also checks convexity on a grid).

*Fork_P and LP (revision 9; the definitions are those of `PROOF-E2.md` 2.2, revision 15).* **Fork_P** is the internal
fork event: at some release rho, the final chain differs, at a height up to the end of the released epoch, from the
release-frozen view P_rho (the signer's header view at tau_rho, with the bodies selected from the publications and
verdicts strictly before tau_rho; another header, another body or a placeholder). It is computed from each
experiment's own transcript, verdicts included, so it is decided by classical registers in E_real, E_ideal,
E_ideal^TB and in every auxiliary, masked, pool and reference run of this note. **LP0** is the event that at every
release and every height of its view premise TD's condition holds, or TV with local CB holds; **LP** = LP0 and AV.
**Lemma FP** (`PROOF-E2.md` 2.2, proved in draft): on real traces in LP0, Fork_P = Fork. E_real, E_ideal and E_ideal^TB
are real traces in that sense (the honest validators query the same oracle as everyone; E_ideal changes only the Der
values and E_ideal^TB only stops the setup early); the auxiliary run Aux', the masked run M, the reference run Ref, the
pool run and Lemma W's simulated run are not. So every bound of this note is proved for Fork_P and read for Fork only
on LP, run by run: an event E and not Fork and LP lies in E and not Fork_P.

*Rounding (third part of revision 6, check 8 finding 5).* Exponents are rounded to the printed number of decimals. At
budget II the maximum of log2(B/Q) of every bound composed here sits at Q = 1, set by the salt allowance
N_A^3 2^-257 = 2^-137, and the other terms push it slightly **above** -137 (for example -136.999999997 for the adopted
composed bound; at budget I, 2^-160.999999178 at Q = 1). So "-137.000", "2^-137.0" and "2^-161.0" at Q = 1 are
nearest roundings that fall below the exact value by less than 1e-6 bit; read them as "≈", which this revision writes
where the current claims are stated (`proof_e2_r12b.out` P1 lists the exact values). No verdict depends on it.

The single-chain AC row (the 190.82 vB deployment) is the one composed below: B_E2(2^128) = 2^-24.529242 (I) and
2^-16.530315 (II). With revision 5's birth binding, Lemma BB (5.6) changes three counts of that theorem and adds Spoof,
and the same row becomes 2^-24.527598 (I) and 2^-16.530308 (II) (`proof_e2_e2e5.out` V5).

## 2. (a) Wallet root, backup and derivation (specification "QW1")

### 2.1 The root

- **R**: 40 bytes (s = 320 bits of output).
- **Generation:** R = SH("QW1/root", u || e, 40), with u the wallet's 16-byte tweak (16 zero bytes in v1) and
  e = e_1 || e_2 || ... the concatenated output of entropy sources, for example 64 bytes from the operating system and
  64 bytes of raw output from the signer's hardware noise source, optionally dice.
- **Assumption A_ent (revision 3, round-9 repair 1).**
  1. *Independence from the oracle.* The entropy inputs e_1, ..., e_{N_W} and the adversary's initial side
     information Z are sampled independently of the random oracle H. A source is a physical process; it does not
     query H. This clause is needed: a source uniform over many preimages of one fixed root R_0 has high min-entropy
     and a constant root (`proof_e2_e2e3.out` A7: 244 two-byte inputs, 7.93 bits, one root value, with SHAKE256 cut to
     one byte).
  2. *Entropy against the right side information.* For each wallet w, the probability of guessing e_w given Z, all
     tweaks and the other wallets' inputs (e_v, v != w) is at most 2^-k_in, with **k_in = 320**.
  3. *Not covered:* quantum side information correlated with a source. The natural statement uses the conditional
     quantum min-entropy, whose operational meaning is the optimal guessing probability (König, Renner and Schaffner,
     IEEE Transactions on Information Theory, 2009), together with a one-way to hiding lemma that allows quantum
     auxiliary input; we have not checked that form of the lemma, so this case is open.

  "At least two independent sources" is a policy that makes clause 2 plausible on real devices; it is not a theorem.
  **No single 256-bit generator state may produce e:** a NIST SP 800-90A DRBG has a security strength of at most
  256 bits, and Linux's getrandom output comes from a ChaCha20 generator with a 256-bit key; such a source contributes
  at most 256 bits. A_ent cannot be checked from outputs; it is an assumption on the device.
- **Assumption A_dev (devices and signing state; revision 4, check 6 findings 4 and 7).**
  1. *No live clone.* At any time at most one device that holds a given root acts on it (creates addresses, registers
     or signs); after a restore, no device that held the root before the restore acts again. Revision 5 (round 10,
     point b): RC2 now says the same thing as a rule, **one active device per root**; revision 4's RC2 allowed several
     devices with disjoint label ranges, which this clause does not allow.
  2. *No rollback or copy of signing state.* The non-volatile state that records which F3 keys have signed (RC5) is
     never restored to an earlier value or copied to another device.

  No rule can enforce A_dev: a device cannot observe another live device that holds the same root, and it cannot detect
  that its own non-volatile memory was rolled back (NIST SP 800-208 treats the same problem as a property of the
  cryptographic module). Like A_ent, A_dev is an assumption on the hardware and on how the owner handles it. It is
  used by Theorem F (4.7) and by the recovery theorems (5.5 to 5.7); Lemma W and the delayed-path theorems do not use
  it.
- **K0 (one use of the entropy input).** e is hashed once, under the domain QW1/root, and then erased. No other
  computation reads e, and no other input is ever evaluated under QW1/root. Lemma W counts the QW1/root inputs among
  the hidden points (3.2).
- **Not BIP-39.** BIP-39 mnemonics carry 128 to 256 bits of entropy; PBKDF2's 512-bit output adds none. The BIP-32
  path through a 256-bit key and chain code is not used for E2 secrets.

### 2.2 Backup encoding

| Format | Content | Length | Checksum |
|---|---|---|---|
| **QW1-32 (v1, default)** | version 1 (4 bits), then R (320 bits), then the checksum (28 bits): 352 bits | **32 words** of 11 bits | first 28 bits of SH("QW1/backup", m, 4), m = byte(1), 16 zero bytes, R |
| QW1-44 (v2, tweak mode) | version 2 (4 bits), R (320), u (128), checksum (32): 484 bits | 44 words | first 32 bits of SH("QW1/backup", m, 4), m = byte(2), u, R |
| QW1 machine form (v1 only) | bech32m (BIP-350), human-readable part "qw", data = byte(1) then R | 75 characters | bech32m's 6-character code |

(m is the concatenation of the listed fields.) The words index a 2048-word list; the algorithm is not BIP-39 (no
PBKDF2, a different checksum, and 32 or 44 words is not a BIP-39 length, so a BIP-39 tool rejects the backup). The
checksum detects a random error with probability 1 - 2^-28 (v1) or 1 - 2^-32 (v2), with no guaranteed error class
(`proof_e2_e2e.out` E5 samples 90,583 single-word substitutions and adjacent swaps, none undetected); bech32m's
guarantee applies to the 75-character machine form only. v1 has no passphrase. **The backup holds no creation
descriptors**; section 5 says what a restore does without them. It needs no other wallet data either: the birth
space and the label cap are constants of the version (2.3).

### 2.3 The derivation function

    Der(d, lambda) = SH(d, byte(ver) || u (16) || R (40) || lambda, out_len(d)),   d in the set D_QW1 below,

with ver the backup version, u = 16 zero bytes in v1 and the stored public tweak in v2, and lambda a label of fixed
length per domain d.

| Domain d | Label lambda (fixed length) | Output | Use |
|---|---|---|---|
| QW1/e2addr | le32(account), byte(c), le32(idx), **le24(e_0), byte(pcode), byte(vf)**: 14 bytes (revision 5; was 9) | 40 | t_alpha (n_v = 40), bound to its birth (RC0) |
| QW1/fbpub | account, c, idx, le32(cand): 13 bytes | 32 | public seed P of the fallback leaf (4.5) |
| QW1/fbsk | account, c, idx, cand, byte(o), le16(k): 16 bytes | 40 | fallback one-time key o, chain k |
| **QW1/fbrnd** (revision 3) | account, c, idx, cand, byte(o): 14 bytes | 40 | fallback randomiser R_o of one-time key o (4.5) |
| QW1/mldsa | account, c, idx, cand: 13 bytes | 40 | only for the ML-DSA variant F2 (4.3), not recommended |
| QW1/backup | none | 4 | checksum (2.2) |
| QW1/root | none; the message is u (16) \|\| e (at least 128 bytes) | 40 | the root R (2.1, K0) |

Every derivation input is 80 to 82 bytes (revision 5: QW1/e2addr grew from 77 to 82), one Keccak-f call; every QW1/root input is at least 153 bytes; the SH
framings of the domains are prefix-free, so inputs of different domains never coincide (`proof_e2_e2e3.out` A11).

**Birth binding (revision 5, rule RC0 of 5.4; round 10).** The birth of an address is beta = (e_0, pcode, vf): its
birth epoch, its pcode (hence the epoch period P_alpha, Lambda and the tier) and a variant byte vf (0x01: format D40,
single chain; 0x02: D40, two chains; other values reserved). t_alpha = Der("QW1/e2addr", account, c, idx, beta), so
every chain value of the address depends on its birth. The **birth space** is fixed for every wallet by the protocol
version, not per wallet (final pass, check 7B finding 5: the 32-word backup holds R only, so a restore must be able to
recompute the space without any other input): e_0 in [E_act(P), E_act(P) + 2^20) with **E_act(P) = floor(H_act / P)**,
H_act a constant of QW1 version 1 (the activation height of format D40) and P the epoch period named by the pcode;
every valid pcode (22 values); both variants; N_beta <= 2^20 x 44 = 2^25.46 births per label. 2^20 epochs are 119.6
years at P = 6, and the window fits the 24-bit e_0 field for any H_act below 94,371,840 (`proof_e2_r11b.out` C5). A
birth outside it is never issued and never recognised. **Label cap.** Likewise the labels a root may use are fixed by
the version: (account, c, idx) in a fixed lexicographic **index order**, the first **C_lab** of them (C_lab a constant
of QW1 version 1, for example 2^10). The population budgets bound N_A, the sum of the caps, so with one cap per root
budget I (N_A = 2^32) covers 2^32 / C_lab roots that hold E2 addresses; N_W in Lemma W counts every root and may be
larger, which only makes the seed term conservative. A root that needs more labels is a new root. The fallback labels (QW1/fbpub, fbsk, fbrnd)
are **not** birth-bound: B depends on (account, c, idx, cand) only (5.4 says why). No on-chain byte changes: the birth
is already in the leaf script.

Rules:

- **K1 (one reader).** R is read only by Der. Nothing else hashes, stores in a hot device, or exports R or a function
  of R computed outside D_QW1. No fingerprint of R: a wallet identifier is random, or a Der output.
- **K2 (no short intermediate).** Every secret is one Der call from R. No secret intermediate shorter than 320 bits
  exists (this withdraws, for E2, `spec.md` 10.1's split of a 64-byte account value into two 32-byte seeds).
- **K3 (distinct labels).** A label of a domain names one value of one purpose. Under W9 a discarded tree candidate
  is replaced by the next cand value, never by a reused label. Section 5 adds the recovery rules that make K3 hold
  across restores (RC0 to RC3): **no derivation label is reassigned to a different address or creation descriptor**;
  a restore recomputes labels, and under RC0 a recomputed label names the same birth, hence the same address.
- **K4 (domain separation).** Every SHAKE256 input evaluated by the wallet, the signer, validators or relays either
  uses the SH framing with a domain outside D_QW1, or has a length that no D_QW1 input has. F3 uses SH framing
  throughout. FIPS 204's raw SHAKE256 inputs matter only for F2.
- **K5 (tweak).** In v2, u is 16 random bytes drawn independently of R and stored in the backup. u = H(R) is not
  allowed: a public function of R common to all wallets is a fingerprint against which one guess of R is tested
  against every wallet at once. **Revision 6 (external review round 11):** for v2's smaller delta_seed the tweaks must
  be drawn uniformly and **independent of the entropy-input vector** (e_1, ..., e_{N_W}) and of Z, for example from a
  source that does not feed e; a tweak taken from the same generator output as e does not qualify, and then v2 keeps
  v1's allowance for the entropy pairs (3.1).
- **W6' (the end-to-end seed condition; `PROOF-E2.md` 1.6 states it beside W6).** Roots follow 2.1 to 2.3 (K0 to
  K5, A_ent with k_in >= 320). 24-word BIP-39 seeds (256 bits) are not enough for an E2 address that claims 128 bits
  end to end (3.3). The theorems' own terms still take t_alpha independent and uniform and exclude seed guessing (W6
  there); W6' is what Lemma W needs to remove that exclusion.

### 2.4 What the tweak buys

Without a tweak, one guess of R is tested against every wallet's public derived data: about sqrt(2^s / N_W) (2^112 /
2^108 at 256 bits and 2^32 / 2^40 wallets; 2^144 / 2^140 at 320 bits). With independent tweaks the root-domain target
count is the largest tweak multiplicity, 1 except with probability about N_W^2 2^-129. **Revision 5 (round 10):** the
tweak does not shrink the entropy-source term under A_ent as stated, because A_ent bounds an average guessing
probability and an adversary can pick, after seeing its side information, the one wallet whose input it learnt (3.2,
step 5); that term keeps the factor N_W. So at s = k_in = 256, v2 gives 2^34 (I) and 2^42 (II) at Q = 2^128, not
revision 4's 2^3 (`proof_e2_e2e5.out` V7), and at 320 bits it gives 2^-24.125560 / 2^-16.126493, slightly better than v1.
A tweak does not rescue 256 bits under the per-query criterion. At s = 320 the term is negligible either way.
**Recommendation: v1 (320 bits, no tweak) as the default.**

## 3. (b) Lemma W: from seed-derived values to the independent-uniform experiment

### 3.1 Statement. Status: proved in draft (revision 3 adds the four round-9 repairs; revision 5 rewrites step 5 and withdraws the v2 and max forms under A_ent; unchecked).

Setting. N_W wallets; wallet w has tweak u_w (zero in v1; independent uniform 16 bytes in v2), entropy input e_w
satisfying A_ent (2.1), and root R_w = SH("QW1/root", u_w || e_w, 40), computed with the same oracle H as everything
else. The honest population (wallets and signers) follows K0 to K5, the recovery policy of section 5, and the wallet
rules W0 to W10 of `PROOF-E2.md`, with every owner secret and every piece of post-quantum leaf data a Der value.
Validators and relays follow consensus. The adversary is the quantum adversary of `PROOF-E2.md` 2.3 and makes
q_D <= Q oracle calls (a parallel batch of k inputs counts as k calls).

- **E_real:** the E2 experiment with these derived values, one random oracle H for everyone.
- **E_ideal:** the same, except that every Der value (each wallet w, domain d, label lambda) is replaced by an
  independent uniform string of length out_len(d), drawn once and independent of the oracle; there are no roots.

**The event class (round-9 repair 3; the list completed in the second part of revision 9).** An event E is
**admissible** if it is decided by the final public classical transcript (the chain, the mempool history, every
released value, every block publication event with its time, and every honest validator's verdict with its time and
the prefix it judges), the adversary-accessible registers, the owner's state (its Der values, its own randomness and
the signer's header views, which are classical records of delivered messages), and H outside the D_QW1 domains.
BAD and not Fork_P are admissible: BAD is decided by the final chain and the owner's intents, keys and releases
(functions of Der values, owner randomness and H outside D_QW1); Fork_P is decided by the final chain, the signer's
header views and the publications and verdicts strictly before each release (`PROOF-E2.md` 2.2, revision 15), all in
the list above, and each verdict is the classical output of a validator that evaluates H only outside the D_QW1
domains (K4). The semantic Fork is admissible too (body* is decided by the same publications and by validity, a
function of the blocks and of H outside D_QW1), but the bounds that pass through Lemma W are the Fork_P bounds (3.3,
5.6, 5.7). (Revision 9's first part and earlier named the semantic Fork here, with a list that did not name verdicts,
publication times or header views; second part of revision 9, internal check 11 finding 6.) Revision 2 stated
the lemma for all events of the run; that was too broad (an event such as "R_1 starts with a zero byte" is not preserved by
the replacement of the roots).

**Lemma W.** For every admissible event E:

    Pr_real[E] <= ( sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed) )^2 + delta_seed            (quantum)
    Pr_real[E] <= Pr_ideal[E] + q_D eps_seed + delta_seed                                  (classical calls only)

    v1: eps_seed = N_W (2^-s + 2^-k_in),                    delta_seed = N_W^2 (2^-(s+1) + 2^-(k_in+1))
    v2: eps_seed = N_W 2^-k_in + mult 2^-s,  mult = 1 + N_W^2 2^-129,
        delta_seed = N_W^2 (2^-(s+129) + 2^-(k_in+129))  if the tweaks are independent of the entropy inputs (K5),
        delta_seed = N_W^2 (2^-(s+129) + 2^-(k_in+1))    otherwise (v1's allowance for the entropy pairs)

**v2 wording (revision 6, external review round 11).** mult = 1 + N_W^2 2^-129 is **an upper bound on the expected
largest tweak multiplicity** E[max_t #{w : u_w = t}], not its value: the largest multiplicity is at most 1 plus the
number of colliding pairs, whose expectation is (N_W choose 2) 2^-128 for independent uniform 16-byte tweaks
(`proof_e2_r12.out` H7 checks the inequality exactly on small tweak spaces). The entropy part of v2's delta_seed
multiplies a tweak collision (2^-128) by an entropy collision (at most 2^-k_in), which is valid only if the tweaks are
drawn independently of the entropy-input vector; with a tweak taken from the entropy (H7's toy: u = e mod 2) the joint
collision has the probability of the entropy collision alone. Without that independence v2 uses v1's term
N_W^2 2^-(k_in+1); at s = k_in = 320 this changes no printed digit (2^-24.125560 / 2^-16.126493 at Q = 2^128 either
way, H7). v1, the default, is unaffected.

Revision 2's factor 1 / (1 - delta_seed) is gone: the projected conditioning of step 6 makes the statement exact.

**Withdrawn in revision 5 (round 10).** Revisions 3 and 4 also stated (i) a v2 form eps_seed = mult (2^-s + 2^-k_in),
with the tweak multiplicity on the entropy term too, and (ii) a "max form" eps_seed = N_W max(2^-s, 2^-k_in). Both are
**false under A_ent as written**, because A_ent clause 2 bounds an average guessing probability, and an adversary
chooses its query after seeing its side information. (i) The reviewer's counterexample: N_W = 2^32 wallets with
independent 330-bit inputs, each disclosed to the adversary with probability 2^-321; every wallet meets clause 2 with
k_in = 320, yet with two calls the adversary outputs a derived value of some wallet with probability 2^-289.00, while
form (i) bounds it by 2^-314.53 (our count; the reviewer wrote "about 2^-315"); the v2 form above gives 2^-284.00
(`proof_e2_e2e5.out` V7). (ii) The reviewer's toy: one wallet, 16 inputs, root space 8, input revealed with
probability 1/16: the guessing probability is 31/256 < 1/8, but the adaptive strategy (query the root input if
revealed, else guess the root) hits S with probability 23/128 > 1/8 = max(2^-s, 2^-k_in); the sum form, 63/256,
holds. **Both forms hold under a stronger premise A_ent^pw (pointwise):** for every value of (Z, the tweaks, the other
wallets' inputs), the probability of guessing e_w is at most 2^-k_in. Under A_ent^pw the bound of step 5 holds
conditionally on the view, and the max over the two domains can be taken view by view. A_ent^pw is not adopted: it is
harder to argue for real devices, and no headline uses it.

### 3.2 Proof

**Step 0 (the distinctness event).** G_seed: the pairs (u_w, e_w) are pairwise distinct and the pairs (u_w, R_w) are
pairwise distinct. Write **p = Pr[G_seed]**. By A_ent clause 2 the first fails with probability at most
N_W^2 2^-(k_in+1) (v1); given the first, the roots are H at distinct points, so the second fails with probability at
most N_W^2 2^-(s+1). In v2 (revision 6 wording) the second needs a tweak collision too, at most N_W^2 2^-(s+129)
because H is independent of the tweaks; the first is at most N_W^2 2^-(k_in+129) when the tweaks are independent of the
entropy-input vector (K5), and N_W^2 2^-(k_in+1) otherwise. Hence 1 - p <= delta_seed in both versions. On G_seed, K3
and distinct (u, R) pairs make every honest derivation input distinct.

**Step 1 (oracle-algorithm form).** Write E_real as an oracle algorithm A whose input z holds the whole function H,
all honest randomness, the entropy inputs, the roots, the tweaks and Z. Honest parties evaluate hashes classically
from z; the only oracle calls are the adversary's q_D calls. This is the same experiment, because honest evaluations
are classical and agree with H.

**Step 2 (the hidden set).** S is the union of the root inputs ("QW1/root", u_w || e_w) and of every input of a
derivation domain of D_QW1 whose (u, R) fields equal (u_w, R_w) for some w (all labels, used or not). G equals H
outside S and is an independent uniform function on S. The one-way to hiding lemma of Ambainis, Hamburg and Unruh
(CRYPTO 2019, "Quantum security proofs using semi-classical oracles", Theorem 3) holds for arbitrary joint
distributions of (S, G, H, z) and for non-unitary oracle algorithms, and gives
|sqrt(P_left) - sqrt(P_right)| <= 2 d sqrt(P_guess) with P_guess measured in the run with G and d <= q_D (query depth,
at most the number of calls after sequentialising). We apply it to the joint distribution **conditioned on G_seed**,
which the theorem allows: P_left|G = Pr[E | G_seed] in A^H, P_right|G = Pr[E | G_seed] in A^G, and P_guess|G the
probability that a uniformly chosen adversary call of the G-run, measured, lies in S, given G_seed. (The ePrint copy
of the paper answered 403 to us again; the round-9 reviewer obtained an author-hosted copy and confirmed these
features: arbitrary joint distributions, non-unitary algorithm, P_guess in the G-run, d <= q_D.)

**Step 3 (restricted independence and the simulation relation; repair 3).** Revision 2 said the honest derivation
values are "independent of everything else in z"; that is false, since z holds the whole H. The claim we use is this.
Let Sim be the procedure that, given (G, D, rho, u, Z) with D a table of values indexed by (w, d, lambda), runs the
adversary with oracle G, runs the owner with D as its Der values and G for every other hash, and runs validators and
relays with G. In the G-run:

- the adversary's oracle is G;
- the owner reads e only to compute R (K0) and R only through Der (K1), so it reads the table
  D_run(w, d, lambda) = H(d, ver, u_w, R_w, lambda), and evaluates every other hash outside the D_QW1 domains (K4),
  where G = H;
- validators and relays evaluate only outside the D_QW1 domains (K4), where G = H.

So the G-run's public transcript, adversary-accessible registers, owner values and validators' results are exactly
Sim(G, D_run, rho, u, Z), and Sim reads neither the entropy inputs nor the roots. The independence we use is
conditional (revision 4, check 6 finding 9): **given (G, rho, u, Z, (e_w), (R_w)) with G_seed holding, D_run is a
family of independent uniform strings.** Reasons: given those values the derivation points are fixed and pairwise
distinct (distinct (u, R) pairs, K3); they lie in S and in domains separate from QW1/root, so H there is independent of
H at the root inputs, hence of the root values; G on S is independent of H on S by construction; and H is independent
of (e, Z) by A_ent clause 1. Without G_seed the same holds up to the pattern of equal entries of D_run (two wallets with
equal (u, R) get equal tables), and given that pattern the common values are still uniform.

**Step 4 (coupling with the ideal experiment; revision 4).** E_ideal is Sim(H', D', rho, u, Z) with H' a uniform
function and D' an independent uniform table. Define, on the probability space of the G-run, **D' = D_run on G_seed and
D' = a fresh independent uniform table off G_seed.** By step 3, given (G, rho, u, Z, e, R) the table D' is uniform in
both cases, so D' is uniform and independent of (G, rho, u, Z), and (G, D', rho, u, Z) has the law of the ideal inputs
(G is a uniform function independent of (rho, u, Z): it equals H outside S and is fresh on S, and H is independent of
(e, Z) by A_ent clause 1). On G_seed, Sim(G, D_run, ...) = Sim(G, D', ...). An admissible event E is a function of
Sim's output, so

    p P_right|G = Pr_G[E and G_seed] = Pr[E(Sim(G, D', rho, u, Z)) and G_seed] <= Pr_ideal[E].

That inequality is all step 6 uses. **Revision 3 claimed more, and it was false in tweak mode:** it said G_seed is
independent of (G, D_run, rho, u, Z) and concluded P_right|G = Pr_ideal[E]. In v2, G_seed asks that the pairs
(u_w, e_w) and (u_w, R_w) be distinct, which wallets with different tweaks satisfy automatically, so G_seed depends on
the public tweaks u. The sixth check's exact toy (two wallets, tweak space 2, entropy space 4, root space 4) gives
p = 25/32 and, for the admissible event "u_1 = u_2", Pr[E | G_seed] = 9/25 against Pr_ideal[E] = 1/2, while
p Pr[E | G_seed] = 9/32 <= 1/2 as the coupling says (`proof_e2_check6.out` K6; `proof_e2_r10.out` W1 recomputes the
toy and checks the coupling exactly). In v1 (u = 0, the default) G_seed depends only on (e, R), and the equality also
holds when Z is independent of the entropy inputs; A_ent allows Z to be correlated with them, so revision 4 claims only
the inequality, in both modes. No figure moves.

**Step 5 (the guessing probability; rewritten in revision 5, round 10).** Revision 4 bounded Pr_G[x in S] by saying
that the adversary's state at the measured call is independent of the entropy inputs and of the roots, off G_seed
included. Off G_seed that claim has no support (the G-run is not an ideal run there), and the round-10 reviewer asked
for the step-4 coupling instead. Let x be the measured input of a uniformly chosen adversary call in the G-run, and
**x' the measured input of the same call in Sim(G, D', rho, u, Z)**, with D' the coupled table of step 4. On G_seed the
two runs are the same run, so x = x' there, and

    p P_guess|G = Pr[G_seed and x in S] = Pr[G_seed and x' in S] <= Pr[x' in S].

x' is a randomised function of (G, D', rho, u, Z) alone. The triple (G, D', rho) is **conditionally independent of
(e, R) given (u, Z)** (final pass, check 7B finding 9: the draft wrote "given (e, R, u, Z), (G, D', rho) is
independent of (e, R)", which is not the statement used): rho by construction; G because H is independent of e (A_ent clause 1) and the roots are H at the root inputs
only, so H outside the root inputs is uniform whatever (e, R) is, and G (H outside S, fresh on S) is then a uniform
function; D' by step 4 (uniform given (G, rho, u, Z, e, R)). So x' depends on the entropy inputs and roots only
through (u, Z). x' lies in exactly one domain:

- **a QW1/root input** is in S only if it equals ("QW1/root", u_w || e_w) for some w. For each w that is a guess of
  e_w from (u, Z) and independent randomness, so at most 2^-k_in by A_ent clause 2; over all wallets at most
  **N_W 2^-k_in**. The tweak does not reduce this term under A_ent: its bound is an average, and an adversary that
  learnt one wallet's input from Z picks that wallet (the counterexample in 3.1).
- **a derivation input** with tweak field u(x') and root field r is in S only if r = R_w for some w with
  u_w = u(x'). Given (e, u, Z) each R_w is H at its root input, uniform and independent of (G, D', rho), so the
  probability is at most E[#{w : u_w = u(x')}] 2^-s <= **mult 2^-s**, with mult = N_W in v1 and, in v2,
  1 + N_W^2 2^-129, an upper bound on the expected largest tweak multiplicity (the adversary may pick the most frequent
  tweak; #{w : u_w = u(x')} never exceeds the largest multiplicity).

Hence **p P_guess|G <= Pr[x' in S] <= N_W 2^-k_in + mult 2^-s = eps_seed**; in v1 that is the reviewer's
N_W 2^-k_in + N_W 2^-s, and every figure of 3.3 is unchanged. (`proof_e2_e2e5.out` V7 checks the final inequality
exactly on a toy with two wallets, entropy space 16 and root space 16, over every one-call strategy: worst 225/2048
against the bound 1/4.) Revision 4's sentence "Pr_G[x in S] <= mult max(2^-s, 2^-k_in)" is withdrawn with the max form
(3.1).

**Step 6 (projected conditioning; repair 2).** Multiply the conditioned inequality of step 2 by sqrt(p):

    sqrt(p P_left|G) <= sqrt(p P_right|G) + 2 q_D sqrt(p P_guess|G) <= sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed).

Since A^H on G_seed is E_real on G_seed, Pr_real[E] <= p P_left|G + (1 - p) <= (sqrt(Pr_ideal[E]) + 2 q_D
sqrt(eps_seed))^2 + delta_seed. For classical adversaries, A^H and A^G conditioned on G_seed agree until a call hits S,
so P_left|G <= P_right|G + q_D P_guess|G; multiplying by p gives the classical form. QED.

**What the lemma covers (the round-8 list).** Shared seed across children: S holds every label of every root, so one
hybrid replaces all children at once. Adaptive creation: the ideal table is drawn for every label up front, and the
owner's later choices (which index to create, e_0, P) read no hidden value (W10). Distinct labels: K3, and RC1 to RC3
across restores. Public fallback data from the same root: the public seed P and, after signing, the randomiser R_o are
Der values; their testability against a guessed root is what 2 q_D sqrt(eps_seed) pays for. Root generation through
the oracle: the root inputs are in S. Domain separation: K4. Seed collisions: delta_seed. Query accounting: only the
adversary's calls are counted (q_D <= Q). **Not covered:** side channels, fault attacks, a broken source (A_ent),
quantum side information on the source, implementation bugs, the hardware's key storage.

### 3.3 Composition with Theorem 1-Q', Theorem F and the recovery event (repair 4; revision 5 adds birth binding)

**Every bound of this section is on the internal event Fork_P, with no ledger premise (revision 9, external review
round 14).** `PROOF-E2.md` revision 15 and `PROOF-E2-QROM.md` revision 13 prove Theorems 1, 1-Q and 1-Q' as bounds on
Pr[BAD and not Fork_P] (section 1, "Fork_P and LP"); Lemma BB (5.6) and the composed figures below are re-counts of
Theorem 1-Q' and bound the same form. Each display is read twice: as written, for Fork_P with no premise; and, by
Lemma FP applied in E_real (a real trace), for the semantic Fork on LP:
Pr_real[(BAD or Spoof) and not Fork and LP] <= Pr_real[(BAD or Spoof) and not Fork_P]. Pr[Fork or not LP0] is not
bounded (6.1). (The second part of revision 8 made every bound here conditional on premise TD, or TV with CB, assumed
on every execution; that is the case where LP holds on every execution.)

E_ideal satisfies the hypotheses of Theorem 1-Q' except premise R (a): its failure, two equal candidate fallback-leaf
inputs, has probability **delta_R <= N_T'^2 2^-257** (3.4), and revision 2 did not charge it. So
Pr_ideal[BAD and not Fork_P] <= B_E2(Q) + delta_R + Adv_fb^Q, and with q_D <= Q:

    Pr_real[BAD and not Fork_P] <= ( sqrt( B_E2(Q) + delta_R + Adv_fb^Q ) + 2 Q sqrt(eps_seed) )^2 + delta_seed.

**Revision 5.** With birth binding, B_E2 is replaced by B_E2^BB of Lemma BB (5.6), whose displayed form already
includes the recovery event Spoof of Theorem RC (5.5), and Adv_fb^Q by Theorem F's B_F(Q + V_F) (4.7). The event
"(BAD or Spoof) and not Fork_P" is admissible (Spoof is decided by the chain views the scans read, which are public
transcript and owner state, and by the owner's Der values; Fork_P by the final chain, the signer's header views and
the publications and verdicts strictly before each release, which are public transcript and owner state; revision 9),
so Lemma W carries it in the same way. **Revision 8 (external review round 13):** B_E2^BB(Q) of 5.6 is proved in the
capped analysis experiment E_ideal^TB, while Lemma W relates real wallets to the uncapped E_ideal; the ideal
probability that enters Lemma W is therefore

    Pr_ideal[(BAD or Spoof) and not Fork_P] <= B_E2^BB(Q) + eps_TB + delta_R + B_F(Q + V_F),

and

    Pr_real[(BAD or Spoof) and not Fork_P] <= ( sqrt( B_E2^BB(Q) + eps_TB + delta_R + B_F(Q + V_F) ) + 2 Q sqrt(eps_seed) )^2
                                                                                          + delta_seed,

hence, by Lemma FP in E_real, the same bound on Pr_real[(BAD or Spoof) and not Fork and LP]; here
**eps_TB = Pr[TB_fire and not Rep_K] <= 2^(-1243.252 N_A) (budget I) and 2^(-1139.252 N_A) (budget II)** (5.6
item 4). Rep_K, a repeated public candidate seed among the first K = 14 N_A candidate evaluations, is an **upper bound
on the capped experiment's failure of premise R** (revision 9, external review round 14; revision 8 called Rep_K that
failure): a repeated seed is necessary for the failure, since distinct seeds give distinct candidate inputs (3.4 item
2), and the failure also needs the two candidates' fallback roots R_fb to match, so the failure lies in Rep_K and can
be strictly smaller. Rep_K is charged by the salt term inside B_E2^BB (5.5, premises of (ii)) and once more by the
delta_R term here, which bounds it: Pr[Rep_K] <= C(K, 2) 2^-256 <= N_T'^2 2^-257. (For revision 4's design in the
first display, delta_R bounds the repeated-seed event of the uncapped run through the same prefix route, as 3.4 item 2
now says: a repeat after the cap would need evaluation K + 1 without Rep_K, which is TB_fire and not Rep_K, so the
probability is at most C(K, 2) 2^-256 + eps_TB <= 2^-185.3852 (I) / 2^-169.3852 (II), below delta_R
(`proof_e2_r14b.out` E2; rounded outward in revision 9, `proof_e2_e2e9.out` Y3: revision 8 printed the nearest
roundings 2^-185.3853 / 2^-169.3853, which lie just below the value). Revision 8's first pass said "the at most N_T' candidates that the budget allows",
but the budget is not a cap on real wallets; check 10 finding 5.)
*Third part of revision 7 (check 9 finding 1), corrected:* it said that B_E2^BB(Q) "is read with eps_TB added" without
writing eps_TB in the display, and its eps_TB <= 2^(-1242.8 N_A) came from a derivation that applied the delta_R
allowance to the uncapped run, where seeds can repeat after the cap fired (round 13). No printed digit moves
(`proof_e2_e2e8.out` X4).

Single-chain D40, AC (`proof_e2_e2e3.out` A6 and `proof_e2_e2e5.out` V5; Adv_fb^Q either symbolic, set to 0, or
Theorem F of 4.7, which changes no printed digit):

| Root and form | Wallets (budget) | Bound at Q = 2^128 | Crossover | max log2(B/Q) | Verdict |
|---|---|---|---|---|---|
| s = k_in = 320, v1, sum form | 2^32 (I) | **2^-23.973593** | 2^139.9868 | -151.974 | met |
| s = k_in = 320, v1, sum form | 2^40 (II) | **2^-15.974477** | 2^135.9872 | ≈ -137.0 | met |
| **revision 5 design:** birth binding (Lemma BB re-count, 5.6), Spoof charged (5.5), Theorem F at Q + V_F, v1, sum form | 2^32 (I) / 2^40 (II) | **2^-23.972237 / 2^-15.974472** | 2^139.9861 / 2^135.9872 | -151.972 / ≈ -137.0 | met |
| not used: printed Theorem 1-Q' through Lemma BCP, Spoof (revision 6, charged) added outside the square root (5.6) | 2^32 / 2^40 | (2^-23.947031 / 2^-15.947898) | | (-151.947 / -136.0) | **not established for RC0** (Lemma BCP does not reach Lambda in the birth); revision 5 printed -137.000 with its withdrawn Spoof bound |
| not used: slot coupling through Lemma BCP, leaf mass 2 N_A, Spoof's charged events added outside (5.6) | 2^32 / 2^40 | (2^-23.829230 / 2^-15.830072) | | (-151.829 / -136.0) | **not established for RC0** (same reason) |
| s = k_in = 320, v1, max form | 2^32 / 2^40 | (2^-24.125560 / 2^-16.126493) | | | **withdrawn** under A_ent (3.1); holds under A_ent^pw |
| s = k_in = 320, v2 (revision 5 form) | 2^32 / 2^40 | 2^-24.125560 / 2^-16.126493 | | -152.126 / ≈ -137.0 | met |
| s = k_in = 256, v1 (revision 2, `proof_e2_r8.out` R2) | 2^32 / 2^40 | 2^35.0 / 2^43.0 | 2^110.5 / 2^106.5 | -93.0 / -85.0 | **not met** |
| s = k_in = 256, v2 (revision 5 form) | 2^32 / 2^40 | 2^34.0 / 2^42.0 | | -94.0 / -86.0 | **not met** (revision 4's 2^3.0 came from the withdrawn form) |

The first two rows are the round-9 reviewer's recomputation (-23.973593 / -15.974477), reproduced to six decimals;
they are the figures for revision 4's design (label-only address secrets). The third row is the design this revision
adopts: birth binding moves the headline by +0.001356 bit (I) and +0.000005 bit (II), through the chain-target count
m N_beta of Lemma BB's re-count (5.6); the recovery event Spoof and Theorem F's V_F = 1,237 terminal calls move no
printed digit. The next two rows are **not used and not established for RC0** (third part of revision 6, check 8
finding 4): both go through Lemma BCP, which does not reach RC0 with Lambda and the variant inside the birth (5.6,
"Alternatives not used"). Revision 5 printed them as valid with its withdrawn Spoof bound; recomputed with revision 6's
charged Spoof bound (`proof_e2_r12b.out` P2) their 2^128 digits do not move, and their maximum at budget II is
-135.999999998, not -137.000, because Spoof's salt allowance 2^-137 is added to the printed theorem's own. They are
kept, in parentheses, for the record. The v2 rows at 320 bits coincide with revision 4's max-form row by arithmetic
(N_W 2^-320 + 2^-320 against N_W 2^-320); they are not that form.
At Q = 1 the adopted bound is ≈ 2^-161.0 (I) and ≈ 2^-137.0 (II): exactly 2^-160.999999178 and 2^-136.999999997,
slightly above the rounded exponents (`proof_e2_r12b.out` P1; check 8 finding 5). With k_in = s the seed term alone meets the criterion exactly
when s >= 259 + log2 N_W (sum form; `proof_e2_r8.out` R2): 291 bits at 2^32 wallets, 299 at 2^40.

Classical Theorem 1 composes the same way: eps_cl + delta_R + q N_W (2^-s + 2^-k_in) + delta_seed,
whose seed terms are 2^-151.0 at q = 2^128, s = k_in = 320 and N_W = 2^40; the total is 2^-137.0, set by eps_cl's
salt term N_A^3 2^-257 (`proof_e2_r8.out` R3; delta_R is 2^-169 there). **That total is for revision 4's design**
(label-only secrets, no restore scan). **Under RC0 with a restore scan (third part of revision 6, check 8 finding 7)**
three counts change: N_T' must hold the scan's 2 N_A N_beta owner tree evaluations unless a classical analogue of
Lemma DP is written, J gains the factor N_beta, and Spoof is added. Two statements are available.
- *Proved in draft:* the quantum composed bound above also bounds classical adversaries (a classical call is a special
  case of a quantum one), so 2^-23.972237 (I) / 2^-15.974472 (II) at q = 2^128, max log2(B/q) -151.972 / ≈ -137.0,
  met.
- *Sketch (a conservative classical re-count, not written out as a proof):* every potential leaf value and root a tree
  target, J = N_A N_beta (L + K), the hidden-point mass N_A 2^-n per non-owner call, the Spoof union, the seed terms
  and delta_R (`proof_e2_r12b.out` P3). The tree term q (N_T' + 2 N_A N_beta) 2^-b dominates at q = 2^128:
  **2^-133.54 (I) and 2^-125.54 (II)**, above revision 4's 2^-137.0 at budget II; max log2(B/q) ≈ -161.0 / ≈ -137.0,
  at q = 1, met. The classical lazy-sampling step that would remove the 2 N_A N_beta extra targets (the classical
  form of Lemma DP: a never-issued leaf value or root is never exposed off Spoof, and matters to a validator only
  through an owner collision with an issued value) is **open**; it is not needed for the criterion.

### 3.4 Premise R of `PROOF-E2.md` 4.2 item 1, discharged for seed-derived wallets with the F3 leaf. Status: proved in draft (revision 3 states the independence used).

Premise R (`PROOF-E2.md` revision 8 and 9) has two parts: **(R-a)** no two candidates of any wallets have the same
candidate root input; **(R-c)** each wallet takes its candidates in a fixed order of derivation labels, each
candidate's root input is fixed by the wallet's root and the label, and a candidate is discarded only for its own
salt repeating an earlier salt of the wallet or for a failed self-test that reads only the candidate's own leaf
data (not the chain, messages or the wallet's UTXOs; revision 4 aligns this with `PROOF-E2.md` revision 10, W9).
For the F3 leaf, revision 5's rule W10-F3 (below) allows only self-tests that always pass, so in an honest run only the
salt rule discards, and the accepted candidate of a label is a function of public salts (5.4 uses this).
**N_A is the sum of the address caps assigned at setup**, not the number of addresses created or
funded. (Revision 1's clause (R-b), "no non-owner evaluated the root input first", is dropped: check 5, finding 5.)

*On the word "coins" (revision 4, check 6 finding 13).* Revision 3 let a discard also read "the wallet's own coins", and
`PROOF-E2.md` revision 9 dropped that phrase because "coins can be influenced by the adversary". The notes use "coins"
in two senses: random bits (the owner's and the adversary's coins in W10 and in the QROM note's section 3), which the
adversary cannot influence, and UTXOs, which it can (anyone can pay to a wallet). The discharge below conditions only on
Der outputs and the oracle outside SE2D/leaf, so a discard that read either would need a further argument; reading
neither is stricter and is what both notes now say. The notes now write "random bits" or "UTXOs" instead of "coins".

*Self-tests of an F3 candidate (revision 4, check 6 finding 2).* A self-test may recompute the candidate's chains, key
commitments and nodes. It must not evaluate QFB/msg on an input that begins with a real key's prefix
P || byte(o) || R_fb || R_o, and must not sign with a real key: Theorem F's step 3 needs that nobody reads H on that
prefix set before key o signs (FB-R, 4.5). Signing tests use a separate test leaf from a test root.

**Rule W10-F3 (revision 5, round 10: no secret-dependent F3 selection).** Every choice of the wallet and the signer
that concerns F3, namely **candidate acceptance, timing, the choice of the one-time key index, the choice of the
intent to sign, and the decision to release a signature**, is a function of the chain, the messages seen (UTXOs
included), the schedule, owner random bits drawn independently of every F3 value, the public F3 values (P, R_fb, path
nodes already published) and the F3 values already released in signatures. No predicate of an unreleased F3 value
(a chain value or chain end, a key commitment, an inner node, a randomiser R_o, or the digest of a key that has not
signed) may influence a choice or its timing. **A self-test is allowed only if it always passes in an honest run**: it
recomputes a value by a second route and compares (an equality that holds with probability one); a failure means a
fault and stops the device, which is outside the model. W10 of `PROOF-E2.md` applies to F3 through this rule, and
**W9 is subordinate to it**: an F3 candidate is discarded only because its salt repeats one of the wallet's earlier
salts, never because of a test outcome that can differ between honest candidates. Why the rule is needed (the round-10
reviewer's counterexample to Lemma F-L under a broad reading of W9): a wallet builds two candidates and keeps the first
whose chain value c_0 at (o, k) = (0, 0) has first bit 0, and the choice is public; an adversary that queries the kept
candidate's chain tweak at the all-zero value hits the hidden c_0 with probability **3/(2N)** instead of 1/N
(N = 2^320; exact on a toy with N = 16 in `proof_e2_e2e5.out` V6). It is not a forgery, but it makes a hidden value
non-uniform, and Lemma F-L (4.7) is false under that policy. Timing leaks of the same kind (a signer whose speed
depends on hidden values) are implementation side channels and are not covered.

Discharge (round-9 wording; revision 2's general sentence "H at distinct points is i.i.d. uniform whoever evaluates
it" is withdrawn, because with shared or nested subtrees an input can contain an earlier root output and so reveal an
earlier salt):

1. Work in E_ideal and condition on every Der output and on every F3 computation (chains, key commitments, nodes,
   domains QFB/*), which are all separate from the Leaf40 domain SE2D/leaf.
2. A candidate's fallback-leaf input is then fixed: (0xC8, P || R_fb), with P = Der("QW1/fbpub", account, c, idx,
   cand). The P values are independent uniform 32-byte strings, so all candidate inputs are distinct except with
   probability **delta_R <= N_T'^2 2^-257** (2^-185 at budget I, 2^-169 at budget II). In E_ideal the number of
   candidates is not bounded, so this is read through the prefix event of 5.6 item 4 (second part of revision 8,
   check 10 finding 5): a repeat among the first K = 14 N_A evaluations is Rep_K, with Pr[Rep_K] <= C(K, 2) 2^-256,
   and a repeat after the cap would need evaluation K + 1 without Rep_K, that is TB_fire and not Rep_K, of probability
   eps_TB; the sum, at most 2^-185.3852 (I) / 2^-169.3852 (II) (rounded outward, revision 9), is below delta_R
   (`proof_e2_r14b.out` E2, `proof_e2_e2e9.out` Y3).
3. The subtree B is this one leaf (no nesting), so on distinct inputs the candidates' Leaf40 outputs B, and hence the
   salts sigma = B[0:16], are independent and uniform.
4. W9's duplicate rejection inside a wallet makes its accepted salts a sample without replacement (probability of a
   given next salt at most 2^-128 (1 + 2^-63)). "Earlier" means earlier in the fixed index order of 2.3, over every
   label below C_lab, created or not (final pass: RC3 needs this to recompute the accepted candidates after a
   restore); the sample is the same.
5. The triple bound N_A^3 2^-257 is a union over triples of **setup-capped potential addresses**; a triple of created
   addresses is one of them. Without caps fixed at setup an adversary that knew future salts could choose which
   wallets create addresses (`proof_e2_r8.out` R4: 473/2048 against 1/64 on a toy).

Lemma W carries this to the real wallets at the cost of 3.1. In the quantum theorems B is fixed at setup, before the
adversary's first call, so the same count applies there.

## 4. (c) Fallback leaves

### 4.1 Which fallback keys are targets

A fallback key is a target only while its public data are known and it still guards coins. Under B the tree commits
to the key through a hash, so a key whose leaf was never spent exposes nothing but that commitment. Targets are (i)
the commitments (a second preimage under the tree: the tree term of the QROM note, which is why every commitment is
40 bytes wide) and (ii) keys whose public data or signatures are public while coins remain behind them: reused keys,
keys of a fallback spend in the mempool, keys of a fallback spend that did not confirm.

### 4.2 The ML-DSA key-generation bottleneck (round-8 observation; round-9 correction)

FIPS 204, Algorithm 1 (ML-DSA.KeyGen) draws a 32-byte seed xi; Algorithm 6 (ML-DSA.KeyGen_internal) computes
(rho, rho', K) = H(xi || IntegerToBytes(k, 1) || IntegerToBytes(l, 1), 128), and rho is in the public key. A guess of
xi is tested against every exposed rho.

**Correction (round 9).** Revision 2 turned this into exact thresholds by counting one oracle call per Grover
iteration ("the attack breaks the criterion from about 2^126.15" for one key). The round-9 reviewer pointed out that a
phase oracle costs about two hash calls per iteration (compute and uncompute), and that a guess whose rho matches may
be a false preimage that needs a full-key check. With two calls per iteration and no false positives, the ideal
one-key attack succeeds with probability sin^2((2k + 1) theta), k = floor(Q / 2), theta = arcsin 2^-128, which stays
below Q 2^-128 for every Q (`proof_e2_e2e3.out` A8: max log2(p(Q)/Q) = -128.50; the reviewer's form
sin^2(Q 2^-128) <= Q 2^-128). So **for one exposed key there is neither a break nor a proof**: the generic upper bound
8 (Q + 1)^2 2^-256 is above the criterion near 2^128, the ideal attack below it. **Revision 2's one-key conclusion and
its column "the attack breaks the criterion from" are withdrawn.** For many keys the weakness stays, qualitatively:
the ideal multi-target attack exceeds Q 2^-128 from about 2^(128 - log2 N_pk) calls (A8: about 2^108, 2^96 and 2^88
at 2^20, 2^32 and 2^40 keys), before the cost of filtering false positives, which we have not counted. Deriving xi
from a 320-bit root does not help (xi is a 256-bit intermediate, K2). This is not a weakness in NIST's own terms; it
bounds Adv_fb^Q for that variant, not E2's terms.

### 4.3 Options

- **F1. Stock ML-DSA key generation.** One exposed key: undecided under our criterion (4.2). Many exposed keys: not
  met (multi-target, qualitative). The fallback becomes lattice-based. **Not recommended.**
- **F2. ML-DSA with a 40-byte key-generation seed, stock verifier.** seed40 = Der("QW1/mldsa", ...);
  rho = SH("QFB/mldsa/rho", seed40, 32), rho' = SH("QFB/mldsa/rhop", seed40, 64), K = SH("QFB/mldsa/K", seed40, 32),
  then KeyGen_internal from its second step on. **Correction (round 9): K has a public tester under deterministic
  signing.** FIPS 204's ML-DSA.Sign_internal computes rho'' = H(K || rnd || mu, 64), with rnd = 0^32 in the
  deterministic variant, and y = ExpandMask(rho'', kappa) with a small counter kappa. Guess K; for a public
  (mu, signature) rebuild rho'', enumerate kappa, rebuild y and w1 = HighBits(A y), and compare the challenge hash with
  the signature's; a match confirms K, and the recovered y gives z - y = c s1, hence s1. Revision 2's sentence that no
  public value is known to test K is withdrawn. F2 therefore needs the **hedged** variant (rnd 32 fresh bytes, the
  FIPS 204 default) with rnd an analysed secret: fresh entropy under A_ent, or a Der value per signature in a domain
  of its own; then a test of K needs the pair (K, rnd) of one signature, a 512-bit guess per target. Even so, F2 keeps
  a 32-byte secret K and is an **exception to K2**, adds lattice assumptions (MLWE, SelfTargetMSIS), and is not
  FIPS 204-conformant key generation. Cost about 1,868.5 vB per input. **Status: sketch; dropped from the candidates
  of this note** (kept for the record).
- **F3. Tweaked Winternitz one-time keys under a height-2 Merkle tree, all values 40 bytes, with a randomised message
  hash (adopted).** Hash-only. It is a custom tweaked Winternitz/Merkle construction, not standard WOTS+ (the round-9
  reviewer's remark), with a new parameter set: FIPS 205 and NIST SP 800-208 approve n = 16, 24 or 32 bytes only;
  RFC 8391's n = 64 sets have trees of height at least 10. Specified in 4.5, proved in draft in 4.7.

### 4.4 Revision 2's F3 is broken: the chosen-message collision attack (round-9 reviewer). Status: attack; revision 2's estimate withdrawn.

In revision 2, key o signed the digest d_o(T) = SH("QFB/msg", P || o || R_fb || I(T), 40), I(T) = SH("SE2/intent",
T, 64). Once the leaf is disclosed (P and R_fb are in S_fb), d_o is a **public deterministic 320-bit function** of
the template. The reviewer's attack:

1. The owner signs a fallback spend with key o = 0; the transaction is withheld or censored. The attacker now knows
   P and R_fb, and the function d_1 is public.
2. The attacker builds two families on the same coin: T_g(x), a payment the owner will approve, with an
   attacker-chosen payee script x; and T_b(y), a transaction that diverts the value.
3. It finds a claw d_1(T_g(x)) = d_1(T_b(y)) by quantum collision or claw search: about 2^(320/3) = **2^106.7**
   evaluations (with much memory).
4. It gets the owner to sign T_g(x) with key 1 (the next key, by FB2) and reuses that one signature on T_b(y).

No fork, no one-time-key reuse, no 512-bit intent collision. Under the per-query criterion the claw search, whose
success is of order q^3 2^-320, already exceeds Q 2^-128 from about **2^96** calls (constants ignored). Revision 2's
"2^-58.43 at Q = 2^128" was therefore not an upper bound, and its constant 24 was not one either: **withdrawn**.
`proof_e2_e2e3.out` A1 runs the attack with real SHAKE256 and the digest cut to 24 bits: a claw found among 2^13
approved and 232 diverting templates, the owner's one signature on T_g verifies on T_b; against revision 3 the same
claw does not transfer, and a post-release search of 2^13 templates does not hit the signed digest.

### 4.5 Specification of F3, revision 3 (leaf version 0xC8 in its 40-byte profile)

Per address alpha (candidate cand), all from Der (2.3):

```
P          = Der("QW1/fbpub", account, c, idx, cand)                 32 bytes, public once the leaf is spent
x[o][k]    = Der("QW1/fbsk",  account, c, idx, cand, o, k)            40 bytes, o < 4 (one-time keys), k < 83
R_o        = Der("QW1/fbrnd", account, c, idx, cand, o)               40 bytes, the randomiser of key o (new)
chain      F(o, k, j, v) = SH("QFB/chain", P || byte(o) || le16(k) || byte(j) || v, 40)      step j -> j+1, j < 15
y[o][k]    = 15 steps of F from x[o][k]
pkc[o]     = SH("QFB/pk",   P || byte(o) || y[o][0] || ... || y[o][82], 40)
node(l, i) = SH("QFB/node", P || byte(l) || byte(i) || left || right, 40)        h = 2: two levels
R_fb       = node(2, 0) over node(1, 0) = (pkc[0], pkc[1]) and node(1, 1) = (pkc[2], pkc[3])
S_fb       = P (32) || R_fb (40)                                       the leaf script, 72 bytes
B          = Leaf40(0xC8, S_fb)                                        the subtree is this one leaf; sigma = B[0:16]
digest     d[o] = SH("QFB/msg", P || byte(o) || R_fb || R_o || I, 40)   I = SH("SE2/intent", T, 64), ladder flag 0x00
digits     80 base-16 digits of d[o], then a 3-digit base-16 checksum of sum(15 - digit) (as in RFC 8391),
           every value written most significant first: chains 0 to 79 take the digest's nibbles high nibble first,
           chains 80, 81, 82 take the checksum's digits most significant first
signature  byte(o) || R_o (40) || 83 chain values at the digit positions (40 B each) || 2 path nodes (40 B each)
                                                                                                    3,441 bytes
witness    [ signature , S_fb , control ]   control = control byte || Leaf40(0xC6, S_alpha) (40 B)   3,560 bytes
```

Validation (a D40 rule for leaf version 0xC8): parse, requiring the signature to be exactly 3,441 bytes and **the key
index o < 2^h = 4** (revision 4); recompute d[o] with the R_o **taken from the signature**; walk
each chain from its digit to position 15; compute pkc[o]; climb the two path nodes and require R_fb; require
Branch40(Leaf40(0xC8, S_fb), node) to equal the program. A forger may put any R in its signature; Theorem F accounts
for that. **Why the index rule (check 6, finding 1):** revision 3 stated o < 4 only for key generation. With o = 4 the
validator would use the non-owner tweaks (P, 4, k, j), (P, 4) and node (1, 2), and would compare node (2, 1) with R_fb;
no tweak on that path carries an owner value, so Theorem F's extraction (step 5.1) had no case for it. Such a
signature still costs a 320-bit preimage of R_fb at a fresh tweak (the checker's toy K5 builds one at 16 bits), so no
figure moved, but the rule closes the case. `proof_e2_r10.out` F1 checks at full size that a signature with any
o in 4..255 is rejected before any hashing and that valid signatures still verify, and F2 repeats the toy.
`proof_e2_e2e3.py`'s `F3.verify` now has the same rule (its output is unchanged). `proof_e2_e2e3.out` A2 implements key generation, signing and verification at full size with real SHAKE256:
3,441-byte signature, the intent verifies, another intent and a zeroed randomiser fail, a second signature under one
key is refused.

**FB-R (randomiser rule).** The signer computes R_o only after the transaction, hence I, is final, and R_o leaves the
signer only inside the signature. R_o is derived from the root under its own secret label with the address
candidate and the one-time-key index (the XMSS pattern: RFC 8391 section 4.1.9, Algorithm 12, computes
r = PRF(SK_PRF, toByte(idx_sig, 32)) and hashes r || root || idx with the message). A message-independent R_o is
enough because each key signs once (RC5); if a key ever signed twice the scheme is broken anyway. **The owner does not
evaluate QFB/msg on a real key's prefix P || byte(o) || R_fb || R_o before that key signs** (revision 4): no
self-test, test vector or dry run uses a real key's digest (3.4). Theorem F's step 3 uses this.

**FB1 (hurry path).** The fallback is used only when the delayed path cannot serve (no epochs left, an attempt frozen
too late to retry, a value above the tier cap, an emergency). It is not the default path; `PROOF-E2.md`'s cost
headline excludes it. **FB3 (move once)** and **FB4 (own leaf per address, own P)** are unchanged. Revision 2's FB2
(restart at o = 3 after a restore) is **withdrawn** and replaced by RC5 and RC6 (section 5).

**Inner commitments: widths and tweaks.**

| Value | Width | Tweak / separation |
|---|---|---|
| chain values and signature values | 40 B | P, o, k, j, domain QFB/chain |
| one-time key commitment pkc[o] | 40 B | P, o, domain QFB/pk |
| tree nodes and R_fb | 40 B | P, level, index, domain QFB/node |
| message digest d[o] | 40 B | P, o, R_fb, **R_o**, domain QFB/msg; hashes the 64-byte E2 intent |
| randomiser R_o | 40 B | secret until signing; Der domain QW1/fbrnd |
| leaf hash Leaf40(0xC8, S_fb), Branch40, the program | 40 B | leaf version, sorted pair (`PROOF-E2.md` 1.5.2) |
| public seed P | 32 B | public; two equal with probability N_fb^2 2^-257 |
| for comparison: the Anchor leaf's SHA256(pk) | 32 B | **not allowed under D40**: it would reopen the 256-bit tree search |

### 4.6 Randomiser or the full intent: the decision

The reviewer offered two repairs. We adopt the randomiser:

| Fallback (the round-9 table, reproduced in A3) | Signature | Input (vB) | 1 in, 2 D40 out (vB) | Fallback Keccak-f |
|---|---|---|---|---|
| F3 revision 2, w = 16, h = 2 | 3,401 B | 921.00 | 1,033.50 | <= 1,276 (attacked) |
| **F3 revision 3: + 40-byte randomiser (adopted)** | **3,441 B** | **931.00** | **1,043.50** | **<= 1,276** |
| randomised, w = 16, h = 0 (one key; fee bumps only by CPFP) | 3,360 B | 910.75 | 1,023.25 | <= 1,274 |
| randomised, w = 256, h = 2 | 1,801 B | 521.00 | 633.50 | <= 10,729 |
| sign the full 64-byte I, w = 16, h = 2 (131 chains) | 5,321 B | 1,401.00 | 1,513.50 | <= 2,008 |
| sign the full 64-byte I, w = 256, h = 2 (66 chains) | 2,721 B | 751.00 | 863.50 | <= 16,854 |

Conventions of `vault_fix_costs.py`: per input 41 vB plus witness / 4; two D40 outputs at 51 vB each; 10.5 vB
overhead. The Keccak-f column counts the fallback-specific work of one input (chains, key commitment, path, digest,
leaf, branch) and **excludes hashing the template into I**, which every spend path does. The exact worst case of
chain steps at w = 16 is 1,230, below the 1,245 counted (A3). The randomiser keeps the digest input (185 bytes) at
two Keccak-f blocks, as before.

Reasons for the randomiser: (1) 470 vB less per input than signing the full intent at w = 16 (931.00 against
1,401.00), and 48 fewer chains (1,276 against 2,008 Keccak-f); (2) its security now has a proof draft in the same
framework as E2's own (Theorem F), at 2^-59.46 for Q = 2^128; (3) it needs no new state: R_o is a Der value. Against
it: it depends on FB-R being implemented (R_o computed after the message is final and never leaked), and its
analysis is new, whereas signing the full intent needs only the intent-collision term already in B_E2. If Theorem F
does not survive review, signing the full 64-byte I is the fallback design. w = 16 is kept because its hashing stays
near the delayed path's own worst case (S_max = 1,024 chain steps); w = 256 would need a consensus validation budget
about 8 times larger.

### 4.7 Theorem F (F3 revision 3 in the QROM). Status: proved in draft (new in revision 3; repaired in revision 5 after round 10; game order, mass factorization, search targets and freshness made explicit in revision 6 after round 11; unchecked).

**External review round 11 on revision 5's Theorem F:** "GO after local corrections (game order, freshness)";
2^-59.46 and the convexity argument stand. The corrections asked: (1) the lines that applied Lemma H and then used the
coupling with E_aux extended an equality of laws too far, because E_aux programs the digest adaptively at signing and
on the unmasked side an earlier quantum query may have had amplitude on the future digest point: apply Lemma H
first and program the digest only in the fully masked game; (2) make the factorization behind the hidden-coordinate
mass explicit; (3) in Lemma S', withdraw the signing point before its prefix opens and give unused tweaks empty target
sets; (4) state freshness exactly, and if the deployment means "unauthorized when accepted", stop at the first such
acceptance and verify terminally on that history. **Revision 6 makes the four corrections below** (steps 1 to 4 and
the freshness paragraphs). No parameter and no figure changes: B_F(Q + V_F) is still **2^-59.456893** at Q = 2^128,
2^-185 / 2^-169 at Q = 1 (`proof_e2_r12.out` H1).

**Round 10 on revision 4's Theorem F:** "not yet correct as written". The reviewer found no concrete forgery against the
randomised F3 in the intended experiment and confirmed the numerical bound and the per-query arithmetic, and asked for
six repairs: (1) write out the coupling behind Lemma F-L; (2) an owner-policy premise, since a broad reading of W9
makes Lemma F-L false (3.4, rule W10-F3); (3) the randomised target as a consistent programming; (4) an explicit
domain for Lemma S', with every honest evaluation accounted for; (5) an extraction that never relies on a zero-length
chain walk; (6) a precise verification experiment. Revision 5 makes the six repairs below. No parameter and no bound
changes; Q gains the V_F calls of one terminal verification.

**Setting.** The ideal experiment E_ideal of Lemma W: every Der value (P, x[o][k], R_o) is an independent uniform
string. There are N_fb <= N_T' F3 leaves (one per tree candidate, discarded candidates included). Hypotheses (the
round-10 reviewer's list, each kept explicit):

- **RC5 (one signature per key):** at most one signing intent per one-time key (leaf, o), globally (section 5).
- **A_dev (devices and signing state; revision 4):** no undetected clone of a signer and no rollback or copy of its
  non-volatile signing state (2.1). A_dev is what makes one-time use hold; RC5 and RC6 are effective for that invariant
  under A_dev, and no rule can check A_dev. Without it a key may sign twice and the bound below says nothing.
- **Ideal derivation:** independent uniform Der outputs, the randomisers included (Lemma W carries this to real
  wallets).
- **FB-R** (4.5), including the rule that no owner evaluation on a real key's digest prefix happens before that key
  signs.
- **W10-F3** (3.4, revision 5): no wallet or signer choice, and no timing, depends on an unreleased F3 value;
  self-tests always pass.
- **Validation as in 4.5:** exact lengths and encodings, and the index rule o < 2^h = 4 (revision 4).
- **Chosen messages:** the adversary chooses, adaptively, every intent the owner signs.
- **The terminal verification experiment** below (revision 5).
- **Q** counts every non-owner oracle call (the adversary's, validators' and relays'; section 1); the terminal
  verification's V_F calls are added to it. ROM and QROM as in `PROOF-E2-QROM.md`.

**Freshness, stated exactly (revision 6; round 11).** For a leaf (one committed S_fb) and a time t, let
**Signed(leaf, t)** be the set of intents I such that, at or before t, the owner has released a signature over I with
some one-time key of that leaf (the release record of step 1). A spend through that leaf with intent I* is **fresh
for** the leaf at t if I* is not in Signed(leaf, t). A spend is **accepted** at time t_a if some validator's 0xC8
verification of it returned "valid" at t_a, in a mempool or in a block, during the run. Two forgery events:

- **Forge^end ("never signed during the run"; revision 5's event).** Some spend accepted during the run is fresh for
  its leaf at the end of the run. The run is played to its end, and the terminal verification below is made on the
  first such spend in the run's order, with the signing history of the end of the run.
- **Forge^acc ("unauthorized when accepted").** Some spend is fresh for its leaf at the time of its own acceptance.
  The challenger **stops the run at the first such acceptance** (the test reads only classical registers: the
  validators' verdicts and the release record) and makes the terminal verification on that spend, with the signing
  history of the stopping time. The owner signs nothing after the stop.

Forge^end implies Forge^acc on the same run: a spend fresh at the end of the run was fresh at its acceptance, so the
stop happens, at that acceptance or earlier. The converse fails: the adversary can get a spend with intent I* accepted
and then have the owner sign I* (chosen messages); that run is in Forge^acc and not in Forge^end
(`proof_e2_r12.out` H4: on every sequence of up to five events the inclusion holds and the difference is exactly such
runs). Which of the two a deployment needs is a choice of the BIP's security statement: a consensus or wallet text
that calls a spend unauthorized when its intent had not been signed at acceptance needs Forge^acc. Theorem F bounds
both by the same function. The word **Forge** below means either; every step reads only the signing history at the
point where the terminal verification is made (the end of the run, or the stop).

**Q, monotonicity and the stopping time (made explicit with `PROOF-E2.md` revision 13; external review round 12, which
gives Theorem F GO for both games on these terms).**

- *Q is a deterministic cap.* Q is a number fixed before the run. In every execution the non-owner oracle calls made
  before the stop (for Forge^end, before the end of the run) number at most Q, whatever the adversary and the
  validators do; the terminal verification then adds at most **V_F = 1,237** calls. Every hybrid and search step below
  is applied with Q + V_F calls; no step uses an expected or random number of calls.
- *Signed(leaf, t) is monotone in t.* For t <= t', Signed(leaf, t) is contained in Signed(leaf, t'): the release
  record only grows (a released signature is never withdrawn, and under A_dev a consumed one-time key stays consumed).
  So a spend fresh for its leaf at t is fresh at every earlier time; a spend fresh at the end of the run was fresh at
  its own acceptance, which is the inclusion of Forge^end in Forge^acc.
- *The first fresh acceptance is a classical stopping time.* Let t* be the first time at which some spend is accepted
  while fresh for its leaf. Whether t* <= t is decided by classical registers written up to t (the validators'
  verdicts and the release record); deciding it measures no quantum register and makes no oracle call. So the stopped
  run of Forge^acc is an experiment of the same form, with at most Q non-owner calls before the stop, and the steps
  below apply to it unchanged.

Theorem F bounds the freshness of an **intent**: no accepted spend whose intent the owner had not signed with that
leaf. It does not say that an intent the owner has already signed has no second valid signature (distinct signature
bytes, strong unforgeability); `PROOF-E2.md` 2.4 (revision 13) defines BAD(iii) through intent authorization at
acceptance, which needs only the former.

**The terminal verification experiment (revision 5; round 10, extraction B; revision 6 adds the stopped form).** Every
validator call made during the run is a non-owner call counted in Q. Then, with the signing history fixed (each
one-time key has signed once, with a recorded intent and digits, or not at all), a challenger runs the 0xC8 verifier
once, classically, on the spend that Forge^end or Forge^acc names. **Forge** is the event that this terminal
verification accepts. *Reduction from the protocol experiment:* verification is a deterministic function of the
witness, the intent and H, and H is one fixed function in the real experiment, so a spend that validators accepted
during the run is accepted again at the end (or at the stop); the protocol forgery event therefore equals terminal
Forge, and the only cost is the terminal verification's calls,
**V_F <= 1,237** (at most 1,230 chain steps under the checksum, the intent hash I = SH("SE2/intent", T, 64), one
digest, one key commitment, two nodes, the leaf and the branch; `proof_e2_e2e5.out` V6 counted 1,236 without the
intent hash, check 7B's nit, and `proof_e2_r11b.out` C4 recounts 1,237: no printed digit moves). *Why:* in revision 4 the extraction read the validators' interleaved calls, and
under call-by-call interleaving (a digest evaluated while its prefix was still masked, the owner then signing another
intent, chain computations continuing after an exposure) a rare transcript escaped step 5.3's case "an open digest
point returned its target", because digest-mask coincidences are not in B_mask. The reviewer called this a gap in
event inclusion, not a useful forgery. The extraction below reads only the terminal calls, made with every key's status
and every mask constant.

**Forge, more precisely:** the terminal verification accepts, for the committed S_fb of some leaf, a fallback spend
with intent I* that is fresh for that leaf at the verification's history (the end of the run for Forge^end, the stop
for Forge^acc). (A different transaction with an owner-signed intent is the intent-collision event B_I, charged in
B_E2 with N_I counting fallback-signed intents too; a spend through a leaf other than the committed one is the tree
event, charged in B_E2's tree term, whose N_T' counts every F3 Leaf40 evaluation.)

**Theorem F (revision 5; revision 6 adds Forge^acc).** In E_ideal, for every adversary making Q non-owner calls,

    Pr[Forge^end] <= Pr[Forge^acc] <= B_F(Q + V_F),   V_F = 1,237,
    B_F(Q) = ( sqrt( 8 (Q + 1)^2 2^-320 + B_mask ) + 2 Q 2^-160 )^2 + N_fb^2 2^-257,   B_mask <= 4,987 N_fb 2^-320.

B_F is revision 4's bound, kept with its count 4,987 = 4 x 83 x 15 + 4 + 3. At Q = 2^128, B_F(Q + V_F) is
**2^-59.4569** (2^-59.456893394) at both budgets; at Q = 1 it is **2^-185.00 (I) and 2^-169.00 (II)**, as B_F(1) was; it
reaches one at 2^157.73; max log2(B_F(Q + V_F)/Q) is -185.0 (I) and -169.0 (II), so the per-query criterion is met
(`proof_e2_e2e5.out` V6 at V = 1,236 and `proof_e2_r11b.out` C4 at V = 1,237, the same digits; `proof_e2_e2e3.out` A5
for B_F itself; `proof_e2_r12.out` H1 recomputes them after revision 6's corrections, unchanged). For Forge^acc, Q
counts the non-owner calls made before the stop, which are at most those of the whole run. *Convexity with the
shift.* Write a = 8 2^-320,
b = B_mask, k = 2 2^-160, d = N_fb^2 2^-257 and Q' = Q + V. Then B_F(Q')/Q = (a (Q' + 1)^2 + b + k^2 Q'^2 + d) / Q
+ 2 k sqrt(a (Q' + 1)^2 + b) + 2 k V sqrt(a (Q' + 1)^2 + b) / Q. The first part is a polynomial in Q with nonnegative
coefficients divided by Q, a sum of terms c / Q, c and c Q, hence convex on Q > 0; the second is the norm of an affine
function of Q, convex; in the third, with u = 1/Q, sqrt(a (Q' + 1)^2 + b) / Q = sqrt(a (1 + (V + 1) u)^2 + b u^2) is a
norm of an affine function of u, convex and nondecreasing for u >= 0, composed with the convex u = 1/Q, hence convex.
So B_F(Q + V)/Q is convex on Q > 0 for every V >= 0, and the endpoints Q = 1 and Q = 2^128 decide (V6 also checks it on
a grid).

Multi-target over the whole population is inside the statement: N_fb enters only through B_mask and the seed-collision
term, because every target has its own tweak and one call carries one tweak, so it can match at most one target.
(Tweaking every hash by its position is the idea behind the tweakable hashes of the SPHINCS+ line of work; revision 3
credited it to Hülsing, Rijneveld and Song, PKC 2016, a paper we have not read, so that attribution is from memory
only. The argument here does not depend on it.) Intent collisions between a fallback-signed intent and another template
are B_E2's intent term, with N_I counting fallback-signed intents too; even N_I = 2^60 moves no printed digit of B_E2
(`proof_e2_check6.out` K9).

**Proof.** It reuses two lemmas of `PROOF-E2-QROM.md`: Lemma H (the adaptive hybrid in its projected form: if the
oracle at call k differs from H only on a set S_k fixed by the setup data and the release record, then
sqrt(Pr_H[E and Good]) <= sqrt(Pr_G[E and Good]) + 2 sum_k sqrt(mu_k^Good)) and Lemma S' (staged marked search with
openings and withdrawals: at most 8 (Q + 1)^2 lambda, from Zhandry's bound).

**Order of the games (revision 6, round 11).** Lemma H is applied first, in E_ideal, between the real oracle and the
masked oracle, which are built from the same H; nothing is programmed at that point. Every later step (the coupling
with E_aux, the programming of the digest, the mass bound and the marked search) is made inside the **fully masked**
game. Revision 5 applied Lemma H and then stated that E_aux, whose oracle is programmed at x_o when key o signs, has the
law of E_ideal; for the unmasked run that is not justified, because a quantum query made before the signing can have
amplitude on the future point x_o, and programming H(x_o) after it changes the joint law. `proof_e2_r12.out` H2 shows
this on a one-qubit toy: a phase query on the prefix set before signing fixes b = H(0) xor H(1), and programming H at
the signed point afterwards moves the law of the view by 1/2 in total variation in the unmasked game, and by 0 in the
masked game, where the same query was answered by R.

*Step 0 (distinct public seeds).* Good_P: all P values are distinct. Pr[not Good_P] <= N_fb^2 2^-257. On Good_P every
owner point of F3 has its own domain and tweak: chain points (P, o, k, j), key-commitment points (P, o), node points
(P, l, i), and digest points (P, o).

*Step 1 (Lemma H first: the hidden set and the masked run).* At time t, S(t) holds:

- the chain point (P, o, k, j, c_j) whenever the owner coordinate c_j is not exposed (below the signed digit if key o
  has signed, every position if it has not);
- the key-commitment point of a key whose chain ends are not exposed, and every node point whose input holds a
  coordinate that is not exposed;
- for each key o that has not signed, the whole prefix set Pre_o = { digest inputs beginning P || o || R_fb || R_o }.

S(t) is a function of the setup data and of the release record (which keys have signed, with which digits); no call
writes it, and during the terminal verification it is constant. The **masked run** answers every non-owner call at x
in S(t) with R(x), from an independent uniform table R sampled at setup, and every other call with H; the owner
evaluates with H. Lemma H's hypotheses (`PROOF-E2.md` 5.2), written out for this S(t) (revision 4, check 6 finding 2):

- **H1.** S_k = S(t_k) is a function of computational-basis registers: the setup data (every Der value, hence P, the
  owner chain values, key commitments, nodes and R_o, all fixed at setup in E_ideal) and the **release record** (for
  each key that has signed: its index, the signed intent, its digits). The release record is written only by the
  owner's classical signing steps, between calls; the intent it records is a classical message the adversary output
  and the owner measured. During call k these registers are read-only controls.
- **H2.** Pi_k decides "x in S(t_k)" from call k's input register (its domain, tweak and value fields) compared with
  those registers: a chain input is in S(t_k) iff its value field equals a hidden owner value at its tweak; a
  key-commitment or node input iff it equals an owner input that holds a value not yet exposed; a digest input iff it
  begins with the prefix P || byte(o) || R_fb || R_o of a key that has not signed. Pi_k does not read the response
  register.
- **H3.** The masked oracle at t_k is one controlled circuit, the same in every hybrid: it reads the same registers and
  the table R, sampled at setup in every hybrid; the owner's signing step is the same classical procedure, with H, in
  every hybrid. On an input in S(t_k) the circuit applies R's oracle and not H's: the masked oracle does not read H on
  S(t_k).

Good_P is a function of the setup data, part of the classical randomness omega, so the projection works as in the QROM
note's Lemma H (multiply the per-omega inequality by 1_Good_P and apply Minkowski's inequality). Lemma H, projected on
Good_P and applied in E_ideal before anything is programmed, gives, over the Q + V_F non-owner calls,

    sqrt(Pr[Forge and Good_P]) <= sqrt(Pr_G[Forge and Good_P]) + 2 sum_k sqrt(mu_k),
    mu_k = Pr_G[Good_P and call k's measured input is in S(t_k)],

where Pr is the real run of E_ideal and Pr_G its masked run (the same H, R and setup). For Forge^acc the stopping
rule, which reads classical registers only, is part of the algorithm in both runs. Both quantities on the right are
probabilities in the masked run; steps 2 to 5 bound them there, and only there.

*Step 2 (the masked run, coupled with E_aux; the digest programmed in the masked run only; revision 6).* **The
auxiliary experiment E_aux.** Sample independently and uniformly, for every leaf: every labelled owner coordinate,
namely for each one-time key o and chain k the 16 chain coordinates c_0 = x[o][k], c_1, ..., c_15 = y[o][k]; the key
commitments pkc[o]; the node values n(1, 0), n(1, 1) and R_fb = n(2, 0); the randomisers R_o; and the digest targets
t_o; together with a uniform function H_0. Let H be H_0 **programmed at the owner points, one point per tweak**:
H(QFB/chain, P || o || k || j || c_j) = c_{j+1}; H(QFB/pk, P || o || c_15 of the 83 chains) = pkc[o];
H(QFB/node, P || 1 || i || pkc[2i] || pkc[2i + 1]) = n(1, i); H(QFB/node, P || 2 || 0 || n(1, 0) || n(1, 1)) = R_fb.

(a) *Setup programming.* On Good_P the programmed points are pairwise distinct whatever the coordinates are, because
each carries its own tweak, (P, o, k, j), (P, o) or (P, l, i), with its own P. So H is a uniform function, the owner
values are exactly what the real computation from (x, R_o, H) gives, and the setup of E_aux (the Der values and H) has
the law of E_ideal's on Good_P. This is an identity between two ways of sampling the setup, before any call. No
owner-value collision term is needed: two coordinates may be equal, but they sit at points with different tweaks.
(`proof_e2_e2e5.out` V6 checks this exactly on a toy, and shows that the coupling fails when two positions share a
tweak: an equal value would be programmed twice.)

(b) *The digest, in the masked run only.* In the masked run, Pre_o is in S(t) until key o signs, so every non-owner
call there is answered from R and the oracle circuit does not read H there (H3); the owner does not evaluate QFB/msg on
Pre_o before signing (FB-R); and no owner choice or timing depends on H there (W10-F3). So **the masked run's state up
to key o's signing is a function of H outside the unsigned prefix sets**, of R, of the setup and of the coins. At
signing the owner's input x_o = P || o || R_fb || R_o || I_s is fixed by that history, and H(x_o) is uniform and
independent of it; H on Pre_o \ {x_o} is still unread. In the masked run of E_aux the oracle is then **programmed:
H(x_o) := t_o**, with t_o sampled at setup, and every later evaluation at x_o, by anyone (the owner's signing step,
validators, the adversary once Pre_o leaves S(t), the terminal verifier), returns t_o. By the lazy-sampling argument
just given, **the masked run of E_aux and the masked run of E_ideal have the same law on Good_P**, jointly with the
setup data. No such statement is made, or needed, for the unmasked run (H2 above). (Revision 4 said "replace d_o by
t_o"; round 10 asked for this consistent form, and round 11 for restricting it to the masked run.)

**Exposure concerns labelled coordinates.** A coordinate is exposed when a signature releases it or it is computable
from released coordinates and public values by evaluating owner points forward (for a chain, every position at or
above a released digit). A numerical equality between a hidden coordinate and some public string is not a release. A
public output can have hidden inputs: R_fb is public from the leaf script on, while its inputs n(1, 0) and n(1, 1) stay
hidden until a signature path reveals them; a published node value is never called hidden. In the masked run a
non-owner call at an owner point whose input coordinate is hidden gets R; once that coordinate is exposed the point
leaves S(t) and the call gets the programmed value, which is itself an exposed coordinate. A signature also exposes R_o
and, through the digits, t_o.

*Step 3 (Lemma F-L and the hidden-coordinate mass; the factorization written out in revision 6).* **Lemma F-L (proved
in draft).** In the masked run of E_aux, on Good_P, given the public transcript and the adversary-accessible registers
at time t, the coordinates hidden at t are independent and uniform. *Proof.* Let A_own be the set of owner chain,
key-commitment and node points and A_pre the union of the prefix sets Pre_o; both are functions of the coordinates.
Define the **merged table** U(x) = R(x) for x in A_own or A_pre, and U(x) = H_0(x) elsewhere. For each fixed value of
the coordinates this merges two independent uniform functions along a fixed partition, so U is a uniform function; as
R and H_0 are independent of the coordinates, **U is independent of every coordinate** (chain values, key
commitments, nodes, randomisers and digest targets). For each key o let V_o(I) = H_0(P || o || R_fb || R_o || I),
indexed by the free suffix I: it reads H_0 on A_pre, which U does not use, so the V_o are uniform and independent of U
and of the coordinates. At time t a non-owner call at x receives:

- the programmed value, an exposed coordinate, at an exposed owner point;
- t_o at x_o, for a key o that has signed;
- V_o(I) at any other point P || o || R_fb || R_o || I of a key o that has signed;
- U(x) everywhere else: non-owner points, hidden owner points and the prefix sets of keys that have not signed.

So **exposure identifies the changed answers**: the oracle differs from U exactly on the exposed owner points and on
the prefix sets of signed keys, a set fixed by the exposed coordinates and the release record, and the new answers
are exposed coordinates, digest targets of signed keys and V_o values (the **signing-prefix switch**, with x_o as its
one programmed exception). By induction over the run, the public transcript and the adversary-accessible registers at
t are a randomised function of U, the V_o, the t_o of signed keys, the coordinates exposed at t, the adversary's coins
and the owner's random bits: the owner's signing outputs are exposed coordinates once released, W10-F3 makes every
owner choice and its timing a function of public data, exposed coordinates and owner random bits, and which
coordinates are exposed is read from the release record, which is part of the transcript. The coordinates hidden at t
appear nowhere, so conditioning on the transcript and the registers leaves them independent and uniform. QED. (Under
the policy of 3.4's counterexample this fails: the kept candidate's c_0 has a known first bit with probability 1/2.)
`proof_e2_r12.out` H3 checks both parts exactly on toys: with a hidden chain input and an exposed output, the law of
(exposed value, merged table) is the same for every hidden value; with a hidden randomiser, the view before and after
the switch is.

**Consequently mu_k <= 2^-320.** The measured input x of call k is a function of the registers before the call and of
the measurement, so it is independent of the coordinates hidden at t_k. It has one domain and one tweak, and on Good_P
at most one owner point carries that tweak; x lies in S(t_k) only if a 320-bit field of x equals a hidden coordinate:
the chain value c_j at a chain tweak, all 83 chain ends at a key-commitment tweak, a hidden child at a node tweak, or
the hidden randomiser R_o for the prefix of a key that has not signed. Each has probability at most 2^-320.

*Step 4 (marked search, Lemma S'; domain fixed in revision 5, targets and withdrawal ordered in revision 6).* In the
masked run of E_aux. **Domain D = {every non-owner input of QFB/chain, QFB/pk and QFB/node} U {every well-formed
QFB/msg input}.** Owner chain, key-commitment and node points are not in D (steps 1 to 3 handle them). **Target sets**,
fixed by E_aux's setup sample (S4'): for an input of D whose tweak carries an owner value, the one-element set of that
value, {c_{j+1}} for a chain input at tweak (P, o, k, j), {pkc[o]} at (P, o), {n(l, i)} at (P, l, i), and {t_o} for
every digest input at tweak (P, o), whatever its randomiser field (a forger-chosen R* != R_o is just another open
digest input). **Every other input of D has the empty target set**: a P that is no owner seed, an index o >= 4, a
chain k >= 83 or position j >= 15, a node tweak other than (1, 0), (1, 1) and (2, 0). A point of D is marked when its
answer lies in its target set; the answers at open points are H_0 values, independent of the targets and of each
other, so each point is marked independently with probability at most lambda = 2^-320 (zero for an empty set), which
is the marked-search form Lemma S' takes. **Openings and withdrawal.** Points of D outside the prefix sets open at
setup. Key o's signing step runs in this order: (1) the point x_o is **withdrawn at the start of key o's signing
step**, before any point of Pre_o opens (S1': x_o is never open); (2) the owner evaluates H(x_o) = t_o, at a withdrawn
point; (3) Pre_o \ {x_o} opens with target set {t_o}, having been answered from R before (S3''s segments). So x_o,
whose answer is its own target, never counts as a target found. **Honest evaluations:** the owner evaluates only at
owner points, outside D, and at withdrawn points x_o; validators', relays' and the terminal verifier's classical calls
are counted in Q + V_F, each simulated by one quantum call. No advice depends on H_0 at open points (S2'). Lemma S'
gives, in the masked run, Pr[some classical call at an open point of D returns a value in its target set]
<= 8 (Q + V_F + 1)^2 2^-320; the factor 8 is Zhandry's 2 lambda d^2 with d = 2 (q + 1), as in `PROOF-E2-QROM.md`
section 4, and is unchanged.

*Step 5 (extraction on the terminal verification; deterministic).* In the masked run of E_aux on Good_P, terminal Forge implies
one of: **(M)** some call of the terminal verification at an open non-owner point of D returns its target;
**(B_mask)** some hidden owner point x has R(x) equal to its owner value. Take the accepted spend: key o*, intent I*,
randomiser R*. By the index rule of 4.5, o* < 4, so every tweak on the verification path (chains (P, o*, k, j), key
commitment (P, o*), nodes (P, 1, o* >> 1) and (P, 2, 0)) is one at which an owner coordinate exists. (Revision 3's rule
did not bound o*, and with o* >= 4 the path ends at node tweaks without an owner value, a case this extraction did not
cover; check 6, finding 1.) The signing history is the one fixed at the verification (the end of the run for
Forge^end, the stop for Forge^acc): key o* has signed once, with intent I_s and its digits, or not at all.

1. *The path.* The climbed root equals R_fb. Take the lowest level whose computed value equals the owner value. If it
   is above the key level, the call there had an input different from the owner's (the level below differs), so it
   is a non-owner point that returned its target: (M). If the owner input is hidden and was called, its masked
   answer had to equal the owner value: B_mask.
2. *The key level.* If the computed chain ends differ from the owner's, the key-commitment call is at a non-owner
   point and returned pkc[o*]: (M). Otherwise every walked chain ends on the owner's chain end.
3. *Key o* signed, with intent I_s.* If the verifier's digest equals t_{o*}, its input differs from x_{o*} (I* != I_s
   because I* is fresh for the leaf at the verification's history, or R* != R_{o*}); it is a digest input of D, open
   (Pre_{o*} \ {x_{o*}} opened at signing; other randomisers from setup), that returned its target: (M). Otherwise, by the checksum lemma, some chain k has a forged digit below the
   signed digit (A4 (i)); its walk has positive length.
4. *Key o* never signed (fix A, revision 5).* Use the **first checksum chain, k = 80**. The checksum of the 80 message
   digits is sum (15 - d_i) <= 80 x 15 = 1,200 = **0x4B0**, so its leading base-16 digit is at most 4 and chain 80's
   walk has length 15 - d_80 >= 11 > 0. This uses the digit order of 4.5, **most significant first** (chain 80 holds
   the leading digit), as RFC 8391 does; with the least significant digit first, chain 80 could hold a 15 and walk zero
   steps (`proof_e2_r11b.out` C4; check 7B's second nit). Revision 4 said "any chain of a key not yet signed"; a message chain whose
   forged digit is 15 has a walk of length zero and no call at all, so that case had no event: the reviewer's
   extraction error A (a digest whose message digits are all 15 has checksum 0, leading digit 0). No parameter changes.
5. *The walk (positive length in both cases).* It starts below every exposed coordinate of the chain and ends on the
   owner's chain end. Take the first position where the walked value equals the owner coordinate. If it is after the
   start, the call just before it was at a non-owner point and returned the next owner coordinate: (M). If it is the
   start, the forged value is a hidden owner coordinate, the verifier's first call is at that hidden owner point and
   masked, and either its answer equals the next coordinate (B_mask) or the walk leaves the chain and must rejoin it
   later through (M). (A4 (ii) of `proof_e2_e2e3.out` checks this case split exhaustively on a toy chain: 1,294
   accepted walks.)

All calls used here belong to the terminal verification, made after the history is fixed, so a key's status and the
masks do not change during them; the interleavings of revision 4's gap do not occur inside the analysed verification.
Earlier interleaved validator calls are ordinary non-owner calls; they enter only through mu_k and Lemma S'.

Pr[B_mask] <= (number of owner points) 2^-320, since R is independent of the owner values. Per leaf there are
4 x 83 x 15 chain points, 4 key-commitment points and 3 node points, 4,987 in all, so B_mask <= 4,987 N_fb 2^-320.
The digest prefix sets are not counted: their masked answers are given only before the key signs, and the
extraction reads a digest only for a key that has signed (case 3; case 4 uses chain 80 alone).

*Step 6.* In the masked run of E_aux, hence (step 2) in the masked run of E_ideal, Pr_G[Forge and Good_P]
<= 8 (Q + V_F + 1)^2 2^-320 + B_mask; with mu_k <= 2^-320 (step 3) over Q + V_F calls, the hybrid term of step 1 is
2 (Q + V_F) 2^-160 (the **hiding term**); square and add Pr[not Good_P]. The total is B_F(Q + V_F), for Forge^end and
for Forge^acc. QED.

**Composition.** Theorem F bounds Adv_fb^Q in E_ideal by B_F(Q + V_F); Lemma W carries it to real wallets inside the
composed bound of 3.3, where QW1/fbrnd is one of the hidden derivation domains. At Q = 2^128 it changes no printed digit
of 3.3.

### 4.8 What is open in F3

- **Review.** Theorem F and Lemma F-L were checked once, by an AI agent (`PROOF-E2-CHECK6.md`): no break found under
  adaptive chosen messages, a forger-chosen randomiser, multi-target search over the population, the case where the
  forged chain start equals a hidden owner value, and the per-query criterion; one gap (the index rule, fixed in
  revision 4). The round-10 external reviewer examined revision 4's Theorem F: no forgery, arithmetic right, "not yet
  correct as written", six repairs asked (4.7), all made in revision 5. External review round 11 examined revision 5's
  Theorem F: **"GO after local corrections"** (game order, freshness; 2^-59.46 and convexity stand); revision 6 makes
  the corrections (4.7). **Revision 6's Theorem F has not been checked by anyone**, and no human has examined any
  version. It leans on Lemma H and Lemma S' of `PROOF-E2-QROM.md`, which an
  external reviewer examined in rounds 8 to 10, and through Lemma S' on Zhandry's bound as cited there.
- **The hidden-start case.** Step 5.5's case "the forged chain start equals a hidden owner value" is paid for by the
  hiding term (validator calls inside S(t), mu_k). The checker recalled, from memory and without checking, that a gap
  of this kind in the published SPHINCS+ proof is what Hülsing and Kudinov 2022 repairs; we have not read that paper
  either (next item), so we make no claim about the relation.
- **The published reductions could not be read.** Hülsing and Kudinov, "Recovering the tight security proof of
  SPHINCS+" (ASIACRYPT 2022, ePrint 2022/346) and Bernstein, Hülsing, Kölbl, Niederhagen, Rijneveld and Schwabe,
  "The SPHINCS+ signature framework" (CCS 2019, ePrint 2019/1086) both answered 403 when we tried to fetch them; we did
  not try other routes. Hülsing, "W-OTS+" (AFRICACRYPT 2013) and Hülsing, Rijneveld and Song (PKC 2016) were not read
  either. Theorem F does not use them: it is a direct reduction in the QROM note's framework. From memory only, and
  unchecked, those papers prove tweakable-hash properties of random oracles with bounds of the same form,
  a constant times (q + 1)^2 2^-n per property; we do not quote their constants.
- **State.** Theorem F assumes RC5 (one signature per key) and the device assumption A_dev (no undetected clone, no
  rollback; 2.1). Section 5 makes RC5 a signer rule, but no rule can check A_dev, so F3's bound is conditional on the
  signer hardware, as for any stateful hash-based scheme. Section 5 also gives up the fallback of every pre-restore
  address. A stateless recovery leaf is not specified (5.4, RC6).
- **Consensus.** Leaf version 0xC8 under D40, its validation budget, and D40 itself are specifications only.
- **NIST conformance.** NIST SP 800-208 section 8.1 forbids exporting private keying material of stateful
  hash-based keys; a seed backup is such an export. F3 under a backed-up root is not SP 800-208-conformant, and RC5
  and RC6 are our substitute for that rule.

## 5. (d) Recovery (new in revision 3; rebuilt in revision 5)

### 5.1 The rebasing attack (round-9 reviewer). Status: attack against a wallet that violates DESC.

Single chain. An old address alpha with (t, B, sigma, G) has released some epoch, so g_1 is public (a release of
position q shows every g with position at most q). A wallet restored from the backup does not know alpha's
descriptor, reuses the same labels, rebuilds t, B, sigma and G, and picks a new birth epoch e_0'. The new program
differs (its leaf holds le24(e_0')), yet its first epoch key kappa_new = SH("SE2/key", sigma || le24(e_0') || g_1, 40)
is computable from public data: the attacker registers its own intent while that epoch is open and spends normally.
With two chains the same happens through an exposed f_i and g_{q(i,0)}. In the model this is two addresses with equal
t, which the bounds count as B_coll; for such a wallet that event has probability one. It is not a counterexample to
the theorems (it violates their one-creation premise, `PROOF-E2.md` revision 9 premise DESC), but the specification
must forbid it.

**It also breaks F3.** The labels fix B, and B is the fallback leaf: both births share P, x[o][k] and R_o. Spending
both coins through the fallback signs two intents with one one-time key, which breaks that key. `proof_e2_e2e3.out`
A10 runs both effects with real SHAKE256 (the new key from public g_4; B equal for both births). Its toy also put the
birth into the fallback labels; revision 5 binds the address secret only (RC0, 5.4 says why), so two births of one
label still share B, and F3's one-time use rests on RC1 and RC3 (the owner issues one birth per label and never creates
after a restore) and, for births an attacker builds, on Theorem RC (5.5).

### 5.2 The alternative-birth attack (round-10 reviewer). Status: attack against revision 4's policy; run at full size.

Revision 4's RC3 rebuilt descriptors by scanning: per label it computed G once and tried every birth epoch e_0 against
the chain. The round-10 reviewer showed that a unique match on chain is not provenance. In the model the subtree B is
public from setup and the anchor G from creation, so anyone can build A(e_0) = Branch40(Leaf40(0xC6, G || le24(e_0) ||
pcode), B) for any eligible e_0: a different program over the same secret chain. The reviewer's counterexample (single
chain, Lambda = 1, P = 6, M_T = 3):

1. The original device issues A with birth e_0 = 100. Nobody funds it yet.
2. The attacker funds A' = Branch40(Leaf40(0xC6, G || le24(90) || pcode), B), birth 90.
3. The original device is lost. The restored device scans, sees only A' on chain, finds e_0 = 90 as the unique match
   and adopts it.
4. The restored wallet registers a spend of A' in epoch 101 and releases g_12 (position 101 - 90 + 1) at height
   614 = (101 + 1) 6 + 3 - 1, the earliest W2 allows.
5. A payer funds A at height 615.
6. The attacker registers a theft intent for A in epoch 102 at height 616 and spends at 621. Epoch 102 of A has epoch
   index 2 and needs g_3 = 9 backward steps from g_12.

No clone, rollback, one-time-key reuse, fork or hash break is used; RC4 noticing the second birth later cannot revoke a
disclosed value. `proof_e2_e2e5.out` V1 runs every step at full size with real SHAKE256 (40-byte values, 1,023-step
chain): the scan's unique match is A' (birth 90); the restored wallet's own spend of A' validates; the attacker's g_3
equals A's; the theft spend passes V3 to V7 at height 621. The reviewer checked the same with 40-byte SHAKE256 steps.
It does not violate RC1 as an invariant (the owner issued one descriptor); it shows that RC3 and RC4 do not enforce
DESC: the restored wallet paired the address secret with a second descriptor.

### 5.3 Why a static backup cannot carry one-time state

The 32-word backup is the same before and after any number of signatures. A restore cannot tell from it which labels
were used, with which descriptors, or which F3 keys signed. The chain shows confirmed funding, registrations and
fallback spends, but not an address that was shown to a payer and not yet funded, nor a fallback signature that was
released and withheld. So no rule that reads only the backup and the chain can resume one-time state safely; and a
reserved recovery key bounds one recovery, not repeated restores from the same backup (the reviewer's point).
NIST SP 800-208 reaches the same conclusion for stateful hash-based keys: its section 8.1 requires the module to store
the incremented index in non-volatile storage before exporting a signature and forbids exporting private keying
material; its section 9.1 warns that two signatures under one one-time key allow forgeries. **What the backup can carry
is the derivation itself:** with birth binding (RC0) a descriptor is recomputed from the root and checked against the
chain, so the descriptor needs no storage and no authentication; only F3's signing state stays unrecoverable (RC6).

### 5.4 Policy QW1-REC, revision 5. Status: specification.

A **creation descriptor** D_alpha = (version, account, c, idx, cand, beta), with the birth beta = (e_0, pcode, vf)
(2.3), holds the public parameters of an address; it contains no secret.

- **RC0 (birth binding; revision 5, round 10).** t_alpha = Der("QW1/e2addr", account, c, idx, e_0, pcode, vf) (2.3);
  every chain value of the address therefore depends on its birth. The birth space is fixed at setup
  (N_beta <= 2^25.46 per label). **The fallback labels are not birth-bound**, for three reasons: it is not needed (the
  attack needs the delayed-path chain; two births of one label can share F3 only if the owner issues both, which RC1
  forbids, or on the event Spoof of 5.5); binding B would let an adversary steer the salt through the birth the owner
  picks (the owner's e_0 depends on timing an adversary can influence, and B is public), the effect premise R's setup
  caps exist to stop (`proof_e2_r8.out` R4); and it would add F3 key generation, about 5,000 Keccak-f, to every scanned
  birth.
- **RC1 (create once, never rebase).** A label (account, c, idx) receives at most one descriptor, hence one birth,
  ever, across all devices and restores. The descriptor is written to durable storage before the program is shown to
  anyone, and it is never edited.
- **RC2 (one active device per root; revision 5, round 10 point b).** At any time one device acts on a root (creates
  addresses, registers, signs). Other devices hold no root; a watch-only device holds descriptors and public data
  only. Revision 4 let several devices share a root with disjoint label ranges, which A_dev clause 1 does not allow;
  that multi-device case is not analysed here. A user who wants several signing devices uses several roots. That no
  other device acts anyway (a clone) is A_dev, not part of RC2.
- **RC3 (a restored root never creates; recognition by recomputation; revision 5).** A wallet restored from the backup
  creates no address under the restored root. It rebuilds descriptors by scanning: for each label below the label cap
  C_lab, **in fixed index order** (2.3), it recomputes the label's accepted candidate as creation did, hence B. For
  this to be reproducible, W9's duplicate-salt check (3.4) compares a candidate's salt with the accepted salts of
  every **earlier label in index order below C_lab, created or not**, at creation and at a restore alike; under
  W10-F3 an honest discard depends only on salts, so the accepted candidate of each label is a deterministic function
  of the root (final pass, check 7B finding 6: the draft said "in the creation order", which a restore cannot know;
  `proof_e2_r11b.out` C5 shows on a toy that a creation-order check is not reproducible and an index-order check is; a
  device that deviated would differ only on a repeated 128-bit salt, probability at most C_lab^2 2^-129, a liveness loss). **RC3's determinism** is a property of the wallet program, which has no population-wide cap:
  the budget cap TB of 5.6 item 4 exists only in the analysis experiment E_ideal^TB, where it can make a label's
  accepted candidate depend on other roots' salts; E_ideal^TB and the uncapped E_ideal (the one Lemma W relates to real
  wallets) differ only on the setup event TB_fire, which is charged (eps_TB, 5.6 item 4; third part of revision 7,
  check 9 finding 1). For each birth beta of the birth space (2.3) up to the current epoch it computes t = Der(label, beta), the
  chain, G and the program Prog(lambda, beta); it **binds a D40 program X of the chain view it reads to (lambda, beta)
  if and only if Prog(lambda, beta) = X and no other scanned pair gives X**. Bound descriptors go to durable device
  storage. Found coins are spent by their own descriptors to addresses of a **fresh root** (a new backup), and the scan
  continues for late funds. Scanning fewer labels or births (a gap limit) is safe: it can only miss coins. **Hints:**
  descriptor hints from any source (an old export, the payer, an indexer, a MAC'd store) may shorten the scan; a hint
  is accepted only if its recomputed program equals an on-chain program, so hints need no authentication; a hint
  outside the birth space, or naming a label at or above C_lab, is ignored, so the scanned set never exceeds the
  N_A N_beta pairs that Theorem RC counts.
- **RC3' (any scan counts as a restore; third part of revision 6, check 8 finding 3).** A device that evaluates the
  candidate leaf input c(lambda, beta) of any pair of a root other than the pair it is creating (an RC3 scan, a
  "verify recovery" or backup test, a dry run, a test vector computed from a real root) never creates an address under
  that root again; from then on it is a restored wallet for RC3. Backup tests, like F3 self-tests (FB-R, 4.5), use a
  separate test root. Without this rule nothing stops the active device from scanning and then creating more labels,
  and Lemma DP's premise D2 (5.6 item 4: no owner evaluation of a label's candidate leaf inputs before its issuance)
  would not hold for the labels created after the scan. With it, every scan of a root runs after that root's last
  creation, and "the issued set of a root is final at its first scan" (5.5 step 3) describes the run.
- **RC4 (ambiguity fails closed).** If a program of a scanned view matches two scanned pairs, or two programs are bound
  to one label, the wallet signs nothing for any coin of that label, through either path, and reports it. Under RC0 and
  RC1 either case needs a Spoof or a tree collision (5.5).
- **RC5 (F3 state).** A signer uses fallback key o of an address only if its durable, non-rollback state records o as
  unused, and it records o as used in non-volatile storage before the signature leaves the device (the SP 800-208
  section 8.1 rule; a monotonic counter where the hardware has one). The private material is never exported in a form
  that carries no state, except the root backup, which RC6 handles. (Revision 3 added "a signer that may have been
  cloned counts as ambiguous"; revision 4 replaced that sentence by the device assumption A_dev of 2.1.)
- **RC6 (no fallback after a restore).** A restored or imported signer never uses an F3 key of any address that
  existed before the restore: the state of those keys is unknown (5.3). Coins of such addresses move by the delayed
  path while epochs remain (5.7). An address may also commit, beside F3, a **separately committed stateless recovery
  leaf** for this case; no such leaf is specified here. We know of no proved hash-only stateless scheme near 3.4 kB at
  this target; a SPHINCS+-style scheme at n = 40 would be much larger. The reviewer points to SHRINCS as exploring a
  compact stateful key with a larger stateless recovery; we have not read it, and the reviewer notes that it targets
  NIST category 1 and that its proof is unfinished. Without such a leaf, a pre-restore address whose epochs are
  exhausted is frozen; "Recovery window" below quantifies when that happens.
- **Scope of RC5 and RC6 (round 10, point d).** They handle fallback-key reuse, and only under A_dev. They do not
  authenticate the delayed-path descriptor; RC0, RC3 and Theorem RC do.
- **RC7 (outstanding records; revision 5, round 10 point a).** Wallet rule **W1'** (every device): a record for epoch
  e is computed only when the device's checked view has reached epoch e - 1 (tip >= (e - 1) P_alpha). This allows W8's
  self-carry, one epoch ahead, and nothing further. After a restore whose checked view has tip h_R, the restored wallet
  registers a pre-restore address only for epochs **e >= e_R = floor((h_R + W) / P_alpha) + 2**, with W the margin of
  the network premise **NV(W)**: no pre-restore device's checked view ever had a tip above h_R + W. Under W1' and
  NV(W), every pre-restore owner record and every pre-restore release of the address is for an epoch below e_R
  (`proof_e2_e2e5.out` V4 checks this on a grid of 149,835 cases; without W1', a record computed long before the loss
  and broadcast later by a relay meets the restored wallet's first epoch). We chose to exclude outstanding records
  rather than prove the multiplicity case (two owner records for one coin and epoch), for which the reviewer found no
  theft but which the theorems do not cover.
- **RC8 (sweep before mid-life; final pass, check 7B finding 4).** The active device spends the coins of every funded
  address to a fresh address of the same root before the address's age (current height minus e_0 P_alpha) reaches
  L P_alpha / 2 blocks. It costs one spend per address and one label. It bounds what a loss can freeze, for the
coins that meet its age invariant at the loss (below).

**Recovery window (final pass, check 7B finding 4).** By RC6 a restored wallet moves a pre-restore coin only by the
delayed path, and by RC7 only in an epoch e >= e_R. The address has epochs e_0 to e_0 + L - 1, so a coin is
recoverable only if e_R <= e_0 + L - 1, that is only if the restore's view tip satisfies
**h_R - e_0 P_alpha <= (L - 2) P_alpha - 1 - W** (`proof_e2_r11b.out` C3, by brute force on small parameters). This is
necessary, not sufficient: liveness after a restore (Theorem 2 for the restored segment) is not proved (5.7). A
restore whose tip fails this condition leaves no eligible epoch for this restore, and so does a payment that reaches a
pre-restore address after its window (revision 8, external review round 13: revision 7 said "freezes the coin for
good", which claims more than a condition on the current restore tip h_R shows).
The window L P_alpha, at 10 minutes a block (C3; the restore deadline is 2 P_alpha + 1 + W blocks shorter):

| Lambda (L) | P = 6 | P = 12 | P = 36 | P = 144 |
|---|---|---|---|---|
| 1 (1,023) | 42.6 days | 85.2 days | 255.8 days | 2.8 years |
| 4 (255) | 10.6 days | 21.2 days | 63.8 days | 255 days |

So a restore more than six weeks after creating a P = 6 address recovers none of its coins, and at Lambda = 4 the
limit is ten days. With RC8, every funded address **that meets RC8's age invariant at the loss** (younger than about
L P_alpha / 2) leaves a restore within L P_alpha / 2 - 2 P_alpha - 1 - W blocks of the loss an epoch for each of its
coins. RC8 does not guarantee the invariant (`PROOF-E2.md` revision 13, external review round 12): a deposit that
reaches an old address after its sweep, or a sweep that a reorganisation removes so that the coin stays at the old
address past mid-life, leaves a coin that violates it, and the half-window margin says nothing about that coin. The
spend window remains a necessary age condition only. The margins: 21.2 days (Lambda 1, P 6), 5.2 days
(Lambda 4, P 6), 509.5 days (Lambda 1, P 144) at W = 0 (C3). Wallets for long-term storage should therefore use
P = 144 and Lambda = 1. This is a liveness limit, not a safety issue: the bounds of 3.3 still protect a frozen coin;
it is lost to its owner, not exposed to others. Lifting the limit needs the stateless recovery leaf of RC6, which is
not specified.

**DESC wording (round 10, point c).** The premise the theorems need is, in the reviewer's words: **no derivation label
is reassigned to a different address or creation descriptor**. A restore recomputes labels; under RC0 a recomputed
label determines its birth, hence its address. `PROOF-E2.md` section 3 uses this wording since its revision 11.

**Restore cost (`proof_e2_e2e5.out` V3).** Nothing changes on chain or at creation (one Der call either way). The scan
costs 1,024 to 1,027 Keccak-f per birth (Der, chain top, 1,020 or 1,023 chain steps, leaf, branch) instead of about 2,
because the chain now depends on the birth. With every valid pcode (22) and one variant there are 47,450 births per
label per year of history (P = 6: 8,760 epochs a year), so 48.7 million Keccak-f per label-year, about 500 times
revision 4's scan: about 49 s per label-year at 10^6 Keccak-f per second, 6.8 hours for 100 labels over 5 years (0.7
hours at 10^7 per second). A wallet that fixes one pcode per account needs 9.0 million per label-year (1.25 hours for 100
labels over 5 years at 10^6 per second). Hints reduce the scan to one birth per hinted coin. The scan runs once per
restore and in parallel.

*Alternative not adopted: authenticated descriptor provenance.* A MAC under a root-derived key over each descriptor,
stored outside the chain (or a trusted pre-loss record), checked on restore, failing closed when unavailable, would
also give RecoveredDesc = OriginallyIssuedDesc, with no on-chain cost and no change to the AC proof. We did not adopt
it because (1) it needs storage outside the chain that survives the loss of the device, which is the case recovery
exists for, and without that storage every coin of the lost device is frozen; (2) whoever holds the store can withhold
it or serve an old copy, which freezes coins of descriptors written after the copy (safe, but a liveness loss an
attacker can cause); (3) the root-only backup would no longer restore spending. Birth binding gets the same equality
from the root alone, at the price of scan time. A MAC'd store can still serve as a
hint store under RC3, where it needs no authentication.

### 5.5 Theorem RC (recovery provenance). Status: proved in draft (revision 7: the mass and Spoof steps rebuilt on Gamma through a reference run, after external review round 12; unchecked).

*Notation.* Prog(lambda, beta) = Branch40(Leaf40(0xC6, S(lambda, beta)), B_lambda), with S(lambda, beta) =
G(lambda, beta) || le24(e_0) || pcode (single chain; F || G || le24(e_0) || pcode with two chains), computed from
t(lambda, beta) of RC0. **I** is the set of pairs (lambda, beta) issued by the devices that acted before the restore; by
RC1 it holds at most one birth per label, and **OriginallyIssuedDesc(lambda)** is that birth. **RecoveredDesc(lambda)**
is the birth the RC3 scan binds to lambda, if any. The **full scan range** is the N_A N_beta pairs of the labels below
C_lab and the birth space (2.3, RC3). **R_t** is the range a restore scan **actually examines** at time t: the pairs
of its root below C_lab whose birth is in the birth space up to the height of the view it reads, restricted by its gap
limits and extended by the hints it accepts (a hint outside the birth space or at or above C_lab is ignored, RC3), so
R_t is always a subset of the full scan range. **Spoof** is the event that **there exists a scanned view containing such
a program**: some restore scan, at some time t, reads a chain view (blocks later reorganised away included) that
contains a D40 program X with X = Prog(lambda, beta) for a pair (lambda, beta) in R_t that is not in I. (Revision 6
wrote "some D40 program in every chain view any restore scan reads", which can be read as a different event; external
review round 12, edit a.) **Scan_I at time t** is the comparison scan over **I_root and R_t** (the intersection), with
I_root the issued pairs of the scanning root: it reads the same view as the real scan, binds X to (lambda, beta) in
I_root and R_t if X = Prog(lambda, beta) and no other pair of I_root and R_t gives X, and applies **RC4's two tests
identically**. **N_X is a rule of every run** (round 12, edit b; third part of revision 7, check 9 finding 3): it
restricts the adversary and the ledger, whatever the oracle answers, so that the views read by all scans of all roots
hold at most N_X distinct D40 programs in total. The real run, Aux', the masked run M, the comparison run and the
unhalted reference run Ref of step 2 are experiments of this form with the same adversary, so the rule holds in each of
them, Ref included. (Revision 7 said "the comparison run reads the same views, so the cap holds there too", which
covers M with Scan_I up to the first Spoof but not Ref, whose views can differ from M's off Gamma and after the first
Spoof. Equivalently, step 4 needs the union only over the programs of the views read up to the first Spoof, which on
Gamma are M's.)

**What revision 5 got wrong (external review round 11).** (1) Its proof said that, in the masked run, the program of a
never-issued pair "is uniform given everything the adversary, the validators and the relays see", and charged 1/N per
pair and scanned program. That is false against the issued program of the same label: the two programs share B_lambda,
so they are equal when the two leaf values are equal (1/N; Good' does not exclude it, since leaf values are not in the
table V) or when the branch hash collides at two distinct inputs, in all **2/N - 1/N^2** (`proof_e2_e2e6.out` G1).
(2) It used the Good'-projected per-call mass of Corollary P' and displayed the result as an unconditional probability,
without charging Pr[not Good'] or Pr[B_salt]. (3) It identified a branch input's label by one of its words, while a
sorted branch input can hold the public B_lambda in either word. (4) It argued repeated, adaptive scans in prose. The
union term of the old display survives; the exceptional events are now charged, so the bound at Q = 1 is much larger.

**What revision 6 got wrong (external review round 12).** Its step 2 computed the per-call masses "in the pool run,
where the pool values are i.i.d. and independent of the adversary's registers". After an issuance that is false on a
collision: issued slot s_1, unheld sibling s_2, z = sort(s_1, B), issued program p = H(z). If s_2 = s_1, the "at least
one unheld slot" rule keeps z masked, a query at z returns R(z), and an answer other than p reveals s_2 = s_1. Good'
allows this, and the same happens across labels (an unheld slot of another label whose sorted branch input equals the
issued one). Revision 6 put "not B_treeown+" inside the terminal event E, but that does not put it in the per-call
masses mu_k of Lemma H. `proof_e2_e2e7.out` H1 (c) runs the collision on two exact toys, within a label and across
labels: an answer other than p at the issued input occurs exactly on the outcomes where an unheld slot repeats it.

**Theorem RC (revision 7).** Under RC0, RC1, RC3, RC3', RC4, A_dev and, for (ii), the premises listed below:

(i) on the complement of Spoof, for every program X of a view a scan reads that the scan binds to (lambda, beta),
(lambda, beta) is in I and X = Prog(lambda, beta). Hence **RecoveredDesc(lambda) = OriginallyIssuedDesc(lambda)** for
every label the scan binds, and the restored wallet never pairs an address secret with a descriptor other than the one
issued with it;

(ii) in the capped experiment E_ideal^TB (5.6 item 4), for every adversary making Q non-owner calls,

    Pr_{E_ideal^TB}[Spoof] <= Pr[not Good'] + Pr[B_salt] + Pr[B_treeown+] + ( sqrt( N_X N_A N_beta 2^-n ) + 2 Q sqrt(eps_S'^BB) )^2,

and in the **uncapped** E_ideal, the experiment Lemma W uses (revision 8, external review round 13: revision 7 labelled
the capped display "E_ideal"),

    Pr_{E_ideal}[Spoof] <= Pr[not Good'] + Pr[B_salt] + Pr[B_treeown+] + ( sqrt( N_X N_A N_beta 2^-n ) + 2 Q sqrt(eps_S'^BB) )^2
                           + eps_TB,

with Pr[not Good'] < J^2 2^-(n+1), J = N_A N_beta (L + K) (5.6 item 3); Pr[B_salt] <= N_A^3 2^-257, a bound on the
probability of B_salt or the prefix repeat Rep_K, delta_R included (below); eps_TB = Pr[TB_fire and not Rep_K] <=
2^(-1243.252 N_A) (I) and 2^(-1139.252 N_A) (II) (below and 5.6 item 4); **B_treeown+** the event that two distinct owner tree inputs, among the subtree inputs of every label below
the caps, the N_A N_beta candidate leaf inputs and the N_A N_beta pool branch inputs of Lemma DP (5.6 item 4), have
equal outputs, Pr <= (N_T' + 2 N_A N_beta)^2 2^-(b+1); and eps_S'^BB = N_A 2^-n (5.6 item 2). **Theorem RC uses no
ledger premise** (revision 9; external review round 14: standalone RC does not need TD): neither TD, TV, AV nor CB, and
no fork event is excluded, since Spoof is bounded whole; only Lemma BB and the composed bound of 3.3, which re-count
Theorem 1-Q', carry the main theorem's ledger qualification (the Fork_P form).

*Premises of (ii) (round 12, edit c).*
- **W9 and W10.** Every wallet of the population runs W9 in fixed index order over every label below C_lab (RC3), at
  setup in E_ideal; its choices read no hidden value (W10) and an F3 candidate is discarded only on a repeated salt
  (W10-F3, 3.4).
- **Population.** E_ideal fixes at setup the roots of the population and each root's label cap; N_A is the sum of the
  label caps over all roots, labels never issued included; the birth space (N_beta <= 2^25.46 births per label) is a
  version constant; the views read by all scans hold at most N_X distinct programs, a rule of every run (above); the
  budget cap TB of 5.6 item 4 holds in the analysis experiment E_ideal^TB (next bullet but one).
- **F3 subtree.** Each label's subtree B_lambda is the single leaf Leaf40(0xC8, P || R_fb) of its accepted candidate,
  computed at setup from Der outputs (3.4). It lies in the Leaf40 domain under leaf version 0xC8, separated from the
  candidate leaf inputs (version 0xC6) and from every Branch40 input (D5); so the set of pool branch inputs is a
  function of V, of H on the Leaf40 domain and of setup data, and is independent of H and R on the Branch40 domain.
- **Premise R** of 3.4, in E_ideal^TB, fails only on **Rep_K** (an upper bound on that failure, 3.3), a repeated public
  candidate seed P among the at most K = 14 N_A candidate evaluations that the capped setup makes (5.6 item 4), so with
  probability at most C(K, 2) 2^-256 <= delta_R = N_T'^2 2^-257 (a bounded count: revision 8, round 13; revision 7
  applied this allowance to the uncapped run, whose number of candidates is not bounded). This is **absorbed** in the
  salt term through **the fresh-salt coupling of 5.6 item 4, used directly** (revision 9, external review round 14). The
  capped setup and the setup that gives every candidate a fresh uniform salt, with the same seeds, agree on every
  evaluation up to the first repeated seed, so on not Rep_K they agree on the whole setup, and B_salt, a function of the
  setup, holds in both or in neither. Hence **Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]**, with no conditioning on
  not Rep_K. In the fresh setup the salts of distinct wallets are independent and uniform and, by 3.4 item 4, each
  accepted salt takes a given value with probability at most 2^-128 (1 + 2^-63) given the earlier ones, so
  Pr_fresh[B_salt] <= C(N_A, 3) (1 + 2^-63)^2 2^-256 and Pr[B_salt or Rep_K] <= Pr[B_salt and not Rep_K] + Pr[Rep_K] <=
  C(N_A, 3) (1 + 2^-63)^2 2^-256 + delta_R. (Revision 8 stated the salts' independence and uniformity off Rep_K, a
  statement conditioned on no repeat. The setup's length depends on the salts through the discards, so conditioning on
  not Rep_K does not preserve independent salts; the coupling needs no conditioning. `proof_e2_e2e9.out` Y2 prints
  exact toys where Pr[B_salt | not Rep_K] exceeds Pr_fresh[B_salt] while Pr[B_salt and not Rep_K] stays below it.) And
  C(N_A, 3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257 <= N_A^3 2^-257 at N_T' = 16 N_A for every N_A >= 2^32: the left side
  is **less than 0.33333340** times the right (0.333333392705147 at budget I, and at most (1 + 2^-63)^2 / 3 + 2^-24 for
  every N_A >= 2^32; revision 7 wrote "at most 0.33333339", which is false at budget I; round 13; `proof_e2_e2e8.out`
  X5). Section 3.3 still charges delta_R separately as well, which only adds to that bound. "Pr[B_salt]" in the
  displays and the table stands for this charge.
- **The cap TB is charged, not assumed (third part of revision 7, check 9 finding 1; revision 8, round 13).** (ii) is
  proved in the capped experiment E_ideal^TB. Real wallets have no population cap, and Lemma W relates them to the
  uncapped E_ideal. On the same randomness the two runs are the same unless **TB_fire**, the event that the setup,
  stopped at its completion or at the K-th candidate evaluation, is stopped at K with a label left; TB_fire and Rep_K
  are decided by that prefix, which the two runs share. So for every event E, E is contained in
  (E and not TB_fire) or Rep_K or (TB_fire and not Rep_K), the first two are events of the capped run (on not TB_fire
  the runs coincide), and Pr_{E_ideal}[E] <= Pr_{E_ideal^TB}[E or Rep_K] + eps_TB with **eps_TB = Pr[TB_fire and not Rep_K] <= 2^(-1243.252 N_A) (I) and 2^(-1139.252 N_A) (II)** (5.6 item 4).
  The capped display bounds Spoof or Rep_K, since its salt term charges Rep_K (previous bullet); this gives the
  uncapped display. No printed digit moves (`proof_e2_e2e8.out` X4). Revision 7 printed eps_TB = Pr[TB_fire and R] <=
  2^(-1242.803 N_A) and 2^(-1138.803 N_A); its union bound gives only 2^(-1242.8027 N_A) and 2^(-1138.8027 N_A), so
  that second inequality was false (round 13), and revision 8 proves the sharper bound above, which implies it.

| | budget I | budget II |
|---|---|---|
| Pr[not Good'] | < 2^-182.08 | < 2^-166.08 |
| Pr[B_salt], delta_R included | <= 2^-161.00 | <= 2^-137.00 |
| Pr[B_treeown+] | <= 2^-204.08 | <= 2^-188.08 |
| masked union N_X N_A N_beta 2^-n | 2^-222.54 | 2^-214.54 |
| **bound at Q = 1** | **2^-160.999999350** | **2^-136.999999997** |
| **bound at Q = 2^128** | **≈ 2^-30** (above it by a factor 1 + 2^-95.27) | **≈ 2^-22** (factor 1 + 2^-95.27) |
| max log2(Pr/Q) over 1 <= Q <= 2^128 | -158.0 (at Q = 2^128) | ≈ -137.0 (at Q = 1; exactly -136.999999997) |

The table holds for both displays: the uncapped one adds eps_TB < 2^-1000, which moves no printed digit
(`proof_e2_e2e8.out` X4). The per-query criterion is met at both budgets (`proof_e2_e2e7.out` H4 and
`proof_e2_e2e8.out` X4, convex on the grid; the same digits as revision 6's `proof_e2_e2e6.out` G4 and as external
review rounds 12 and 13's recomputations). The constants at Q = 1 are
**proof costs, not spoofing estimates**: they are allowances for events on which the proof stops (three labels sharing
a salt, an equality in the owner table), not attacks that produce a Spoof. Revision 5's display (2^-222.54 / 2^-214.54
at Q = 1) is **withdrawn** as an unconditional bound. Spoof is an admissible event for Lemma W, so the seed terms carry
it to real wallets; 3.3 charges it inside the composed bound through Lemma BB (5.6), whose constants already include
Pr[not Good'] and Pr[B_salt].

*Proof of (i).* The scan binds X to (lambda, beta) only if X = Prog(lambda, beta) for a pair of its range R_t. Off Spoof
that pair is in I, and by RC1 it is the label's only issued birth. A program matching two pairs is not bound (RC4); two
programs bound to one label would be two issued births, which RC1 excludes, or a Spoof.

*Proof of (ii).* Step 1, the exceptional events. Let **Gamma = Good' and not B_salt and not B_treeown+**. Each of the
three events is a function of quantities fixed before the first call and written by no call: V (Good'); the setup
salts (B_salt); H at the owner tree inputs (B_treeown+: the subtree inputs, the candidate leaf inputs, and the pool
branch inputs, which are themselves functions of H at the candidate leaf inputs and of B_lambda). Lemma A' (the real
run and Aux' agree on Good'), the halt at setup on B_salt, and the fact that no run reprograms H at owner tree inputs
give

    Pr[Spoof] <= Pr[not Good'] + Pr[B_salt] + Pr[B_treeown+] + Pr_Aux'[Spoof and Gamma].

Step 2, Lemma H projected on Gamma, and the reference run (revision 7, external review round 12). Lemma H is a hybrid
between two runs on the same randomness omega, the real oracle and the masked one; the pool run of Lemma DP has no
unmasked counterpart, so Lemma H is applied **between Aux' and the masked run M with real leaf values**, both halted at
the first Spoof (third part of revision 6, check 8 finding 1; round 12: "order of hybrids correct"). In M the hidden
set S'_BB(t) holds the re-count's points (the unexposed top, chain and candidate key points of every pre-sampled pair,
the well-formed Hc inputs containing a hidden identity) and, for every pair (lambda, beta) not created by time t, its
candidate leaf input c(lambda, beta) and its branch input sort(H(c(lambda, beta)), B_lambda) (an input is masked if it
is the branch input of at least one pair not created by t). S'_BB(t) is a function of V, of H at the candidate leaf
inputs (part of omega, fixed before the first call and written by no call), of the setup data and of the creation and
exposure records, so H1 to H3 hold in M. Lemma H's per-omega inequality, multiplied by 1_Gamma (Gamma is a function of
omega) and summed in L2 over omega with Minkowski's inequality, gives

    sqrt(Pr_Aux'[Spoof and Gamma]) <= sqrt(Pr_M[Spoof and Gamma]) + 2 sum_k sqrt(mu_k^Gamma),
    mu_k^Gamma = E_omega[ 1_Gamma 1{call k precedes the halt} ||Pi_{S'_BB(t_k)} phi_k^M(omega)||^2 ],

for **every** call k, quantum or classical. For a classical call mu_k^Gamma is the probability of Gamma and of the
hidden-call event (a) at that call, so event (a) is projected on Gamma in the same way (round 12: "for every query mass
incl. the classical hidden-call event").

*The reference run Ref.* Ref is M with three changes. (1) It is **not halted** at Spoof. (2) The restored wallets read
**Scan_I** (at each time t, over I_root and R_t) instead of the real scan, so no owner action evaluates a pair outside
I. (3) The Branch40 oracle is given by **two independent uniform tables C and D**: at an input z that is not yet
**open**, every call is answered from C(z); z **opens** at the issuance of a pair whose branch input it is, the owner's
evaluation there publishes D(z) as the issued program, and from then on calls at z are answered from D(z). Every other
oracle (Leaf40 with the mask R at the candidate leaf inputs of uncreated pairs, chain, key, record, intent) is as in M.

*Coupling.* Let P be the set of pool branch inputs sort(H(c(lambda, beta)), B_lambda) over every pair of every label
below the caps. By the F3 subtree premise, P is a function of V, of H on the Leaf40 domain and of setup data, so the
pool partition is fixed independently of (H, R) on the Branch40 domain. Put **C = R and D = H** on P, **C = H and D = R**
elsewhere. For every fixed P this map is a bijection of pairs of Branch40 tables, so it preserves the uniform product
law: (C, D) are two independent uniform tables, independent of P and of every other part of omega. The swap preserves
the joint law, the F3 subtree pool partition included (H1 (a) checks the bijection for every subtree value and leaf
vector of two toys). **D5 is the premise that carries the law** (third part of revision 7, check 9 nit 6). H1 (a)
draws the pool partition in loops outside the Branch40 tables, so it cannot detect a partition that reads Branch40
values; check 9's K2 runs the law test on full tables, where such a partition, or a subtree value computed from the
Branch40 table, fails it. A law test alone does not detect every wrong swap: "swap nowhere" and "swap everywhere"
preserve the law and are detected only by the agreement test below (check 9's K3).

*Agreement on Gamma.* On Gamma two distinct pairs never have the same pool branch input (that would be two candidate
leaf inputs with equal outputs, inside B_treeown+ if the inputs are distinct and outside Good' if they are equal, or a
sorted alias across labels, inside B_treeown+; check 9 nit 5), so M's "at least one pair"
rule reduces to: an input of P is masked exactly while its single pair is uncreated. Call by call: at an input outside
P, M answers H = C and Ref answers C (it never opens); at the pool input of an uncreated pair, M answers R = C and Ref
answers C (not open); at the pool input of a created pair, M answers H = D and Ref answers D (open), and the issued
program is H(z) = D(z) in both. The restored wallets read the real scan in M and Scan_I in Ref, which give the same
output up to the first Spoof (step 3). So **on Gamma, M and Ref have the same transcript, registers, creation and
exposure records and hidden sets up to the first Spoof, and Spoof occurs in M exactly when it occurs in Ref** (H1 (b),
pointwise on both toys). Off Gamma the runs can differ, and only on Coinc' (H1 (c)).

*In Ref no unheld slot determines an answer or a scan output.* In Ref every Branch40 answer at an input that is not
open is C, whichever inputs belong to P; the Leaf40 answers at the candidate leaf inputs of uncreated pairs are R; and
Scan_I reads only issued programs, which are D at open inputs. So the slot value H(c(lambda, beta)) of a pair not
created by call k, and D at a pool branch input that is not open, are read by no call and by no owner action of Ref
before call k (H1 (d): Ref's transcript is a function of the public data, the issued slot value and C, D). **For V in
Good'**, given Ref's state at call k, V and the setup data, such a slot value is therefore uniform. Good' is needed:
if two pairs had the same candidate leaf input (equal anchors, possible only off Good'), the "unheld" slot of an
uncreated pair would be the slot of a created pair, which the owner has read (third part of revision 7, check 9 nit 4;
`proof_e2_r13b.out` T4). It holds in Ref given Good' alone, **without conditioning on not B_salt or not B_treeown+**;
after conditioning on Gamma it is false (two slots of a label are then distinct, so an unheld slot avoids
the issued value; H1 (e) prints this), and the proof never uses it there.

*The masses: surviving good mass bounded by the reference mass.* Since the states agree on Gamma before the halt and
the hidden set is the same function of them,

    mu_k^Gamma = E[ 1_Gamma 1{k precedes the halt} ||Pi_{S_k} phi_k^Ref||^2 ] <= E[ 1_Gamma ||Pi_{S_k} phi_k^Ref||^2 ].

*Relaxing Gamma: the salt restriction is kept in every term that uses m (revision 8, external review round 13).*
Gamma is relaxed to **Good' and not B_salt** for every oracle domain, never to Good' alone where a count uses m: the
multiplicity m = 2 (at most two labels share a salt) holds only outside B_salt, and revision 7 relaxed the leaf, chain
and key terms to Good' and then used m = 2 for the chain and record counts. (An equivalent route, which the reviewer
also allows, gives salt-halted runs dummy queries; it is not used here.) The salts are setup data (the first 16 bytes
of the F3 leaf outputs, 3.4), fixed before the first call and written by no call, and B_salt is a function of them. So

    mu_k^Gamma <= E[ 1_{Good'} 1_{not B_salt} ||Pi_{S_k} phi_k^Ref||^2 ]
               = sum over admissible salt setups sigma of Pr[sigma] Pr[Good' | sigma] E[ ||Pi_{S_k} phi_k^Ref||^2 | Good', sigma ],

where a salt setup is **admissible** if it lies outside B_salt. *Weighting by the measured query domain.* Fix an
admissible sigma. Measure the input register of call k of Ref in the computational basis (a thought experiment for the
calculation; Ref itself does not measure); its outcome w has, given Ref's state, the law ||P_w phi_k^Ref||^2, and
||Pi_{S_k} phi_k^Ref||^2 = Pr[w in S_k | Ref's state]. Inputs of different oracle domains are distinct, so with
**weights omega_D(sigma) = Pr[w in domain D | Good', sigma]**, the measured query-domain probabilities under the
reference distribution given Good' (they sum to one over the domains D),

    E[ ||Pi_{S_k} phi_k^Ref||^2 | Good', sigma ] = sum_D omega_D(sigma) Pr[w in S_k | w in D, Good', sigma].

For each domain the per-point bound below holds **for every measured input w of D, given Ref's state at call k, Good'
and sigma**; the adversary's adaptive, superposed choices only set the weights. *Common weights (revision 9, external
review round 14).* The same Good'-conditioned weights omega_D(sigma) serve every domain, and the Good' normalization
is applied domain by domain. Let **j = j(sigma)** be the actual number of coordinates of the table V for the setup
sigma (j <= J; revision 10, external review round 15: the population bound J <= N_A N_beta (L + K) is used only for
the birthday estimate of Pr[not Good'], or the table can be padded explicitly to J coordinates; revision 9 wrote J in
both factors, and with j < J the bound (N - J + 1) / N on Pr[Good' | sigma] need not hold). For a non-branch domain,
Corollary P''s argument in Ref gives, for every measured input w of D,
**Pr[w in S_k | w, Ref's state, Good', sigma] <= c_D / (N - j + 1)** (each hidden coordinate the point must match is
uniform on at least N - j + 1 values given the transcript and Good', Lemma L'(iii); N = 2^n), and
**Pr[Good' | sigma] <= (N - j + 1) / N** with the same j (Corollary P''s normalization for the fixed sigma: on the
event that the first j - 1 table values are distinct, the last is uniform given them and must avoid them), so the
product is at most c_D / N. For the branch domain the slot-uniformity bound gives c_D / N given Good' directly, and Pr[Good' | sigma] <= 1.
Hence

    Pr[Good' | sigma] E[ ||Pi_{S_k} phi_k^Ref||^2 | Good', sigma ]
        = sum_D omega_D(sigma) Pr[Good' | sigma] Pr[w in S_k | w in D, Good', sigma] <= sum_D omega_D(sigma) c_D / N <= max_D c_D / N,

because the omega_D(sigma) sum to one; summing over the admissible sigma with the weights Pr[sigma] gives
mu_k^Gamma <= max_D c_D 2^-n = N_A 2^-n (N_A is the largest constant at both budgets, `proof_e2_r14b.out` E4). This is
why the maximum over domains is justified for adaptive quantum queries. Revision 8's paragraph on a "literal form"
with **mixed weights** (the unconditioned weight Pr[w in D | sigma] for the non-branch domains) is **deleted**:
replacing the weights by Pr[w in D | sigma] is not justified for adaptive queries (round 14), and the common-weight
argument does not need it. `proof_e2_e2e9.out` Y1 checks the argument exactly on a one-call toy with five adaptive
policies (the conditioned and unconditioned weights differ under four of them; the toy does not show that the mixed
form is false). The domain bounds:
- **Branch40 inputs (c = 2 m N_beta).** With sigma admissible, at most m = 2 labels share a salt, hence a B value. An
  input w = (w1, w2) is hidden at call k only if one word is B_lambda for some label lambda (at most 2 m labels over
  both positions) and the other word is the slot value of a pair of lambda not created by call k (at most N_beta).
  Given Ref's state at call k, V in Good' and the setup data (which fix sigma and every B_lambda), each such slot value
  is uniform (above), so Pr[w hidden] <= **2 m N_beta 2^-n** for every w.
- **Leaf40, chain-top, chain and key inputs (c = N_A, m N_beta and 64 m L N_PV).** Ref is the AC masked run of the
  pre-sampled indices with its Branch40 answers taken from C and D, which are independent of V and of H at the
  candidate leaf inputs, and its owner actions read V only where M's do (Scan_I reads issued values only). So Lemma L'
  and Corollary P' hold in Ref with their proofs, for the fixed setup sigma, and **Corollary P' with its Good'
  normalization** (c_D / (N - j + 1) given Good', times Pr[Good' | sigma] <= (N - j + 1) / N, j = j(sigma); above) bounds these parts by
  N_A 2^-n (candidate leaf inputs; this count does not use m), m N_beta 2^-n (top and chain) and 64 m L N_PV 2^-n
  (record fields), the counts of 5.6 item 2, with m = 2 because sigma is admissible.
So **mu_k^Gamma <= max(64 m L N_PV, N_A, m N_beta, 2 m N_beta) 2^-n = N_A 2^-n = eps_S'^BB**, **without claiming i.i.d.
slots after conditioning** on Gamma. The hybrid term is at most 2 Q sqrt(eps_S'^BB). (H1 (e) checks on both toys, for
every policy and both calls, Pr_M[Gamma and call k hidden] = Pr_Ref[Gamma and call k hidden] <= Pr_Ref[call k hidden]
<= the uniform-slot bound.)

Step 3, adaptive repeated scans. At the first scan of a root its issued set is final (RC3, RC3', A_dev clause 1; by
RC3' any scan counts as a restore); other roots keep creating, which changes nothing for this root's scan range. Claim:
at a scan at time t that reads no program equal to the program of a pair of R_t outside I, the real scan and Scan_I
(over I_root and R_t) give the same output. Indeed every match of a program of the view against R_t is then a match
against I_root and R_t, so the uniqueness tests coincide; and RC4's second test, two programs bound to one label,
cannot fire on either side, since each side binds only programs equal to the program of the label's single issued
pair. Both read the same view, so the N_X cap is the same. So the masked run with the real scan and the run with Scan_I
agree up to the **first Spoof**, the first scan whose view holds a program of a pair of its range outside I, and the
halted runs are the same run. With Scan_I the restored wallet's choices read a function of the views and of the issued
programs, which are public from creation, so W10, and with it Lemmas L' and DP, hold until the halt, and in Ref
throughout.

Step 4, the union, in Ref. For a label of a restored root, its **never-issued roots** are the programs of its pairs
outside I. Let **Coinc'** be the event that two distinct (label, slot) pairs have the same pool branch input. It is a
function of the setup data, V and H at the candidate leaf inputs, and it is contained in **B_treeown+ or not Good'**:
within a label it means two equal slot values at two distinct candidate leaf inputs (an owner collision, the leaf half
of the round-11 collision); across labels it means a slot value equal to another label's B or slot value (an alias;
`proof_e2_e2e6.out` G2 checks every cross-label alias on a toy), an owner collision when the inputs are distinct and a
failure of Good' when two pairs have the same candidate leaf input (equal anchors). (Revision 7 said that Coinc'
implies B_treeown+; two equal slots at the same candidate leaf input are not an owner collision, which needs two
distinct inputs. Gamma excludes both events, which is all the proof uses; third part of revision 7, check 9 nit 5;
`proof_e2_r13b.out` T3 enumerates a toy where Coinc' holds without B_treeown+, with equal anchors.) Pool branch inputs are Branch40 inputs and the F3 subtree inputs are Leaf40 inputs, so they
never coincide (D5). So Gamma is inside not Coinc', and by the agreement on Gamma (Spoof is the same event in M and Ref
there)

    Pr_M[Spoof and Gamma] = Pr_Ref[Spoof and Gamma] <= Pr_Ref[Spoof and not Coinc'].

In Ref the program of a pair outside I is H = D at its pool branch input (the coupling puts D = H on P). Off Coinc' that
input is never open, since the open inputs are the pool inputs of issued pairs and they are distinct from it; so D
there is read by no call and no owner action of Ref (Scan_I never evaluates it), and it can be sampled after the run,
after every program X of every view is fixed, issued programs included (H at a distinct input: the branch half of the
round-11 collision). Each of the at most N_X distinct programs (N_X is a rule of every run, Ref included; Notation) equals a given
never-issued root with probability 2^-n,
and there are at most N_A N_beta pairs, so **Pr_Ref[Spoof and not Coinc'] <= N_X N_A N_beta 2^-n** (H1 (f) checks the
per-program, per-pair equality Pr_Ref[X = D(z_u) and z_u not open] = Pr_Ref[z_u not open] / NO exactly on both toys;
its printed policy has Pr_M[Spoof and Gamma] = 0 on both toys, so the Spoof step is tested with a positive Spoof
probability only by check 9's K3, where Pr_M[Spoof and not Coinc'] > 0 for every policy; check 9 nit 6).
*Halting (check 8 finding 8).* There is no circularity: Spoof is **evaluated in the unhalted run Ref**, whose scans are
Scan_I and never read D at an unopened input, so those values can be sampled after the run; and on Gamma, Ref agrees
with the halted M up to the first Spoof, so "some scan reads a never-issued program" is the same event in both. Steps 1
and 2 with this bound give the display. QED.

*Qualifications (external review round 11).* Theorem RC is about the bindings a scan makes, not about whether every
issued coin is found.
- **Shared programs.** Two issued pairs of two labels can have the same program without any Spoof (an owner tree
  collision, inside B_treeown+). RC4 then declines both labels: a liveness loss, never a wrong binding.
- **Gap-limited scans.** A scan with a gap limit compares fewer pairs; (i) and (ii) hold for it, since its range is
  smaller, but it can miss a coin.
- **Reorganised funding.** A binding made from a view whose funding block is later reorganised away stays a correct
  binding (off Spoof the pair is issued), but the coin may not exist on the final chain; the wallet takes the funding
  status from its current view. Spoof and N_X count the programs of every view read, reorganised ones included.

*What the attacks of the work order give* (`proof_e2_e2e5.out` V2, real SHAKE256, scan over 528 births: e_0 from 80 to
103 and all 22 valid pcodes). Programs an attacker builds from public data: the round-10 A' (public G, e_0 = 90);
the genuine e_0 with another valid pcode; the genuine e_0 and pcode with another subtree; the genuine fields under leaf
version 0xC4. None is recognised. With revision 4's label-only derivation the first two are recognised. Reusing every
genuine field gives the genuine program A, and binding it is right: after the payer funds A the scan binds it to birth
100 only. Formats O and D32 are outside the scan (vf names D40). Every public field the scan reads is an input of Prog,
and Prog also hashes the hidden G of the claimed birth, so **a unique match on chain equals authenticated provenance,
up to Spoof**.

*A second line of defence, not used by the theorem.* Even on Spoof, a spoofed birth has its own t, so a release made
for it reveals nothing about any issued address. V2 shows the owner's own chain for birth 90 does not even end in A's
anchor, so the owner could not spend A' at all.

*Repeated restores and races between loss and funding (round-10 work order).* Step 3 above is the formal version; in
words, Theorem RC holds for every restore and every order of events, for three reasons. (1) **The scan is a
deterministic function** of the root, the version constants (the label cap C_lab and the birth space, 2.3) and the
chain view it reads: two restores from the same backup, at any times, compute the same table of programs over the
births both scan, and bind X to the same pair whenever, at both restores, X is on chain, **the pair lies in the scan
range** R_t, and **X passes RC4's uniqueness tests** (no other scanned pair gives X, and no second program is
bound to the label). (Revision 9 wrote "whenever X is on chain at both"; external review round 15 asked for the
range and the uniqueness tests, without which a later scan may not reach the pair, or may decline it under RC4,
as (2) below says.) (2) **I never grows after the first loss:** RC3 forbids creation under a
restored root, and A_dev clause 1 stops every earlier device, so every later restore compares the chain with the same
set I. Off Spoof every binding of every restore is to an issued pair (part (i)), and off Spoof and B_treeown+ a later
scan whose range R_t contains the pair and whose view holds its program binds that program to the same pair. A binding
is not claimed to persist unconditionally (revision 6 said "never withdrawn"; round 12, edit b): a later scan may not
reach it (a gap limit, other hints), its funding may be reorganised away, and on B_treeown+ a later view or a larger
range may show a second issued pair with the same program, after which RC4 declines both (a liveness loss, never a
wrong binding). (3) **Bindings do not depend on the
order of fundings:** a pair is bound when its program is on chain and no other scanned pair gives it, which is a
property of the set of programs, not of the order in which they arrived. So an issued address funded after the scan is
bound when its funding appears (RC3 keeps scanning), with its issued birth; an attacker-built program funded before the
genuine one (the round-10 order), after it, or after a first restore, is never bound off Spoof. The scan range must
contain every birth that the creation rule allows at the current height and grows with the chain; a birth funded
before the scan reaches it is recognised late, a liveness delay and not a binding to the wrong birth. A pre-restore
record still outstanding when a payer funds the address is the race that RC7 covers (W1', e_R). Each later restore is
again a recovery trace in the sense of 5.7, with every earlier restored device counted among the pre-restore devices
and e_R recomputed from the new h_R. `proof_e2_e2e5.out` V9 runs this at full size: two labels with issued births 100
and 101, three programs built from their public fields (other e_0, other pcode, another label's anchor under this
label's subtree), all 120 orders of the five fundings, a restore after each funding (720 restores): every restore binds
exactly the issued births of the funded genuine addresses, no label freezes, no binding ever changes, and two restores
compute identical tables.

### 5.6 Lemma BB (birth binding inside Theorem 1-Q'). Status: proved in draft as a re-count of `PROOF-E2-QROM.md` section 9 (revision 6: item 4 rebuilt as Lemma DP after external review round 11; revision 7: masses projected on Gamma through the reference run, tree exception charged once outside, TB a cap, after external review round 12; unchecked).

Round 9 said that birth binding "moves the fixing of t_alpha from setup to creation, so the AC proof would need an
update". The update used here is a re-count of AC's proof over a larger set of indices, plus one coupling for the
restore scan's tree values (item 4).

**The pre-sampled experiment.** In E_ideal every Der value of every label is drawn at setup, so read each potential
pair (lambda, beta) of the birth space as an AC address index, with t(lambda, beta) and the shared subtree B_lambda fixed
at setup. Creating the index (lambda, beta) chooses neither e_0 nor the pcode (they are part of the index); by RC1 at
most one index per label is ever created; which one, and when, reads no hidden value (W10). The other N_beta - 1
indices of the label are never created; their values are read only by a restored scan (RC3), which runs after the last
creation under its root (no index is created after the first restore: RC3 and A_dev clause 1). That is AC's setting,
except that the N_beta indices of a label share one salt and each index has a fixed birth.

**Lemma BB (revision 7; revision 9 states it for Fork_P).** With **no ledger premise**, like Theorem 1-Q' since
`PROOF-E2-QROM.md` revision 13: the terminal event excludes the internal event Fork_P (section 1), and the
record-search term (c) reads the release-frozen targets T_P(X) of `PROOF-E2.md` 2.2, fixed before the opening on every
run of every game, with |T_P(X)| <= 64 N_e on Good' on every transcript, so term (c) and every figure are unchanged.
(The second part of revision 8, check 10 finding 1, made the lemma conditional on premise TD, or TV with CB, because
term (c) then read T*(X). Theorem RC uses neither.) Under RC0, RC1, RC3, RC3', the premises of Theorem RC (ii) (W9, W10, W10-F3, the
population and the F3 subtree, 5.5) and the budget cap TB (item 4), in the capped experiment E_ideal^TB with birth-bound address
secrets, with every run halted at the first Spoof (5.5 step 3),

    Pr_{E_ideal^TB}[(BAD_rest or Spoof) and not Fork_P] <= B_E2^BB(Q) = ( sqrt(eps_G'^BB) + 2 Q sqrt(eps_S'^BB) )^2 + Pr[not Good'] + Pr[B_salt],
    Pr_{E_ideal^TB}[(BAD or Spoof) and not Fork_P]      <= B_E2^BB(Q) + Adv_fb^Q,

and in the uncapped E_ideal (revision 8: written out, round 13) the same with **eps_TB** added (item 4):
Pr_{E_ideal}[(BAD_rest or Spoof) and not Fork_P] <= B_E2^BB(Q) + eps_TB, with Pr[B_salt] the charge for B_salt or Rep_K
(5.5, premises of (ii)),

    eps_G'^BB = Q eps_S'^BB + 8 (Q + 1)^2 ( m N_beta 2^-n + 64 N_e 2^-320 + N_T' 2^-b ) + 632 (Q + N_I + 1)^3 2^-512
                + (N_T' + 2 N_A N_beta)^2 2^-(b+1) + N_X N_A N_beta 2^-n,

that is Theorem 1-Q' with the three counts of items 1 to 3 changed, the owner-collision event enlarged to B_treeown+,
and the masked Spoof term inside eps_G'. (Revision 5 displayed "Pr[(BAD or Spoof) and not Fork] <= B_E2^BB(Q)" without
the fallback term; round 11 asked for one of the two forms above.) BAD splits into BAD_fb and BAD_rest as in
`PROOF-E2-QROM.md` 5.1; Spoof is bounded whole, Fork_P or not; and (BAD or Spoof) and not Fork_P is contained in the
union of Spoof and of BAD and not Fork_P in the halted run, since the runs agree until the first Spoof (Fork_P is
computed from each run's own transcript, so off Spoof the halted and unhalted runs give it the same value). **On real
traces** (E_ideal^TB and E_ideal are real traces in the sense of Lemma FP, section 1) the semantic form follows run by
run: Pr[(BAD_rest or Spoof) and not Fork and LP] <= Pr[(BAD_rest or Spoof) and not Fork_P], and likewise with BAD.

*The tree exception, charged once outside the hybrid (revision 7, external review round 12).* The proof projects Lemma
H on **Gamma = Good' and not B_salt and not B_treeown+** (5.5 step 1) and charges B_treeown+ once, outside the hybrid.
With r = (N_T' + 2 N_A N_beta)^2 2^-(b+1) >= Pr[B_treeown+], a = eps_G'^BB - r and h = 2 Q sqrt(eps_S'^BB), it gives

    Pr[(BAD_rest or Spoof) and not Fork_P] <= Pr[not Good'] + Pr[B_salt] + r + ( sqrt(a) + h )^2.

Since **r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2** (the difference is 2 h (sqrt(a + r) - sqrt(a)) >= 0), the printed
B_E2^BB(Q), with r inside eps_G'^BB, is a conservative upper bound on it; the two forms agree to 9 decimals at Q = 1 and
Q = 2^128 (`proof_e2_e2e7.out` H2). No scan value needs to be counted as a target for this.

*Order of the hybrids and the projection (third part of revision 6, check 8 finding 1; revision 7, round 12).* As in
Theorem RC step 2, Lemma H is applied between Aux' and the masked run **M with real leaf values**, never "in the pool
run", which has no unmasked counterpart, and it is **projected on Gamma** for every call's mass, the classical
hidden-call event (a) included. The right-hand side is evaluated term by term.
- **Per-call masses and event (a):** in the unhalted issued-only reference run Ref of 5.5 step 2 (two independent
  branch tables, coupled to M by C = R and D = H on the pool branch inputs and C = H and D = R elsewhere; agreement with
  M on Gamma up to the first Spoof; the surviving good mass bounded by the reference mass): mu_k^Gamma <= eps_S'^BB =
  N_A 2^-n, so event (a) costs Q eps_S'^BB and the hybrid 2 Q sqrt(eps_S'^BB) (item 2). Revision 6 computed these in
  the pool run, taking the slot values to stay i.i.d. and independent of the adversary's registers after an issuance;
  round 12 showed that this is false on a pool collision, and that step is withdrawn.
- **Spoof:** in Ref, 5.5 step 4: N_X N_A N_beta 2^-n.
- **Term (d):** its event in M is "a validator's classical call at a point of D returns a subtree value, an issued
  leaf value or an issued root", a function of the transcript, the adversary-accessible registers, V, the issuance
  record, the leaf-value vector and the tree table off the candidate leaf inputs. Relax Gamma to Good'. Lemma DP gives
  these quantities the same joint law in M and in the pool run on Good' (round 12: the permutation argument works), so
  the probability is the pool run's, contained in Lemma S''s event with the target set T of item 4 (T also holds the
  distinguished slot and root of labels never issued, which only enlarges the event).
- **The owner tree collision (event (f)):** excluded on Gamma; B_treeown+ is charged once, outside (above).
- **The other terms of eps_G'^BB** (chain targets, records and intents, the 2^-512 collision term) are AC's, relaxed to
  Good', with the counts of items 1 to 3; the record term reads T_P(X) (revision 9; `PROOF-E2-QROM.md` 9.4).

1. **Chain targets per tweak (term (b)).** At a chain tweak (sigma, pos) the owner values are those of every potential
   birth of the at most m labels with salt sigma: m N_beta instead of m. Term (b) becomes 8 (Q + 1)^2 m N_beta 2^-n,
   with m N_beta = 2^26.46, inside the same bracket as N_T' = 2^36 (I) or 2^44 (II).
2. **Per-call mass.** Chain-top and chain inputs: m N_beta 2^-n = 2^-293.5. Candidate key points at (sigma, e'): births
   of m labels with e_0 in (e' - L, e'], one identity each, m L N_pv with N_pv = 44 pcode and variant values; record
   fields 64 m L N_pv 2^-n = 2^-297.5. Candidate leaf inputs: an index has a fixed birth, so its candidate leaf set is
   the single point (0xC6, G(lambda, beta) || le24(e_0) || pcode), not AC's set C_alpha of every suffix; a leaf input
   naming beta is in the hidden set only if its prefix equals one of the N_A hidden anchors G(., beta): N_A 2^-n. (A
   leaf input that pairs a hidden anchor with another birth is an ordinary point: H there is independent of the anchor,
   and no owner ever evaluates it.) Pool branch inputs of slots not held by a created pair (item 4), **both orders of
   the sorted pair**: at most 2 m N_beta candidates per input, 2 m N_beta 2^-n = 2^-292.5. This part is bounded in the
   reference run Ref of 5.5 step 2, where the slot value of a pair not yet created is read by nothing, on Good' and not
   B_salt (the salt multiplicity restriction kept), **without claiming i.i.d. slots after conditioning** on Gamma; the
   other parts use Corollary P' with its Good' normalization (round 12; revision 6 said the pool values stay i.i.d. and
   independent of the adversary's registers, which fails on a pool collision). So **eps_S'^BB =
   max(64 m L N_pv, N_A, m N_beta, 2 m N_beta) 2^-n = N_A 2^-n, unchanged** in both budgets (`proof_e2_e2e6.out` G2;
   `proof_e2_e2e7.out` H1 (e) checks the projected masses on two exact toys).
3. **The injective table Good'.** Each potential index has at most K chain values and L candidate keys (its e_0 is
   fixed, so AC's 2^24 candidate epochs per index are not needed): J_BB <= N_A N_beta (K + L), 2^69.46 (I) and
   2^77.46 (II), so **Pr[not Good'] < 2^-182.08 and 2^-166.08** (exactly 2^-182.081841 and 2^-166.081841; revision 5
   printed 2^-182.1 and 2^-166.1, which are below the bound; G6. Before birth binding: 2^-189.0 and 2^-173.0).
4. **The restore scan's tree values: Lemma DP (pool coupling; revision 6).** The scan evaluates, for each label lambda
   below C_lab and each birth beta, the leaf at c(lambda, beta) = (0xC6, G(lambda, beta) || le24(e_0) || pcode) and the
   branch over that leaf value and B_lambda: 2 N_A N_beta owner tree evaluations (2^58.46 at budget I, 2^66.46 at II).

   *Why revision 5's argument failed (external review round 11).* Revision 5 applied Lemma D per label: one leaf value
   drawn at setup and handed at creation to the chosen point, the never-chosen leaf and branch inputs declared owner
   setup inputs outside the domain D of term (d). But the never-chosen inputs are known only once the choice beta* is
   made, so D was not fixed at setup, as S1' requires; and before issuance the masked answers at sort(v, B_lambda)
   depend on the candidate leaf values, so the joint independence of the search oracle and rho was not shown. G3 shows
   the defect on an exact toy: revision 5's construction does not have the law of the masked run, for any issuance
   policy.

   *The pool run.* At setup, for every label lambda below the caps (whether it will be issued or not), draw a **pool**
   of N_beta slot values s_1, ..., s_N_beta, i.i.d. uniform b-bit strings; slot 1 is the **distinguished slot**. The
   pool fixes every sorted branch input sort(s_j, B_lambda) at setup. No birth holds a slot before the label's
   issuance. At the issuance of (lambda, beta*), an assignment pi_lambda gives beta* the distinguished slot and the
   other N_beta - 1 births the other slots by a **uniform bijection** (fresh randomness; it may be read from a setup
   tape, which S' allows in rho). A label **never issued** receives a uniform bijection with no distinguished birth
   when a scan first reads it (equivalently at its root's first restore); its distinguished slot is never unmasked.
   The leaf value of (lambda, beta) is s at slot pi_lambda(beta). In the pool run a tree input is hidden at time t if
   it is the candidate leaf input of a pair not created by t, or the branch input over a slot that no pair created by t
   holds (masked if this holds for at least one slot). **In the masked run M with real leaf values** (check 8 finding
   1: "slot" has no meaning there) a tree input is hidden at time t if it is the candidate leaf input c(lambda, beta) of
   a pair not created by t, or the branch input sort(H(c(lambda, beta)), B_lambda) of at least one such pair. Under the
   correspondence "slot pi_lambda(beta) = leaf value of beta", the two hidden sets are the same function of the
   leaf-value vector and the issuance record.

   *Lemma DP.* On Good', under RC1, RC3, RC3', A_dev clause 1 and W10, the pool run and the masked run M with real
   leaf values (H at c(lambda, beta)) give the same joint law to the public transcript, the adversary-accessible
   registers, V, the issuance record, the vector of leaf values and the tree table at every input other than the
   candidate leaf inputs, with both runs halted at the first Spoof. In particular the hidden set at every call, the
   per-call mass and every event that is a function of these quantities have the same law in both runs. Lemma DP is a
   statement about the right-hand side of Lemma H; Lemma H itself is applied between Aux' and M.

   *Proof.* Fix a label lambda. (a) **Permutation invariance before issuance.** In the masked run, before lambda's
   issuance nothing reads which birth holds which leaf value: non-owner calls at c(lambda, beta) are answered from R
   (D4); the owner evaluates no candidate leaf input of lambda (D2: creation reads only the chosen point, and every
   scan of lambda's root runs only after that root's last creation, by RC3, RC3' and A_dev clause 1; RC3' is the rule
   that makes this true for a scan run on the active device, check 8 finding 3); the hidden branch set depends
   on lambda's leaf values only as a set (the masking rule says "at least one slot"); and the choice of beta* reads no
   hidden value (W10, BB2). So the transcript up to the issuance, the adversary-accessible registers and beta* are
   functions of the set of lambda's leaf values and of randomness independent of the assignment, and they are
   invariant under every permutation of the values among the births. (b) **Exchangeability.** On Good' the inputs
   c(lambda, beta) are pairwise distinct and distinct across labels (D1), so the leaf values are i.i.d. uniform. An
   i.i.d. vector has the law of s composed with pi, with s i.i.d. and pi an independent uniform bijection. By (a), beta*
   is independent of pi given s and the transcript, so pi(beta*) is uniform and independent of everything before the
   issuance. Exchanging slot 1 with slot pi(beta*) gives a pool s' that is again i.i.d. with the same set of values, so
   the transcript does not change, and an assignment that gives beta* slot 1 and the other births a uniform bijection
   onto the other slots: the pool run. (c) **After issuance** both runs follow the same rules: c(lambda, beta*) leaves
   the hidden set; the branch input over slot 1 leaves it too **unless some unheld slot has that sorted branch input,
   including a slot of another label**: an unheld slot of lambda with the value s_1, or an unheld slot s' of another
   label lambda' with sort(s', B_lambda') = sort(s_1, B_lambda) (a sorted alias). In that case the "at least one slot"
   rule keeps it masked (in M: another uncreated pair, of lambda or of another label, has the issued branch input).
   (Revision 7 named only the slots of lambda here; the formal rule, "masked if it is the branch input of at least one
   uncreated pair", already covered the other labels; revision 8, external review round 13.) That happens only on
   Coinc', inside B_treeown+ on Good' (Lemma DP assumes Good'), and both runs apply the same rule, so the laws still
   agree (check 8 finding 2; its K4 and `proof_e2_r12b.out` P4 include such collisions). The other slots stay hidden
   (no further creation under lambda, RC1), and the scan reads every leaf value through the assignment. For a label never issued, (a) holds up to the scan and pi
   is uniform, so (b) holds without the exchange. (d) Labels have disjoint inputs on Good' and independent pools; apply
   (a) to (c) label by label, in the order of issuance. (e) Up to the first Spoof the restored wallet reads only Scan_I's
   output (5.5 step 3), so W10 and the premises of (a) hold until the halt. QED. G3 checks the lemma exactly on a toy
   (one label, three births, leaf values in a set of 3, a masked branch oracle read before issuance, all 81 issuance
   policies that read only the answers, a scan that reads every leaf value and root): the pool run and the masked run
   have the same law for every policy, and revision 5's per-label construction differs for every policy (for the
   constant policy, the probability that the pre-issuance answer at a never-chosen birth's branch point equals its root
   is 5/18 instead of 1/6).

   *Term (d), computed in the pool run and transferred to M by Lemma DP (see "Order of the hybrids" above).* Lemma S' with **D = every tree input except the owner inputs fixed at setup**: the
   subtree inputs of every label below the caps (W9 runs at setup in fixed index order), the N_A N_beta candidate leaf
   inputs (fixed by V) and the N_A N_beta pool branch inputs (fixed by the pool). D is a function of rho (V, the pool,
   the setup data, the tree table at owner inputs, R, W, the assignment tapes, the random bits), as S1' requires, and
   F = H on D is uniform and independent of rho. Every point of D opens at time 0 and is never withdrawn; the masked
   oracle answers F there at every time, because every hidden tree input is an owner input (S3'). **T is, for every label
   below the caps, issued or not, its subtree node values, the distinguished slot value s_1 and the root over
   (s_1, B_lambda)**, all in rho at time 0 and never changing (S4'); |T| <= N_T' by TB. The residual search domain is
   fixed at setup, and the never-chosen leaf values and roots are owner values outside D and outside T.

   *Tree step (`PROOF-E2-QROM.md` 9.5 step 1) in the pool run, aliases included.* A BAD_rest spend at the issued pair
   (lambda, beta*) has the program P* = root over (s_1, B_lambda). The validator computes v' = Leaf40(c') and
   Branch40(sort(v', B')) = P*. If the branch input is in D, the call returns P*, an element of T: event (d). If it is
   **a hidden pool branch input** (the branch input over an unheld slot of lambda or of another label; added in the
   third part of revision 6, check 8 finding 2), the call is answered from R in the masked run, so its equality with P*
   is not an owner collision: it is a classical call in the hidden set, event (a), already charged through
   Q eps_S'^BB (2 m N_beta 2^-n <= N_A 2^-n per call, projected on Gamma through Ref, 5.5 step 2); no figure moves. If
   it is another, unmasked owner input, two owner tree outputs are equal: B_treeown+ (event (f)), excluded on Gamma and
   charged once outside the hybrid. So it is the issued branch input, and
   {v', B'} = {s_1, B_lambda} in **either order**: the genuine opening v' = s_1, or the alias v' = B_lambda, B' = s_1,
   in which the opened leaf has the value B_lambda. Both values are in T. The leaf call at c' then returns s_1 or
   B_lambda: c' in D is event (d); c' = c(lambda, beta*) is the genuine opening, and the case analysis goes on; c' the
   candidate leaf input of another birth of lambda is a call in the hidden set (event (a)), since that pair is never
   created; **c' the candidate leaf input of an uncreated pair of another label** receives R in the masked run (D4), so
   it too is a call in the hidden set, event (a) (revision 7: revision 6 counted it as B_treeown+, which is wrong for
   an input the masked run answers from R; round 12); c' the candidate leaf input of a created pair of another label,
   or a subtree leaf input, is an owner input whose output equals s_1 or B_lambda: B_treeown+ (event (f), excluded on
   Gamma); a leaf under B_lambda (0xC8) makes the spend BAD_fb.

   *Budget cap TB (revision 7: a cap on the experiment, round 12).* N_T' = 16 N_A at both budgets (2^36 = 16 x 2^32,
   2^44 = 16 x 2^40), and the analysis experiment **enforces** it: over all labels below the caps of every root of the population,
   issued or not, the owners make **at most 14 N_A candidate subtree evaluations in total** (discarded candidates
   included; with the F3 leaf a candidate's subtree is one Leaf40(0xC8) value), and **two values per label are
   reserved** as targets, its distinguished slot value s_1 and the root over (s_1, B_lambda). W9 runs at setup in fixed
   index order (5.5, premises of (ii)), so the cap is applied at setup: a candidate loop that would exceed the total
   stops, and its label and every later label (roots in a fixed setup order, labels in index order) have no accepted
   candidate and are never created. Inside
   the capped experiment, written **E_ideal^TB**, that is a setup event, fixed before the first call like the label
   caps; it can only remove labels, so the salt and Good' counts over potential labels still apply. So |T| <= 14 N_A +
   2 N_A = N_T' (`proof_e2_e2e7.out` H5). Revision 6 stated TB as "labels average at most 14 candidates", which is a
   property of a run, not a premise the experiment guarantees. This is how N_T' was already counted under AC, whose
   Lemma D draws a leaf value for every index at setup. A deployment that did not count the distinguished leaf and root
   of every potential label would add 2 N_A targets: composed 2^-23.852313 (I) and 2^-15.854335 (II) at Q = 2^128,
   still met (G5).

   *TB is charged, not called a liveness loss (third part of revision 7, check 9 finding 1).* Revision 7 said that the
   cap "costs liveness, not security". That holds inside E_ideal^TB, but it is not a reduction step. Real wallets run
   W9 on their own salts and have no population-wide cap (they could not apply one: whether it fires depends on the
   salts of other roots), and Lemma W relates a real wallet only to the experiment with the same wallet program, the
   **uncapped** E_ideal.

   *The prefix event (revision 8, external review round 13).* Write A = N_A and **K = 14 A**. Run the setup of the
   uncapped E_ideal in its fixed order and **stop it at its completion or at the K-th candidate evaluation**, whichever
   comes first; call the evaluations made the **prefix**. **TB_fire** is the event that the prefix ends at K with a label
   left without an accepted candidate, that is, that evaluation K + 1 is needed: it is **decided by the prefix**. The
   capped experiment E_ideal^TB makes exactly the prefix's evaluations, so on the same randomness the two experiments
   have the same prefix, and they are the same run unless TB_fire. **Rep_K** is the event that two evaluations of the
   prefix have the same public candidate seed P (3.4 item 2); the seeds are independent uniform 32-byte strings, so

       Pr[Rep_K] <= C(K, 2) 2^-256 <= N_T'^2 2^-257 = delta_R    (2^-185.3852 <= 2^-185 at I, 2^-169.3852 <= 2^-169 at II),

   and premise R fails in E_ideal^TB only on Rep_K (3.4 items 2 and 3: distinct seeds give distinct candidate inputs;
   Rep_K is an upper bound on the failure, which also needs equal fallback roots, 3.3). Revision 7 instead applied the bounded-count allowance delta_R to premise R **over the uncapped run**,
   whose number of candidates is not bounded: seeds can repeat after the cap fired (`proof_e2_e2e8.out` X1 has a toy, at
   a cap of 2A (A = 4, K = 8), where the uncapped run repeats a seed with probability 0.035512 while C(K, 2) / SP = 0.027344; at the
   notes' 14A, K = 56, that allowance is 1.503906 and the toy says nothing; `proof_e2_r14b.out` E2). That step is
   removed. At the real parameters revision 7's conclusion (a repeat with probability at most delta_R) was true; only
   its derivation was missing (second part of revision 8, check 10 finding 6; the route is in 3.4 item 2).
   For every event E, E is contained in (E and not TB_fire) or Rep_K or (TB_fire and not Rep_K); the first two are
   events of the capped run, so

       Pr_{E_ideal}[E] <= Pr_{E_ideal^TB}[E or Rep_K] + eps_TB,     eps_TB = Pr[TB_fire and not Rep_K],

   and the capped bounds of 5.5 and of this lemma already bound E or Rep_K, since their salt term charges Rep_K (5.5,
   premises of (ii)); 3.3 charges it once more through delta_R.

   *The coupling to fresh salts.* Couple the prefix with an experiment that gives every candidate of the prefix a fresh
   uniform 128-bit salt, with the same seeds. Until the first repeated seed the candidate inputs are distinct, so their
   Leaf40 outputs, hence their salts, are independent and uniform (3.4 item 3): the two experiments agree on every
   evaluation up to the first repeat, and on not Rep_K they agree on the whole prefix. Whether evaluation K + 1 is
   needed is decided by the prefix, so **Pr[TB_fire and not Rep_K] = Pr_fresh[TB_fire and not Rep_K] <=
   Pr_fresh[TB_fire]** (X1 checks the equality exactly on five toys).

   *The successive conditional discard bounds.* Under W10-F3 a candidate is discarded only when its salt repeats one
   of the earlier accepted salts of its wallet. In the fresh experiment, given everything before evaluation j, the
   j-th evaluation is a discard with probability a_j 2^-128, where a_j is the number of earlier accepted salts of its
   wallet; a_j <= j - 1 (at most one acceptance per earlier evaluation) and a_j <= C_lab - 1 < N_A. Let
   p = N_A 2^-128 (1 + 2^-63) (the factor 1 + 2^-63, kept from revision 7, only enlarges p). So the conditional
   discard probability is at most **q_j = p/2 for j <= A/2** (then a_j <= A/2 - 1) and **q_j = p for j > A/2**. For a
   fixed set J of positions, conditioning successively from the last one gives Pr[every evaluation in J is a discard]
   <= prod_{j in J} q_j (the indicator of the last discard has conditional expectation at most its q_j given the
   past, which contains the earlier ones). TB_fire needs the setup to be incomplete after K evaluations, so at most
   A - 1 acceptances and at least K - A + 1 > 13 A discards among them; a union over the sets J of 13 A positions in
   {1, ..., K} gives the elementary symmetric sum

       Pr_fresh[TB_fire] <= e_{13A}(q_1, ..., q_K) = p^(13A) [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2)

   (A/2 positions of weight p/2 and 14 A - A/2 = 27 A/2 of weight p; A = N_A is even at both budgets). Every
   coefficient of the polynomial is nonnegative, so for any x > 0 the coefficient is at most the polynomial at x
   divided by x^(13A). At **x = 13**:

       eps_TB <= p^(13A) (15/2)^(A/2) 14^(27A/2) 13^(-13A) = 2^(c A),
       c = 13 log2 p + (1/2) log2(15/2) + (27/2) log2 14 - 13 log2 13,

   an exact closed form, valid for every even A with this p (not a limit in A). At budget I, p = 2^-96 (1 + 2^-63),
   c = -1243.252979590...; at budget II, p = 2^-88 (1 + 2^-63), c = -1139.252979590... (100-digit arithmetic,
   `proof_e2_e2e8.out` X2). So

       eps_TB <= 2^(-1243.252 N_A) (budget I) and 2^(-1139.252 N_A) (budget II),

   and in particular eps_TB <= 2^(-1242.803 N_A) and 2^(-1138.803 N_A), the forms revision 7 printed. Against revision 7's
   union C(14 A, 13 A) p^(13A) (whose exponent is -1242.8027 per A at budget I and -1138.8027 at budget II, above the
   printed -1242.803 and -1138.803, so revision 7's second inequality was false; round 13), the first A/2 positions gain
   the factor (15/28)^(A/2), 0.4502 bit per A. c grows with p, so a population with a smaller even N_A at the same
   budget has a smaller exponent per N_A. X2 also checks, on six small populations with exact rationals, that the exact
   probability is at most the new union, which is at most the old one, and, at budget I's p for A = 2 to 128, that the
   exact per-A exponent of the new union is below c. eps_TB is below 2^-1000 at either budget, and no printed digit
   moves (X4). *Second part of revision 8 (check 10, nits 7 and 8).* x = 13 is a valid point, not the optimal one: the
   minimiser of (1/2) log2(1 + x/2) + (27/2) log2(1 + x) - 13 log2 x is x* = 13.435213074, where the exponent per A is
   -1243.253711389 (I) and -1139.253711389 (II), 0.000732 bit per A below c; the exact per-A exponents of the union
   (A = 2 to 2048, big integers) increase toward c(x*), not toward c (`proof_e2_r14b.out` E3), so c is a bound for
   every even A and not a limit. TB_fire needs at least 13 A + 1 discards; the union over sets of 13 A positions is
   conservative. For odd A the same argument works with floor(A/2) positions of weight p/2; both budgets have even
   N_A. Neither point changes a printed figure.

   RC3's determinism (5.4) is claimed for the wallet program and the uncapped E_ideal, not for E_ideal^TB.
   *Alternative, not adopted:* a per-root wallet rule (each root makes at most 14 C_lab candidate evaluations;
   deterministic, reproduced by a restore, and summing over roots to the population cap) would make real wallets and
   the experiment run the same program and remove eps_TB. It would change W9, which `PROOF-E2.md` owns; under it some
   root of the population stops creating with probability at most 2^-1210.8 (I) and 2^-1098.8 (II) with fresh salts
   (revision 7's figure, recomputed), and approximately 2^-185.39 (I) and 2^-169.39 (II), at most 2^-185.38 and
   2^-169.38 (rounded outward), once a repeated seed among the at most 14 N_A evaluations is counted by the same
   coupling (revision 8; a liveness figure; X3). (Revision 9, external review round 14: revision 8 wrote "at most
   2^-185.39", but the nearest rounding lies below the value -185.385290156 (I) / -169.385290156 (II);
   `proof_e2_e2e9.out` Y3. The fresh-salt figures 2^-1210.8 / 2^-1098.8 are rounded outward.)

   *Owner collisions.* B_treeown+ is a birthday event over the owner tree values: subtree values (within N_T'),
   N_A N_beta pool values and N_A N_beta pool roots, **at most (N_T' + 2 N_A N_beta)^2 2^-(b+1) = 2^-204.08 (I) and
   2^-188.08 (II)** (exactly 2^-204.081136 and 2^-188.081136; revision 5 printed 2^-204.1 and 2^-188.1, below the
   bound; G6), charged once outside the hybrid and printed inside eps_G', which is a conservative upper bound (above).
   It contains the leaf half of the round-11 same-label collision and every sorted alias across labels (G1, G2), and
   with them every pool coincidence Coinc' at distinct candidate leaf inputs, on which revision 6's mass step failed
   (round 12); a coincidence at the same candidate leaf input is a failure of Good', also charged outside (check 9
   nit 5).

   *If Lemma DP failed: the honest fallback.* Without any coupling, every potential leaf value and root is an owner
   value fixed at setup by V and the tree table at the candidate leaf inputs, so Lemma S' holds with
   T = N_T' + 2 N_A N_beta targets: max log2(B/Q) = -130.54 at budget I (met) and **-122.54 at budget II (not met)**
   (G5). So budget II's verdict rests on Lemma DP. Revision 5's cross-check "argument (b)", which counted the scan's
   evaluations as honest calls in term (d), does not establish S1' and S4' (round 11) and is **withdrawn**; its digits
   are printed in G5 for reference only.

*Term (b) and term (d) count differently, and both counts are valid.* Term (b) counts the chain values of every
pre-sampled birth (m N_beta per tweak); term (d) counts, per label, one distinguished leaf and root. Usefulness decides
neither (a hit on a never-created chain is as useless as one on a never-created tree). What differs is the argument
available. Tree values of candidate leaf inputs are oracle outputs at owner points masked until creation, so the pool
coupling (item 4) moves the chosen birth's value to a setup slot. Chain values are functions of t(lambda, beta), a
different hidden value per birth, and all of them are in the injective table V of the pre-sampled indices; one chain
slot per label, handed to the chosen birth, is the coupling of `PROOF-E2.md` Lemma BCP, which does not reach AC's
setup when Lambda is part of the birth (`PROOF-E2-QROM.md` 9.6 and 9.7). So term (b) keeps the larger, conservative
count; it costs +0.0016 bit on Theorem 1-Q' at budget I (+0.0014 bit composed). Where the coupling does apply (Lambda
and the variant fixed per label), term (b) would return to m.

The salt term N_A^3 2^-257 is unchanged: salts are per label, and the births of one label share a salt by construction,
which is not a B_salt event (item 1 counts it). The record and intent terms do not involve t, and the tree term is
item 4. *Proof.* Lemmas L', D and A' are used with these counts; their arguments are per masked point and per
injective table and nowhere use that a salt belongs to a single index or that an index's birth is chosen late. Lemma
L' extends to the pool run with one more merged table: the tree table at hidden branch inputs is answered from R, so
for every fixed pool the merged tree table is uniform, and a creation unmasks exactly the chosen candidate leaf input
and the branch input over slot 1, whose value is then exposed; it extends to the reference run Ref of 5.5 step 2,
whose two branch tables C and D are independent of V. Lemma D is replaced, for the candidate leaf inputs, by Lemma DP
(item 4), whose hypothesis D2 holds because every scan, which reads the slots of indices never created, runs after the
last creation under its root (RC3 and RC3'). Lemma H is applied between Aux' and M, projected on Gamma; the masses,
event (a) and Spoof are evaluated in Ref, term (d) through Lemma DP, and B_treeown+ is charged once outside ("Order of
the hybrids and the projection"). The run is halted at the first Spoof. QED.

**Figures** (`proof_e2_e2e7.out` H4, recomputed for revision 7; the same as `proof_e2_e2e6.out` G5). Single chain,
D40, AC, **Pr[(BAD_rest or Spoof) and not Fork_P]: 2^-24.527598014 (I) and 2^-16.530308199 (II) at Q = 2^128**,
2^-160.999999350 and 2^-136.999999997 at Q = 1, max log2(B/Q) -152.527598 (at Q = 2^128) / -136.999999997 (at Q = 1);
with Adv_fb^Q = B_F(Q + V_F) added, the same digits at Q = 2^128; the outside-charged form of the tree exception has
the same digits (H2); **composed with Lemma W and Theorem F (3.3): 2^-23.972236621 (I) and 2^-15.974472112 (II) at
Q = 2^128**, 2^-160.999999178 and 2^-136.999999997 at Q = 1, max log2(B/Q) -151.972237 (at Q = 2^128) /
-136.999999997 (at Q = 1), and at budget II log2(B/Q) = -143.974472 at Q = 2^128; **criterion met** at both budgets.
Every digit agrees with external review round 12's recomputation. These are the digits of revision 5: the repairs of
revisions 6 and 7 change the argument, not the counts. The third part of revision 7 adds eps_TB to every bound in the
uncapped E_ideal (item 4); no printed digit moves (`proof_e2_r13b.out` T2). Revision 8 rebuilds that charge on the
prefix event and proves eps_TB <= 2^(-1243.252 N_A) (I) / 2^(-1139.252 N_A) (II); every digit recomputed, none moves
(`proof_e2_e2e8.out` X4, which also matches external review round 13's recomputation).

*Alternatives not used.* A draft of revision 5 replaced the re-count by a slot coupling for the address secret (one
setup slot per label, given at creation to the chosen birth); with a restore scan it doubles the leaf mass (2 N_A 2^-n)
and was withdrawn as first stated; revision 5 also gave "printed Theorem 1-Q' plus Pr[Spoof] outside the square root".
Both rest on Lemma BCP, which does not reach RC0 with Lambda inside the birth (`PROOF-E2-QROM.md` 9.7); they are not
used and **not established for RC0**. Recomputed with revision 6's charged Spoof bound (third part, check 8 finding 4;
`proof_e2_r12b.out` P2) their 2^128 digits are unchanged (2^-23.947031 / 2^-15.947898 and 2^-23.829230 /
2^-15.830072, composed) and their maximum of log2(B/Q) at budget II is -135.999999998, not revision 5's -137.000.

Where the counts are checked: `PROOF-E2-QROM.md` revision 12, section 9.7, goes through section 9 item by item for the
pre-sampled re-count, states Lemma DP and, since revision 11, the projection on Gamma through the reference run. `PROOF-E2.md` (section 3) adopts the re-count as the figure for RC0;
its revision 12 quotes revision 6's charged Spoof bound and Lemma DP (the corrections listed in section 14 were made
there). Revision 6 of items 2 to 4 was checked once by an internal check (`PROOF-E2-CHECK8.md`: no break; findings 1
to 3 answered in section 16); external review round 12 found the mass gap that revision 7 repairs; revision 7 was
checked once internally (`PROOF-E2-CHECK9.md`: no break, every digit reproduced, findings answered in section 19);
external review round 13 examined revision 7 with its third part (quantitative GO for RC(ii) and this lemma's recovery
part with local edits, made in revision 8, section 20); external review round 14 gave GO for RC(i) and the
quantitative RC(ii) bound and reproduced these figures; revision 9's edits (section 22) are unchecked.

### 5.7 The recovery trace satisfies the main theorem's premises. Status: proved in draft, under A_dev, NV(W) and off Spoof (revision 5; replaces revision 4's one-paragraph argument).

*Setting.* One root. Pre-restore devices act until some time t_loss; by A_dev clause 1 none acts after the restore at
time t_R >= t_loss; the restored wallet acts alone from t_R on. The **recovery trace** is every owner action of both
segments, in time order. *Claim:* off Spoof and under NV(W), the recovery trace is the trace of a single owner that
follows W0 to W10 (with W1' and W10-F3), K0 to K5, RC0 to RC7 and DESC in the reviewer's wording; so Theorem 1-Q'
through Lemma BB, Theorem F and Lemma W apply to it as to a wallet that never lost a device. (Revision 9: Theorem 1-Q'
and Lemma BB bound the event with Fork_P excluded, with no ledger premise, and with Fork excluded on LP by Lemma FP,
section 1. Each release's frozen view is the header view of the device that makes the release, so Fork_P, LP0 and LP
are defined on the recovery trace exactly as on one device's trace, and a restore neither creates nor removes a ledger
premise. The second part of revision 8 wrote "under premise TD, or TV with CB".) Premise by premise:

1. **One owner.** The two segments do not overlap in time (A_dev clause 1, RC2).
2. **Secrets.** Same root, same Der (K1); the restored wallet reads R only through Der; its scan evaluations are owner
   evaluations whose only output is the set of bound programs.
3. **DESC.** Issued pairs come only from the pre-restore segment (RC3: the restored wallet never creates), one per
   label (RC1). The restored wallet acts only on bound pairs, which are issued pairs by Theorem RC. So every address
   secret t(lambda, beta) is used only with the descriptor issued with it, and no label is reassigned.
4. **Setup caps, W9 and premise R.** No creation after the restore, so the candidates and salts are those of the first
   segment, under the version's label cap C_lab; W9 runs in fixed index order (RC3), so the restored wallet recomputes
   exactly the accepted candidates of the first segment.
5. **W1 (one owner record per coin and epoch; never key at or below the released counter).** Every pre-restore
   record and release is for an epoch below e_R (RC7 under W1' and NV(W)); every restored record is for an epoch at or
   above e_R. Inside each segment W1 holds by that device's own rule. So across the trace each (coin, epoch) has at most
   one owner record, and every restored record is above every pre-restore release.
6. **W2 and Lemma K.** Each segment's releases follow W2. A pre-restore release reveals keys of its own epoch and
   earlier ones only (Lemma K), all below e_R, so the restored wallet's keys stay hidden until it releases them.
7. **W10 (choices read no hidden value).** The pre-restore segment follows it. The restored wallet's choices are
   functions of the chain, the messages, its schedule, its random bits and the scan's output; off Spoof that output is
   the set of issued pairs whose programs are on chain, a function of public data and of the issued descriptors, whose
   anchors are public from creation in the model. So W10 holds up to the first Spoof (5.5 step 3: the real scan and the
   issued-only scan Scan_I agree until then), and the composed bound of 3.3 charges Spoof.
   W10-F3: the restored wallet signs no F3 (RC6).
8. **F3.** RC5 in the first segment and RC6 in the second give one signature per key over the trace, under A_dev
   clause 2.
9. **Lemma W.** K0 to K5 are unchanged: same root, no new entropy input.
10. **Authorised intents.** The trace's authorised intents are those of both segments. A pre-restore spend still
    pending at the restore may confirm afterwards; it spends with an authorised intent (not BAD) and only makes the
    restored wallet's later spend of that coin fail.

*Open.* Theorem 2 (liveness) is not shown for the restored segment, and a coin is recoverable at all only inside
its address's window (5.4, "Recovery window"; 42.6 days at Lambda = 1, P = 6). NV(W) is a network premise, like Theorem 2's
margin W, and a wallet cannot check it; a pre-restore device eclipsed onto a private chain whose tip exceeded h_R + W
is outside it. Clones and rollback stay excluded by A_dev.

### 5.8 What the policy does not cover

Loss of the durable state itself (the signer dies with no state copy) is handled by RC6: fallback keys of that
signer's addresses are given up. Hardware faults that roll back non-volatile memory, and clones, are excluded by the
assumption A_dev, not handled by the policy. The scan in RC3 can miss a funding that arrives after the scan; RC3 keeps
scanning, and RC1 guarantees the label is never recreated meanwhile. A funding to a birth outside the birth space, or
to a label at or above C_lab, is never found (a liveness loss, not a theft). **A pre-restore coin is recoverable only
inside its address's window** (5.4, "Recovery window"): 42.6 days from birth at Lambda = 1, P = 6, 10.6 days at
Lambda = 4, P = 6, up to 2.8 years at P = 144, a little less once e_R's offset is counted; after that, and for any
payment that arrives late, the restore leaves no eligible epoch for this restore, since RC6 forbids the fallback
(revision 8: a statement about the current restore tip only, not "frozen for good"). Under RC8 every funded address that meets RC8's age invariant at the loss has at least half its window left, so a
restore within L P_alpha / 2 - 2 P_alpha - 1 - W blocks of the loss can still reach those coins; late deposits and
reorganised sweeps can violate the invariant; the stateless recovery leaf that would lift the limit is not specified.
Liveness of the restored wallet inside the window is not proved (5.7). Spoof is bounded in E_ideal and carried by
Lemma W; NV(W) is assumed.

## 6. (e) Ledger

### 6.1 The honest form (revision 6: a joint probability, not a conditional one)

Theorems 1, 1-Q and 1-Q', and every composed figure of this note, bound a **joint** probability: since revision 9
(following `PROOF-E2.md` revision 15), **Pr[BAD and not Fork_P]** with no ledger premise, and hence
**Pr[BAD and not Fork and LP]** (Lemma FP; section 1), with Spoof inside BAD's union where 3.3 says so; neither Fork_P,
Fork nor the failure of LP has a bound. Revision 5 and earlier
said that, given agreement of the final chain with the signer's checked chain (no Fork) and content binding, the
probability of a spend with an unreleased intent is at most the composed bound. That reads as a bound on
Pr[BAD | not Fork], which is more than is proved (external review round 11, ledger item); the sentence is replaced by:

> **128-bit cryptographic intent safety, with the ledger events excluded.** In the composed experiment of 3.3,
> Pr[BAD and not Fork_P] <= B_comb(Q), the composed bound (which includes Adv_fb^Q), for every 1 <= Q <= 2^128, with no
> ledger premise; hence Pr[BAD and not Fork and LP] <= B_comb(Q) (Lemma FP of `PROOF-E2.md` 2.2, applied in E_real).
> Fork_P and the failure of LP are excluded, not bounded; under the ledger premises AV and CB, Fork is a reorganisation
> of at least M_T + 1 checked headers or an eclipse (Fact F2 of `PROOF-E2.md` 2.2). (The second part of revision 8
> stated this under premise TD, or TV with CB, on every execution: the case where LP holds on every execution.)

**What Pr[BAD | not Fork] would need (revision 10, external review round 15).** The theorem bounds BAD and not Fork
only jointly with LP0, so Pr[BAD and not Fork] <= Pr[BAD and not Fork and LP0] + Pr[not Fork and not LP0]
<= B_comb(Q) + Pr[not Fork and not LP0], and, whenever Pr[not Fork] > 0,

    Pr[BAD | not Fork] <= (B_comb(Q) + Pr[not Fork and not LP0]) / Pr[not Fork].

Revisions 6 to 9 divided B_comb(Q) alone by Pr[not Fork], which drops the term Pr[not Fork and not LP0]. That term
does not vanish with agreement: **even perfect agreement of the final chain with the signer's checked chain (not
Fork) can coexist with a late verdict**, a verdict given only after the release, which is a failure of LP0 on which
Fork_P is not excluded (`proof_e2_r16.out` H1 and H2; `PROOF-E2.md` 2.2, "The conditional form"). The conditional
form therefore needs a lower bound on Pr[not Fork] (a bound on Fork) and a bound on Pr[not Fork and not LP0]. The one
exception is a ledger model in which not Fork and LP0 both hold on every execution (ledger agreement and timely
verdicts assumed deterministically); then Pr[BAD] = Pr[BAD and not Fork and LP0] <= B_comb(Q). Otherwise an
adversary that makes Fork likely can make the conditional probability large while the joint one stays below
B_comb(Q): at Pr[not Fork] = 2^-100 the theorem only gives
Pr[BAD | not Fork] <= 2^100 (B_comb(Q) + Pr[not Fork and not LP0]).

**What an unconditional Pr[BAD] would need.** Pr[BAD] <= Pr[BAD and not Fork_P] + Pr[Fork_P], and on real traces
Fork_P lies in Fork or not LP0 (the two events are equal on LP0, Lemma FP), so Pr[BAD] <= B_comb(Q) + Pr[Fork or not LP0]
(`PROOF-E2.md` 2.2, revision 15, "The charge"; revision 9 here). Bounding that needs, each with explicit parameters
(6.2): **common-prefix failure** at depth M_T + 1 at every release; **eclipse** of the signer despite W2's header rule;
**pre-release body availability** (AV: every header the signer checked, up to the end of the released epoch, has a
valid body published before the release); **Bitcoin content binding** (CB, and the SHA256d crossover of 6.4); and the
**body-selection premise LP0**: at every release and height, premise TD's condition (strictly before the release, a
public positive verdict on the selected body and public negative verdicts on every earlier published candidate under
that header, on the established prefix) or TV with local CB (the earliest positively judged candidate is then the only
valid one). Since revision 9 the record targets are the release-frozen T_P(X), read from the publications and
verdicts strictly before each release on every run, so no premise is needed to make them a function of the transcript
before the opening; the timing of verdicts enters only through LP0, which decides whether Fork_P is the semantic Fork.
(Revision 8 required "a validity verdict before the record-search opening" for T*(X) and made the theorems
conditional on TD or TV with CB; external review round 13 had shown that TV and AVT alone do not fix body*.) The
inclusions used (**Fork in the listed failures**, and not LP0 likewise): Fork lies in the union of three events, a per-tier header common-prefix failure (eclipse included),
not AV, and not CB (`PROOF-E2.md` 2.2, from Fact F2; revision 6 said the reverse, "inside the excluded event Fork", which is not the
direction the bound needs and is false for CB); not LP0 lies in not TD, and in not TV or not CB (local CB follows from
CB; TD and AV imply TV). So Fork or not LP0 lies in CPF or not AV or not CB or not TD, and in CPF or not AV or not CB
or not TV; with CB, one combined availability-and-timeliness term Pr[not AVT] can replace Pr[not AV] and Pr[not TV]
(AVT implies both). As round 14 notes, the improvement that TV with CB brings is an inclusion between unions of events; it
does not order sums of individual probabilities. Because the premise failures enter by this inclusion, the
stopped-experiment proof that the second part of revision 8 called open is not needed for the charge (an argument of
`PROOF-E2.md` revision 15, which nobody has checked). A uniform CP(min M_T) suffices for the common-prefix part and can
be stronger than CP(M_T) per tier. None of these is bounded here.

### 6.2 What a network theorem would need

A statement Pr[BAD] <= B_comb(Q) + eps_cp + eps_ecl + eps_av + eps_bind would need, each with explicit parameters
(eps_av: failure of AV, including a valid body whose verdict was not available before the release, that is the
failure of AVT; with eps_bind it also covers not LP0, since not LP0 lies in not TV or not CB and AVT implies TV;
revision 10 says so, so that no term of Pr[Fork or not LP0] is dropped):

- **eps_cp(M_T):** common prefix at depth M_T + 1. It needs the adversary's hash-rate share, the network delay bound
  Delta, the block-time distribution and difficulty adjustment. Known results give errors decaying exponentially in
  the depth: Garay, Kiayias and Leonardos (EUROCRYPT 2015); Pass, Seeman and shelat (EUROCRYPT 2017); Gaži, Kiayias and
  Russell (CCS 2020); Dembo, Kannan, Tas, Tse, Viswanath, Wang and Zeitouni (CCS 2020); Guo and Ren (AFT 2022). We
  have not evaluated their constants at E2's depths (4 to 101 blocks).
- **eps_ecl:** the signer's view is not a prefix of an honest view despite the header rule of W2 (an eclipse;
  Heilman, Kendler, Zohar and Goldberg, USENIX Security 2015). Its price is at least mining M_T + 1 blocks satisfying
  the branch's consensus difficulty rules (revision 2 said "at full difficulty", which presumed no difficulty
  adjustment on the attacker's branch); not computed.
- **eps_bind(Q):** failure of Bitcoin's block-content binding (6.4).
- For liveness (Theorem 2) only: **eps_lead(W)** = Pr[h_b > h_view + W], **eps_cens(C)**, and Delta.

### 6.3 Numbers, for comparison only

Two different estimates, at z = M_T + 1 (`proof_e2_e2e3.out` A9):

- **Nakamoto's Poisson confirmation estimate, evaluated with z = M_T + 1, for comparison only** (Bitcoin white
  paper, section 11): the attacker's progress while the honest chain mines z blocks is Poisson with mean z q / p, and
  the catch-up probability is averaged over it. Revision 2 described this as catching up "from z = M_T + 1 blocks
  behind"; that is the fixed-deficit form, which is a different quantity. (Grunspan and Pérez-Marco, "Double spend
  races", 2018, give exact forms.)
- **Fixed deficit:** an attacker exactly z blocks behind catches up with probability (q/p)^z (the gambler's-ruin
  form of the same section).

| Attacker share | M_T = 3 (Poisson) | 6 | 20 | 50 | 100 | first M_T below 2^-128, Poisson | first M_T below 2^-128, (q/p)^z |
|---|---|---|---|---|---|---|---|
| 10 % | 2^-8.2 | 2^-13.9 | 2^-40.5 | 2^-97.1 | 2^-191.6 | 67 | 40 |
| 25 % | 2^-3.0 | 2^-5.0 | 2^-13.8 | 2^-32.6 | 2^-63.8 | 203 | 80 |
| 30 % | 2^-2.1 | 2^-3.3 | 2^-9.1 | 2^-21.1 | 2^-41.0 | | |

Neither is a bound (both ignore delay and selfish strategies), and neither is an E2 requirement: the wait tiers are
economic (value caps, `vault_record_fixes.md` 4.1). That is why Fork stays an assumption.

### 6.4 The signer's record-inclusion proof, content binding, and Lemma IA

The signer checks (W2) that the record is at (h_r, ord). The path from the record to proof of work is 256-bit
SHA256d throughout: annex -> wtxid -> witness Merkle tree -> the coinbase's witness commitment (BIP-141) -> coinbase
txid -> txid Merkle tree -> the header's Merkle root -> headers. Known weaknesses of that tree apply to proofs: the
duplicate-element mutation (CVE-2012-2459) and the 64-byte-transaction ambiguity (Lerner, 2018; BIP 54 would make
64-byte transactions invalid). **Signer rules:** check the coinbase's inclusion proof (it fixes the tree depth),
reject 64-byte transactions in a proof, check the witness-commitment path.

**Lemma IA (revision 3: actual immutable targets T*(X)). Status: sketch here; the main proof's version is proved in
draft.** `PROOF-E2.md` revision 9 rewrote its Lemma C with these targets; one AI check (`PROOF-E2-CHECK6.md`) found the
counts and the case split right and one gap, fixed in `PROOF-E2.md` revision 10: a body is a creation body only once it
is **published** (delivered to an honest party), see below.

*Requirement.* At every release rho_g that the proof uses, at time tau_g, every header of the signer's view V(tau_g)
at a height of the released epoch is the header of a block whose body was published strictly before tau_g (its creation body),
and the final chain carries that body at that height. A header with no such body, or a final-chain body different
from it, is Fork(rho_g). In the main proof's form (`PROOF-E2.md` revision 15, 2.2) the requirement is read from the
release-frozen P_{rho_g} view: a header whose selected body is a placeholder, or a final-chain body different from the
selected one, that is Fork_P(rho_g), and on real traces in LP0 it is Fork(rho_g) (Lemma FP; second part of revision 9,
internal check 11 finding 5). This needs actual valid block bodies fixed, and published, before every relevant release.
(Revision 3 said "created", and `PROOF-E2.md` revision 9 allowed a body "kept private". A body that exists only in the
adversary's own registers, possibly never measured, is not a function of the public transcript, which the quantum
record search needs; check 6, finding 11. With "published", such a body gives a placeholder, hence Fork if the final
chain has a block there.)

**Revision 5 (round 10, section 4 of `REVIEW-R10.md`): Fork is redefined, not merely enlarged.** Revision 4 said the
published-body version "puts one more case inside Fork" and "does not narrow" it. That is wrong in one direction: if a
body A is created first and kept private, then a body B is published and the final chain uses B, the old Fork (final
body different from the creation body A) holds and the new one does not. The accurate statement is: **Fork is redefined
with published bodies, and the theorem is proved directly for the new definition** (`PROOF-E2.md` revision 10 and
`PROOF-E2-QROM.md` revision 8 do that; their wording is the other author's). Two further corrections from the same
review. (1) **Body availability is a separate premise.** A body published only after the release puts an execution
with no header divergence and no binding failure inside Fork, so "every Fork is a removal of at least M_T + 1 checked
blocks or an eclipse" is no longer exhaustive; body availability (every body of a checked header published before the
release) has to be assumed, or bounded, on its own. (2) **First published body against the actual valid body.** A
garbage body published under a genuine header makes Fork hold without any break; the requirement should name the valid
published body (the body the final chain carries, if it was published before the release), and Fork should be
described accordingly. This note records the corrections; the definitions used by the theorems are the main note's.
**As settled in `PROOF-E2.md` revision 11, 2.2** (final pass, check 7B finding 11): Fork is redefined with the **first
valid published body** under each checked header (valid on the view below that height, published before the release),
and Theorems 1, 1-Q and 1-Q' are proved directly for that event. Two ledger premises are stated there: **AV**
(pre-release body availability: for every header the signer's view holds at a height up to the end of the released
epoch, some block with that header, valid on the view below it, was published before the release) and **CB** (content
binding: no header has two different bodies valid on the same chain below it, among the blocks published at any time
and those of the final chain). **Fact F2**: under AV and CB, Fork holds exactly when the final chain and the signer's
view have different headers at some height up to the end of the released epoch, that is (by W2's wait) a
reorganisation removing at least M_T + 1 checked headers, or an eclipse.
Without AV, Fork also holds when the final chain carries the signer's header with a valid body no honest party had
before the release; without CB, when it carries a second valid body under a checked header; neither is a
reorganisation.

*Targets.* For an owner key (alpha, e), T*(alpha, e) is the set of commitments with ordinals below 6,553 in the
creation bodies at the heights of epoch e: the actual bodies, not the record contents that the signer's checked view
claims (the signer checks headers and its own record's inclusion, not every record). |T*(alpha, e)| <= N_e whatever
the bodies contain; a record input has at most 64 owner-key fields, so |T*(X)| <= 64 N_e, the count Theorem 1 already
uses. T*(X) is fixed once every owner key in X is exposed, so the record search of Theorem 1 runs against it unchanged
and no bound moves. (Since `PROOF-E2.md` revision 15 the main proof reads the frozen, truncated T_P(X), fixed on every
run with no premise; T*(X) is fixed by the transcript only under TD, or TV with CB, and equals T_P(X) on real traces in
LP0.)

*Claims.* (a) A theft needs a record of epoch e in T* that matches a key hidden when its block was created: the record
event Theorem 1 bounds. (b) A false inclusion proof that the signer accepts (claiming the owner's record at (h_r, ord)
when the actual body holds something else) makes the owner's own spend name a commitment that is not the owner's, so
it fails V7. **"Only freezes" is an intent-safety statement only:** such a proof can still burn the attempt, its
epoch, and possibly the address's remaining epochs, or force the owner to the fallback; that is a liveness and cost
effect, outside Theorem 1 and not bounded here.

*Do not narrow Fork silently.* Fork keeps both header divergence and content-binding failure (CB), and since
`PROOF-E2.md` revision 11 it is redefined with the first valid published body, which also contains an accepted header
whose valid body was not published before the release (AV, above); only under AV and CB is it a reorganisation or an
eclipse (Fact F2). An unconditional end-to-end figure would need bounds
on these excluded ledger events. This section stays a sketch; the version used by Theorem 1 is the main note's (proved in draft, checked once by an AI agent
in its revision 9 form).

**Content binding is a 256-bit assumption of Bitcoin itself.** A second valid body under a header that already has
one (a failure of CB) would be a consensus failure for all of Bitcoin: nodes that hold the original body reject the
other. The path from a record to the header is SHA256d throughout, and the BIP-141 witness commitment in the coinbase
is a **32-byte double SHA-256** (of the witness Merkle root and the witness reserved value). A second preimage of one
node of that path does not by itself supply a different valid body; the missing step is stated below. (Revision 8
opened this paragraph with a sentence that made such a second preimage sufficient for a different body under the same
header; external review round 14 asked for it to be removed, and revision 9 removes it.) The
generic upper bound 8 (Q + 1)^2 N 2^-256 for N target nodes reaches one at 2^118.5 for N = 2^16 and at 2^114.5 for
2^24 (`proof_e2_e2e.out` E8).
**It stops certifying the per-query criterion much earlier** (revision 8, external review round 13): 8 (Q + 1)^2 N 2^-256
<= Q 2^-128 holds exactly when Q + 2 + 1/Q <= 2^128 / (8 N), that is for Q up to about **2^109** at N = 2^16 (2^101 at
N = 2^24), and fails for every larger Q up to 2^128 (`proof_e2_e2e8.out` X6: log2 Q* = 109.000000000 and 101.000000000
to nine decimals; the bound reaches one at 2^118.500000000 and 2^114.500000000). Exactly (revision 9, round 14): the
**last certified integer is Q = 2^109 - 3** for N = 2^16 (at Q = 2^109 - 3, Q + 2 + 1/Q = 2^109 - 1 + 1/Q < 2^109; at
Q = 2^109 - 2 it is 2^109 + 1/Q), and 2^101 - 3 for N = 2^24; the certified Q form the interval from 1 to that integer
(`proof_e2_e2e9.out` Y4, integer arithmetic). So this generic estimate certifies the 128-bit per-query criterion only up
to 2^109 - 3 calls, and it reaches one near 2^118.5. These are **bound
crossovers**, not demonstrated attacks: a second preimage of one Merkle node does not by itself give a valid
alternative block body (the replaced subtree would have to parse as valid transactions). Closing this item for the
128-bit criterion needs **either** a stronger argument than the generic second-preimage bound (one that uses the
structure of valid transactions and of the BIP-141 commitment path), **or an explicit Bitcoin binding assumption**
whose allowance eps_bind(Q) **fits in the same Q 2^-128 budget** (revision 9, round 14): the end-to-end criterion is
B_comb(Q) + eps_bind(Q) + (the ledger and device terms) <= Q 2^-128 for every 1 <= Q <= 2^128, so an assumption that
allows probability Q 2^-128 for a second body (revision 8's wording) leaves no room for the hash bound. The composed
hash bound uses at most the fraction 2^-23.972236621 (I, at Q = 2^128) and 2^-8.999999997 (II, at Q = 1) of Q 2^-128
(`proof_e2_e2e9.out` Y5). For example, "no adversary making Q <= 2^128 quantum calls finds, with probability above
Q 2^-129, a second valid body under a header of the final chain or of a signer's checked view", stated as a premise of
the end-to-end claim beside CB, fits at both budgets and leaves at most Q 2^-129 - B_comb(Q) for every other
end-to-end term. With the generic bound itself in place of an assumption, B_comb(Q) + 8 (Q + 1)^2 2^16 2^-256 stays
within Q 2^-128 only up to the real Q* = 2^(109 - 1.672e-13) (I) and 2^(109 - 4.274e-11) (II) (Y5). In integers the
gap is not small: the last certified integer is about 2^109 - 2^66.03 (I) and 2^109 - 2^74.03 (II), about 2^66.03 and
2^74.03 integers below 2^109, and the certified set is the interval from 1 to it (`proof_e2_r15b.out` G3: bisection
in integers, the next integer fails, and the sum is log-convex in log Q, so the set is an interval). So 2^109 - 3 is the
last certified integer of the binding term alone, not of the sum. (Revision 9's first part called the end "slightly
below 2^109 - 3", which understates the integer gap; second part of revision 9, internal check 11 finding 7.)
**What these crossovers measure (revision 10, external review round 15).** 2^109 - 3 and the composed crossovers are
those of a **fixed-target estimate**: the generic bound counts second preimages of N fixed target nodes of the hash
path. They do not price CB itself. Pricing CB for **adversarially chosen headers and valid bodies** (the adversary may
choose the header it later needs a second body under, and the second body must be valid) needs a **reduction** from
a second valid body under a header to a property of the hash path, through the BIP 141 witness commitment (a 32-byte
double SHA-256 of the witness Merkle root and the witness reserved value) and the structure of valid transactions; no
such reduction is written here (open). No figure moves. **Not certified; outside E2; part of the authenticated-ledger
assumption.**

## 7. (f) End-to-end status

| Component | Bound or status | What remains |
|---|---|---|
| E2 delayed path, D40, n_v = 40, single chain, AC (Theorem 1-Q') | proved in draft (`PROOF-E2-QROM.md` revision 13): **Pr[BAD and not Fork_P] <= B(Q) with no ledger premise, hence Pr[BAD and not Fork and LP] <= B(Q)** (Lemma FP of `PROOF-E2.md` 2.2, revision 15; section 1 here); round 10: **conditional GO retained** for the theorem's own terms; round 13: conditional GO under pre-opening transcript determination of body*; round 14: **conditional GO** with the release-frozen P predicate carried through the hybrids (made in those revisions, unchecked); 2^-24.529242 / 2^-16.530315 at 2^128 | human review; a bound on Pr[Fork or not LP0] (the stopped-experiment proof is no longer needed for the charge, by `PROOF-E2.md` revision 15's inclusion argument, unchecked) |
| Classical Theorem 1 | proved in draft (`PROOF-E2.md`); revision 10 (published creation bodies) examined in round 10: Fork is redefined, not enlarged, and body availability is a separate premise; revision 11 redefines Fork with the first valid published body and states AV, CB and Fact F2 (6.4). Its composed total 2^-137.0 at q = 2^128 (3.3) is for revision 4's design; for RC0 with a restore scan the quantum composed bound applies (proved in draft) and a conservative classical re-count gives 2^-133.54 (I) / 2^-125.54 (II), met (sketch; third part of revision 6, check 8 finding 7) | human review; the classical form of Lemma DP |
| Wallet root, backup, derivation (2) | specification; A_ent (oracle independence, side information); QW1/fbrnd; **revision 5: birth-bound QW1/e2addr label (RC0)** | implementation, test vectors, A_ent on real devices; quantum side information open |
| Device assumption A_dev (2.1): one active device per root, no rollback or copy of signing state | **assumption** (no rule can enforce it); RC2 now matches it (revision 5); used by Theorem F and 5.5 to 5.7 | hardware with monotonic counters; owner procedure |
| Network premise NV(W) (5.4, RC7) | **assumption** (revision 5): no pre-restore view tip above h_R + W | a network theorem (6.2) |
| Lemma W (3.1, 3.2), v1 sum form | proved in draft; step 5 rewritten through the coupled query x' (revision 5, round 10; check 7B: correct, one wording fixed to conditional independence given (u, Z); round 11: step 5 correct); optional v2 reworded in revision 6 (mult an upper bound on the expected largest multiplicity; tweaks independent of the entropy inputs, or v1's allowance; no digit moves); rests on Ambainis-Hamburg-Unruh Theorem 3 as confirmed by the round-9 reviewer (we could not read it) | review; a reading of AHU 2019 Theorem 3 |
| Lemma W, revision 4's v2 form and max form | **withdrawn** under A_ent (counterexamples: 2^-289 real against 2^-314.53 claimed; 23/128 > 1/8); both hold under the pointwise premise A_ent^pw, not adopted; v2 restated with N_W in the source term | none |
| Composed bound, s = k_in = 320 (3.3), for Fork_P with no ledger premise, and for Fork on LP (3.3, revision 9) | revision 4 design: **2^-23.973593 (I), 2^-15.974477 (II)** at 2^128; **revision 5 design (birth binding by Lemma BB's re-count, Spoof, B_F(Q + V_F)): 2^-23.972237 (I), 2^-15.974472 (II)**; max log2 B/Q -151.972 / ≈ -137.0; met. The two routes through Lemma BCP (3.3) are **not established for RC0** (check 8 finding 4) | follows the items above |
| Composed bound, 256-bit seeds | **not met** (v1 2^35 / 2^43; v2 2^34 / 2^42 at 2^128) | none: use 320-bit roots |
| Premise R (3.4) | proved in draft; delta_R <= N_T'^2 2^-257 charged; F3 discards only on a repeated salt (W10-F3) | review |
| F3 revision 2 | **withdrawn**: chosen-message claw, about 2^106.7 to success, criterion broken from about 2^96 (4.4) | none |
| **F3 revision 3 (randomised, adopted; stateful)** | specification with the index rule o < 4; **Theorem F proved in draft, repaired in revision 5** (independent-coordinate coupling, W10-F3, consistent programming, S' domain, chain k = 80, terminal verification): Pr[Forge] <= B_F(Q + V_F), V_F = 1,237, 2^-59.46 at 2^128, 2^-185 / 2^-169 at Q = 1, met, under RC5 and A_dev; round 10 found no forgery in revision 4; revision 5's six repairs checked once by an AI agent (check 7B: correct; two nits, V_F and the digit order, fixed in the final pass); round 11: "GO after local corrections"; **revision 6** makes them (Lemma H before any programming, digest programmed in the fully masked game only, explicit mass factorization, empty target sets for unused tweaks, withdrawal before the prefix opens, exact freshness and the Forge^acc variant, same bound), figures unchanged, unchecked; 3,441 B, 931.00 vB per input, 1,043.50 vB per payment (hurry path) | external and human review of revision 6's Theorem F; consensus rule for 0xC8 under D40; the published reductions (unread) |
| Rule W10-F3 (3.4) | specification (revision 5): no F3 choice or timing depends on an unreleased F3 value; self-tests always pass; W9 subordinate | implementation; timing side channels are outside the model |
| Recovery policy (5.4) | specification: RC0 (birth binding) to RC8, fail closed; RC3' (any scan counts as a restore; third part of revision 6, check 8 finding 3); birth space and label cap C_lab are version constants; W9 in fixed index order; round-9 rebasing attack (A10) and round-10 alternative-birth attack (V1) written and run; both blocked (V2; check 7B's nine programs built from public fields, none adopted) | implementation; a stateless recovery leaf (unspecified) |
| Theorem RC (5.5): RecoveredDesc = OriginallyIssuedDesc | **Theorem RC uses no ledger premise** (no TD, TV, AV or CB; Spoof is bounded whole; round 14: standalone RC does not need TD; only Lemma BB and the composed bound carry the main theorem's ledger qualification); **proved in draft** (revision 6, rebuilt after round 11, which held the quantitative part: false independence step, projection used unconditionally); part (i), provenance of the bindings off Spoof, held by round 11; part (ii): Spoof <= Pr[not Good'] + Pr[B_salt] + Pr[B_treeown+] + the masked union through Lemma DP, about 2^-161 / 2^-137 at Q = 1, ≈ 2^-30 / 2^-22 at 2^128, max log2(Pr/Q) -158.0 / ≈ -137.0, met; adaptive repeated scans through Scan_I up to the first Spoof; qualified for shared programs, gap limits and reorganised funding; checked once internally (check 8: no break; Lemma H's order, the halting sentence and rule RC3' fixed in the third part); round 12: provenance GO, quantitative GO after a specified correction; **revision 7 makes it** (Lemma H projected on Gamma, masses and Spoof through the unhalted issued-only reference run with two branch tables; Spoof, Scan_I over I_root and R_t, the premises of (ii) and delta_R restated), same digits (2^-160.999999350 / 2^-136.999999997 at Q = 1); checked once internally (check 9: no break, every digit reproduced; one gap, TB not carried to real wallets, and one unclear point, N_X in the reference run); **third part**: TB's firing charged (eps_TB), N_X a rule of every run, the slot-uniformity and Coinc' sentences corrected, same digits; round 13: **GO for RC(i)**, **quantitative GO for RC(ii) with local edits**; **revision 8** makes them (uncapped display with eps_TB, prefix event for TB, salt restriction kept in every term using m with measured domain weights, ratio less than 0.33333340), same digits; round 14: **GO for RC(i) and the quantitative RC(ii) bound**, figures reproduced; **revision 9**: common weights in place of the mixed-weight paragraph, the salt coupling used directly (Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]), Rep_K an upper bound on the failure of premise R, same digits, unchecked | a check of revision 9; human review; recovery liveness |
| Lemma BB (5.6): Theorem 1-Q' with birth-bound secrets | **proved in draft as a re-count** (revision 5) with **item 4 rebuilt in revision 6** as Lemma DP (pool of N_beta slots per label, one distinguished, permutation invariance before issuance, uniform bijection at issuance, search domain and targets fixed at setup, halt at the first Spoof; exact toy G3); display now Pr[(BAD_rest or Spoof) and not Fork], or with Adv_fb^Q; Good' 2^-182.08 / 2^-166.08 and B_treeown+ 2^-204.08 / 2^-188.08 (rounded up); budget premise TB (N_T' counts a distinguished leaf and root per potential label); no digit moves. Without Lemma DP the honest fallback gives -130.54 (I, met) / -122.54 (II, not met). Revision 5's honest-call cross-check withdrawn (round 11). Checked once internally (check 8: no break, Lemma DP held on a larger toy); third part: Lemma H applied between Aux' and M with Lemma DP only on the right-hand side, the tree step's hidden-branch case, rule RC3' for D2; round 12: permutation argument and order of hybrids correct, mass step wrong on a pool collision; **revision 7**: masses through the reference run on Gamma, tree exception charged once outside (the printed form an upper bound), extraction amended (an uncreated candidate leaf of another label is event (a)), TB a cap on the experiment; same digits; checked once internally (check 9: no break); **third part**: TB is an analysis cap whose firing is charged, no digit moves; round 13: the TB charge correct in substance, two derivation fixes; **revision 8**: prefix event (K = 14 N_A, Rep_K <= C(K, 2) 2^-256 <= delta_R, fresh-salt coupling until a repeat) and a sharper bound **eps_TB <= 2^(-1243.252 N_A) / 2^(-1139.252 N_A)** (revision 7's -1242.803 / -1138.803 did not follow from its union bound); Lemma DP's post-issuance rule names other labels' slots; no digit moves; round 14: BB inherits the main theorem's ledger qualification; **revision 9**: stated for Fork_P with no ledger premise, and for Fork on LP by Lemma FP (record term with T_P(X)); per-root liveness figure approximately 2^-185.39 / 2^-169.39 (at most 2^-185.38 / 2^-169.38); no digit moves, unchecked | a check of revision 9; human review |
| Recovery trace satisfies the main theorem's premises (5.7) | **proved in draft** under A_dev, NV(W) and off Spoof (revision 5; was "argued"; check 7B checked the ten items, no hole) | Theorem 2 (liveness) for the restored wallet; review |
| What a restore recovers (5.4, "Recovery window") | **limited**: only coins of addresses still inside their delayed-path window, L P_alpha blocks from birth (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6; 2.8 years at Lambda 1, P 144), minus 2 P_alpha + 1 + W blocks; a later restore leaves no eligible epoch for this restore (RC6 forbids the fallback; revision 8 wording); the window is a necessary age condition only; RC8 keeps half a window at a loss only for coins meeting its age invariant (late deposits and reorganised sweeps can violate it) | the stateless recovery leaf; liveness after a restore |
| Fallback F1 (stock ML-DSA keygen) | one key: undecided (the exact 2^126.15 conclusion is withdrawn); many keys: not met, qualitatively | not a candidate |
| Fallback F2 (ML-DSA, 40-byte keygen) | sketch; needs hedged signing (deterministic signing gives a public test of K); exception to K2; lattice | dropped from the candidates |
| Inner commitments | all 40 bytes and tweaked in F3; R_o 40 bytes; a 32-byte SHA256(pk) commitment is not allowed under D40 | the Anchor leaf, if kept, needs a 40-byte commitment |
| Format D40 | specification only; needs a new witness version and activation | consensus specification, implementation |
| Fork / common prefix | **assumption**; Fork redefined with the first valid published body; AV and CB separate premises (Fact F2); revision 6 wrote that the theorems bound Pr[BAD and not Fork], a joint probability, not Pr[BAD \| not Fork] (6.1); since revision 9, Pr[BAD and not Fork_P] with no premise and Pr[BAD and not Fork and LP] (Lemma FP), with Pr[BAD] <= B_comb(Q) + Pr[Fork or not LP0]; since revision 10 (round 15), Pr[BAD \| not Fork] <= (B_comb(Q) + Pr[not Fork and not LP0]) / Pr[not Fork] for positive Pr[not Fork] (6.1); Poisson estimate (comparison only) below 2^-128 from M_T = 67 (10 %), 203 (25 %) | a network theorem with explicit constants; bounds on common prefix, eclipse, AV, CB and the timing of validity verdicts (6.1) |
| Eclipse of the signer | assumption; not computed | a price estimate |
| Record inclusion (Lemma IA, T*(X)) | sketch here; in `PROOF-E2.md` (Lemma C) proved in draft; round 10 found the record count right and no new defect | review |
| Bitcoin content binding (SHA256d) | **assumption; the generic bound 8 (Q + 1)^2 2^16 2^-256 stops certifying the per-query criterion near 2^109 and reaches 1 near 2^118.5** (revision 8, round 13; X6); last certified integer Q = 2^109 - 3 for the binding term alone (revision 9, Y4); with the composed hash bound added, about 2^66.03 (I) / 2^74.03 (II) integers below 2^109 (second part of revision 9, `proof_e2_r15b.out` G3); the witness commitment is a 32-byte double SHA-256; not an attack; Bitcoin-wide | a stronger argument, or an explicit Bitcoin binding assumption whose allowance fits in the same Q 2^-128 budget, for example Q 2^-129 (6.4); outside E2 |
| Liveness (Theorem 2) | proved in draft under h_b <= h_view + W; a false inclusion proof can burn attempts (6.4) | eps_lead, eps_cens bounds |
| Human review | none of the above | everything |

**Verdict.** For the hash components (E2's delayed path with birth-bound secrets, Lemma W with 320-bit roots, premise R
with delta_R charged, F3 under the repaired Theorem F, and the recovery event Spoof) the composed displayed bound meets
the per-query criterion at both budgets, as a bound on (BAD or Spoof) and not Fork_P with no ledger premise, and on
(BAD or Spoof) and not Fork and LP by Lemma FP (revision 9, following `PROOF-E2.md` revision 15; the second part of
revision 8 said "conditional on premise TD, or TV with CB"): 2^-23.972237 (I) and 2^-15.974472 (II) at Q = 2^128, maximum of log2(B/Q)
-151.972 and ≈ -137.0; revision 6 keeps these digits after rebuilding the recovery proofs that round 11 held (Theorem
RC with the exceptional events charged; Lemma BB's item 4 as Lemma DP, without which budget II would fail), and
revision 7 keeps them after the correction external review round 12 specified (the masses projected on Gamma and
bounded through a reference run; the tree exception charged once outside; TB a cap), checked once internally
(check 9: no break, every digit reproduced) and answered in its third part (TB's firing charged, N_X a rule of every
run); external review round 13 reproduced every figure and gave GO for RC(i) and quantitative GO for RC(ii) and the
recovery part of Lemma BB with local edits, which revision 8 makes (section 20: the TB prefix event and a sharper
eps_TB bound, eps_TB written in the displays, the salt restriction kept in every term using m), with no digit moving;
external review round 14 reproduced the figures again and gave GO for RC(i) and the quantitative RC(ii) bound, and
revision 9 makes its local edits (section 22: common weights, the salt coupling used directly, the Fork_P form, the
content-binding wording), with no digit moving; revision 9 is unchecked.
Revision 5 repaired the round-10 recovery counterexample (birth binding, Theorem RC), wrote out
the Theorem F repairs and the Lemma W step-5 coupling, and withdraws the two Lemma W forms that were false. Its draft
was checked once by an AI agent (check 7B: no break, no error); its final pass answered the three gaps that check found
(the restore scan's tree values, the time-dependent masked set, the recovery window) and moved no figure; its answer
for the tree values, "Lemma D per label", was then found insufficient by external review round 11 and is withdrawn,
replaced by Lemma DP in revision 6. Revision 6 was checked once internally (check 8: no break; three gaps and one error,
all local, answered in its third part, section 16, with no figure of the adopted design moving). End-to-end 128-bit security is **still not established**: no human has checked any of
it, and the third part of revision 6 by no one; rounds 11 to 14 gave end to end NO-GO; F3 is a stateful scheme whose bound holds only under RC5 and A_dev; recovery also
assumes NV(W), recovers only coins still inside their window (42.6 days at Lambda = 1, P = 6), and its liveness is not
proved; the ledger is an assumption (Fork redefined, AV and CB separate; every figure bounds Pr[BAD and not Fork_P], hence
Pr[BAD and not Fork and LP], not a conditional probability, and Pr[Fork or not LP0] is not bounded, 6.1), and Bitcoin's own 256-bit content binding is not certified at this target (the generic bound stops certifying the
per-query criterion near 2^109, the last certified integer being 2^109 - 3 for the binding term alone and about
2^66.03 (I) / 2^74.03 (II) integers below 2^109 with the composed hash bound added; it needs a stronger argument or an explicit Bitcoin binding assumption, 6.4); format D40
does not exist on any network. Theorem F's round-11 corrections are made in revision 6's second part (4.7, section 15),
unchecked.

**Suggested public status line (revision 10; external review round 15's wording, which replaces round 14's):** "E2's
draft hash-security proofs meet the stated 128-bit per-query criterion under explicit model assumptions. End-to-end
Bitcoin security remains unproved, and the drafts await independent human review." (Round 14's line: "E2's draft
hash-security bounds meet its 128-bit per-query target under explicit assumptions. End-to-end Bitcoin security
remains unproved, and the drafts await independent human review.") The bounds are on BAD and not Fork_P, and on BAD
and not Fork jointly with LP0 (TD's condition, or TV with local CB, height by height; `PROOF-E2.md` 2.2, Lemma FP),
not on Pr[BAD | not Fork] (6.1); the explicit assumptions include the ledger events, Bitcoin content binding and the wallet and device premises. When the fallback is described, add that it is stateful and
assumes signing devices cannot be cloned or rolled back (check 6, finding 4; restored in revision 6's second part,
after the recovery pass replaced the line that said it).

## 8. Checks run, prior work and credit

### 8.1 Checks

- `proof_e2_e2e9.py` (revision 9, with the 9.7 passage of `PROOF-E2-QROM.md`; `python3 -I -B`, standard library only):
  7 of 7 checks; output `proof_e2_e2e9.out`, byte-identical on a second run. Y1 the common-weight argument on an exact
  one-call toy with five adaptive policies (per-point bounds c / (N - J + 1) and c / N, Pr[Good'] <= (N - J + 1) / N,
  weights summing to one, the projected mass at most sum_D omega_D c_D / N); Y2 the salt coupling used directly on five
  exact toys of the capped setup (Pr[B_salt and not Rep_K] equal in the real and fresh-salt runs and at most
  Pr_fresh[B_salt]; toys where Pr[B_salt | not Rep_K] exceeds Pr_fresh[B_salt]); Y3 the rounding of the Rep_K and
  per-root liveness figures; Y4 the last certified integer Q, 2^109 - 3 (2^16 targets) and 2^101 - 3 (2^24), in integer
  arithmetic; Y5 the room the composed hash bound leaves in Q 2^-128 for a binding allowance; Y6 every figure of round
  14's verdict table; Y7 the text of the two notes. The toys show where the arguments hold; they prove nothing about
  real parameters beyond the arithmetic they print.
- `proof_e2_r14b.py` (second part of revision 8, with the second parts of `PROOF-E2.md` revision 14 and
  `PROOF-E2-QROM.md` revision 12; `python3 -I -B`, standard library only): 6 of 6 checks; output `proof_e2_r14b.out`,
  byte-identical on a second run. E1 premise TV with CB against TD on exhaustive toy ledgers; E2 the prefix route for
  delta_R in the uncapped run, and the X1 toy at K = 8 and K = 56; E3 the evaluation point x = 13 against the minimiser
  x* and exact per-A exponents for A = 2 to 2048; E4 the domain constants of the mass bound; E5 every figure of the
  final status; E6 the text of the three notes. The toys show where the arguments hold; they do not show that any
  ledger satisfies TD, TV or CB.
- `proof_e2_e2e8.py` (revision 8, with `PROOF-E2-QROM.md` revision 12; `python3 -I -B`, standard library only): 7 of 7
  checks; output `proof_e2_e2e8.out`, byte-identical on a second run. X1 the TB prefix event on five exact toys (seeds
  from a small set, salts from a lazily sampled random function): Pr[Rep_K] <= C(K, 2) / SP, Pr[TB_fire and not Rep_K]
  equal in the real and the fresh-salt runs, Pr[TB_fire] <= Pr[Rep_K] + Pr_fresh[TB_fire]; a toy where the uncapped run
  repeats a seed more often than the bounded-count allowance; Pr[Rep_K] within delta_R at both budgets; X2 the sharper
  discard bound (exact probability <= new union <= old union on six small populations; the x = 13 form against the
  exact coefficient for A = 2 to 128; the per-A exponents to 100 digits, -1243.252979590 and -1139.252979590, against
  the old -1242.802747427); X3 the per-root liveness figure; X4 every recovery figure with eps_TB explicit (RC
  uncapped, BB, composed), digits unchanged, convex, criterion met, and a second charge of Rep_K moving the Q = 1
  exponents by less than 1e-7 bit; X5 the absorption ratio (0.333333392705147 at budget I, less than 0.33333340 for
  every N_A >= 2^32); X6 content binding (per-query crossover 2^109.000000000 at N = 2^16, 2^101 at 2^24; one at
  2^118.5 and 2^114.5); X7 the text of both notes.
- `proof_e2_r13b.py` (third part of revision 7, with the second parts of `PROOF-E2.md` revision 13 and
  `PROOF-E2-QROM.md` revision 11; `python3 -I -B`, standard library only): 6 of 6 checks; output `proof_e2_r13b.out`,
  byte-identical on a second run. T1 the TB charge (the counting bound against the exact probability on six small
  populations; eps_TB at both budgets; the optional per-root rule as a liveness figure); T2 every recovery figure with
  eps_TB added, digits unchanged, convex, criterion met; T3 Coinc' inside B_treeown+ or not Good', and not inside
  B_treeown+ alone (exact toy, 46,656 configurations); T4 an unheld slot uniform for V in Good' only; T5 the union over
  N_X programs needs N_X as a rule of every run; T6 the text of the three notes.
- `proof_e2_e2e7.py` (revision 7, with `PROOF-E2-QROM.md` revision 11; `python3 -I`, standard library only): 6 of 6
  checks; output `proof_e2_e2e7.out`, byte-identical on a second run. H1 the reference run on two exact toys (one label
  with two births; two labels, one never issued): the swap C = R, D = H on the pool branch inputs preserves the joint
  law for every pool partition, M and Ref agree pointwise on Gamma, they differ only on Coinc' (round 12's collision,
  within and across labels), Ref's transcript never depends on an unheld slot, the projected masses and the Spoof step
  are bounded by the reference quantities, and an unheld slot is not uniform after conditioning on Gamma; H2 the tree
  exception charged once outside (the printed form is an upper bound); H3 delta_R absorbed in the salt term; H4 every
  figure, matching round 12's digits at 9 decimals; H5 the TB cap; H6 the text of the two notes.
- `proof_e2_r12b.py` (revision 6, third part, with `PROOF-E2.md` revision 12's and `PROOF-E2-QROM.md` revision 10's
  second parts; `python3 -I -B`, standard library only): 5 of 5 checks; output `proof_e2_r12b.out`, byte-identical on a
  second run. P1 the exact values behind every rounded exponent at Q = 1 and every budget-II maximum (finding 5); P2
  the two Lemma-BCP routes with the charged Spoof bound (finding 4); P3 the classical row, revision 4's design and a
  conservative re-count for RC0 with a restore scan (finding 7); P4 an exact toy for the order of the hybrids and the
  kept-masked case (findings 1 and 2); P5 the text of the three notes.
- `proof_e2_r12.py` (revision 6, second part, with `PROOF-E2.md` revision 12; `python3 -I`, standard library only):
  9 of 9 checks; output `proof_e2_r12.out`, byte-identical on a second run. H1 Theorem F's figures after the round-11
  corrections (2^-59.456893 at Q = 2^128, 2^-185 / 2^-169 at Q = 1, convex); H2 the order of the games on a one-qubit
  toy (programming the digest after a superposition query: total variation 1/2 unmasked, 0 masked); H3 the
  hidden-coordinate mass factorization on two exact toys (merged table; signing-prefix switch); H4 Forge^end inside
  Forge^acc on every short event sequence; H5 and H6 the reorganisation rule and the wallet slack of `PROOF-E2.md` 1.8;
  H7 Lemma W's v2 wording (expected largest multiplicity, tweak independence, rows unchanged); H8 the text of the two
  notes.
- `proof_e2_e2e6.py` (revision 6, `python3 -I`, standard library only): 8 of 8 checks; output `proof_e2_e2e6.out`,
  byte-identical on a second run. G1 the same-label collision 2/N - 1/N^2 and its split (B_treeown+ and the union
  term); G2 sorted branch inputs (at most 2 m N_beta candidates per input, every cross-label alias an owner output
  coincidence); G3 Lemma DP on an exact toy (81 policies: the pool run equals the masked run, revision 5's per-label
  construction differs); G4 Theorem RC with the exceptional events charged; G5 Lemma BB repaired, with Adv_fb and
  composed, the TB sensitivity, the honest fallback (-130.54 / -122.54) and the withdrawn honest-call route; G6 the
  rounding of the two birthday exponents; G7 the text of this note and of `PROOF-E2-QROM.md` revision 10.
- `proof_e2_r11b.py` (final pass of revision 5, with the two main notes; `python3 -I`, standard library only): 7 of 7
  checks; output `proof_e2_r11b.out`, byte-identical on a second run. C1 the restore scan's tree values: every
  potential leaf and root as a target fails at budget II (-122.54), argument (a) with B_treeown over
  N_T' + 2 N_A N_beta and V_F = 1,237 leaves -23.972237 / -15.974472, argument (b) (honest calls) gives -151.97 /
  -136.84; C2 Lemma D per label on an exact toy; C3 the recovery window and restore deadline (brute force) and RC8;
  C4 V_F = 1,237 and the digit order; C5 the version birth window and W9 in index order (exact toy); C6 the text of
  the three notes. Revision 6 supersedes C1's arguments (a) and (b) and C2 (round 11: per-label Lemma D does not fix
  the search domain at setup; the honest-call count does not establish S1' and S4'); see G3 and G5 above.
- `proof_e2_e2e5.py` (revision 5, `python3 -I`, standard library only): 10 of 10 checks; output `proof_e2_e2e5.out`,
  byte-identical on a second run. V1 the round-10 alternative-birth attack at full size (scan adopts A', release of
  g_12 at 614, theft of A at 621 passes V3 to V7); V2 birth binding blocks it and every variant built from public
  fields, and recognises the genuine A with its issued birth only; V3 the restore scan cost; V4 outstanding records
  under W1' and e_R (149,835 cases) and the counterexample without W1'; V5 Lemma BB, Theorem RC's Spoof bound and the
  composed figures for the adopted re-count and the two weaker routes (the coupling with its corrected leaf mass,
  Spoof outside the square root), with the headline movement; V6 the Theorem F repairs (policy counterexample 3/(2N), the coupling
  on a toy, chain k = 80, V_F = 1,236 as first counted (1,237 with the intent hash, C4 above), B_F(Q + V_F) and its
  convexity); V7 Lemma W (step 5 on a toy, the v2
  counterexample, the max-form toy, the corrected v2 rows); V9 repeated restores and races (720 restores over every
  order of five fundings, two of them genuine); V8 the text of this note.
- `proof_e2_e2e3.py` (revision 3, `python3 -I`, standard library only): 20 of 20 checks; output `proof_e2_e2e3.out`.
  A1 the round-9 attack and its repair on a toy; A2 F3 revision 3 at full size (sign, verify, negative cases);
  A3 the round-9 cost table; A4 the checksum lemma and the first-agreement extraction, exhaustively on toys; A5
  Theorem F; A6 Lemma W with the round-9 repairs and the reviewer's figures; A7 the A_ent counterexample; A8 the ML-DSA
  correction; A9 the two ledger estimates; A10 rebasing; A11 framing with QW1/fbrnd; A12 the text of this note.
- `proof_e2_r10.py` (revision 4, `python3 -I`, standard library only, written from the notes' text): 5 of 5; output
  `proof_e2_r10.out`. F1 F3 at full size with the index rule (o in 4..255 rejected before any hashing; without the
  rule o = 4 reaches node tweaks (1, 2) and (2, 1), which carry no owner value); F2 the same forgery on a toy, accepted
  without the rule and rejected with it; F3 Theorem F's figures unchanged; W1 Lemma W step 4 in tweak mode, exact
  (revision 3's equality fails, 9/25 against 1/2; the coupled table has exactly the ideal law, so the inequality holds
  for every event); T1 the fixes present in the three notes and the passages check 6 listed gone.
- The sixth check's own script `proof_e2_check6.py` (12 checks) recomputes every figure independently; its K10 lists
  the six passages it found stale and passes only while they are present, so after revision 4 it reports 11 of 12 by
  design (section 11).
- `proof_e2_e2e.py` (revision 1) and `proof_e2_r8.py` (revision 2): rerun, outputs kept as the record; their F3
  figures (E7, E9, R6: the estimate with the constant 24) and their ML-DSA one-key threshold (R5: 2^126.15) are
  superseded by A3, A5, A6 and A8. The rerun results are listed in section 10.

### 8.2 Prior work and credit

- **The round-10 external reviewer** (summary in `REVIEW-R10.md`) found the alternative-birth counterexample to
  revision 4's recovery scan (checked by the reviewer with 40-byte SHAKE256 steps) and the repair route (authenticated
  equality of the recovered and the originally issued descriptor, or fail closed); the smaller recovery points
  (outstanding future records, A_dev against RC2, the DESC wording, the scope of RC5 and RC6); the policy counterexample
  to Lemma F-L (3/(2N)) and the six Theorem F repairs, including the zero-length chain walk (fix through checksum chain
  k = 80) and the verification-timing gap; the counterexample to revision 4's v2 form of Lemma W (2^-289 against about
  2^-315) and the toy against the max form (23/128 > 1/8), and the coupled query for step 5; the Fork redefinition,
  body availability and garbage-body remarks. Birth binding was named as an option by the round-9 reviewer
  (`REVIEW-R9.md`); revision 5 adopts it.
- **The round-9 external reviewer** (summary in `REVIEW-R9.md`) found the chosen-message collision attack on F3
  revision 2 and proposed the randomiser repair with its costs; found the rebasing attack and the recovery invariants;
  gave the four Lemma W repairs (the A_ent counterexample, projected conditioning, restricted independence with an
  event class, delta_R) and recomputed the composed figures -23.973593 / -15.974477; corrected the ML-DSA query
  accounting and found the deterministic-signing tester for K; gave the Poisson labelling, the bound-crossover
  wording and the T*(X) route for Lemma IA. The reviewer also confirmed AHU 2019 Theorem 3 from an author-hosted copy.
- The seventh AI check (`PROOF-E2-CHECK7B.md`, script `proof_e2_check7b.py`) tried nine programs built from public
  fields against birth binding at full chain length (none adopted), and found the wrong reason for leaving the restore
  scan's tree values out of term (d) together with both repairs, the time-dependent masked set of Theorem RC, the
  unquantified recovery window, the missing restore inputs (birth space start, label caps), the creation-order
  ambiguity of RC3, Spoof on the final chain only, the V_F and digit-order nits, the Lemma W wording and the stale
  cross-references. A concurrent check by another run (`proof_e2_check7.py`, no report file) agrees on the figures.
- The sixth AI check (`PROOF-E2-CHECK6.md`) found the missing index rule of the 0xC8 validation (with a toy forgery),
  the false independence claim in Lemma W's step 4 (with an exact toy) and the coupling that repairs it, the privately
  kept creation body, the clone assumption written as a rule, and the inconsistencies fixed in revision 4.
- The round-8 reviewer (`REVIEW-R8.md`) set the end-to-end work order (320-bit roots, the ML-DSA bottleneck, inner
  widths, ledger items). The fifth AI check (`PROOF-E2-CHECK5.md`) found the root-generation gap in Lemma W, the
  missing hiding term in the F3 sketch, and the uncharged clause of premise R.
- One-way to hiding: Unruh, EUROCRYPT 2014; Ambainis, Hamburg and Unruh, CRYPTO 2019 (Theorem 3; not read by us,
  ePrint 403). Marked search: Zhandry, CRYPTO 2012 and ECCC TR12-140, as cited in `PROOF-E2-QROM.md` section 4.
  Conditional min-entropy: König, Renner and Schaffner, IEEE Transactions on Information Theory 55(9), 2009.
- Standards read for this revision: RFC 8391 (XMSS; section 4.1.9, Algorithm 12: the randomiser and "MUST NOT output
  the signature before the private key is updated"), NIST SP 800-208 (sections 8.1 and 9.1). Cited from earlier
  revisions: FIPS 204, FIPS 205, NIST SP 800-90A.
- Hash-based signatures, not read (ePrint 403 or not attempted): Hülsing 2013 (W-OTS+); Hülsing, Rijneveld and Song,
  PKC 2016; Bernstein et al., CCS 2019 (SPHINCS+); Hülsing and Kudinov, ASIACRYPT 2022. SHRINCS, named by the reviewer,
  not read.
- Bitcoin: BIP-32, BIP-39, BIP-141, BIP-350 (bech32m), BIP 54, CVE-2012-2459; Lerner 2018. Ledger: Nakamoto 2008;
  Garay, Kiayias and Leonardos 2015; Pass, Seeman and shelat 2017; Gaži, Kiayias and Russell 2020; Dembo et al. 2020;
  Guo and Ren 2022; Grunspan and Pérez-Marco 2018; Heilman et al. 2015.

## 9. Revision 2 (fifth AI check, `PROOF-E2-CHECK5.md`)

Every finding of the check that concerns this note, and what revision 2 does. The check's findings 1 to 10 concern
the two main notes and are answered there (`PROOF-E2.md` 14.5, `PROOF-E2-QROM.md` 17).

| Check-5 finding | Category | Revision 2 |
|---|---|---|
| 5: premise R's clause "no non-owner evaluated the root input first" is in no bound; as a term it would be 2^-84 at q = 2^128 | gap | Clause dropped (3.4). The salt term's N_A is now the sum of per-wallet caps fixed at setup, and candidates are chosen on the owner side only (R-c). Not quite the check's proposed fix: conditioning on the owner-side history alone does not cover an adversary that knows future salts and chooses which wallets create addresses; the caps do (`proof_e2_r8.out` R4, exact toys). |
| 11: Lemma W assumes roots independent of the oracle, but 2.1 makes R with the oracle | gap | The root inputs join S (3.2, step 2); A_ent is now on the entropy input, k_in >= 320; rule K0; eps_seed gains N_W 2^-k_in. Composed bound -23.9736 / -15.9745 at 2^128 (was -24.1256 / -16.1265), criterion met; the seed criterion with k_in = s is s >= 259 + log2 N_W. |
| 12: Lemma W's reading of Ambainis, Hamburg and Unruh 2019, Theorem 3, not checked against the paper | open | Still open: ePrint answered 403 again. Stated in 3.2 and in section 6. |
| 13: "2^-152.0" in 3.3 is the seed terms only | unclear | Now "whose seed terms are 2^-151.0; the total is 2^-137.0" (3.3); the seed terms moved by one bit with the 2^-k_in term. |
| 14: 5.1 said no wait tier reaches 2^-128 | error | Corrected in (d), 5.1, 5.3 and section 6: in Nakamoto's estimate the first tier below 2^-128 is M_T = 67 at 10 % and 203 at 25 %; Fork stays an assumption because the estimate is not a bound. |
| 15: F1's "not met" should rest on the attack | gap | New column in 4.2: the Grover attack breaks the criterion from about 2^126.15 (one key) and 2^(126 - log2 N_pk) for many keys. Check 5's 2^126.19 and 2^94.06 are the first points of its 1/16 grid above these thresholds. |
| 16: F3's sketch omits a hiding term; FB2 can break one-time use | gap | Hiding term written in (4.6): 2^-58.43 at 2^128 (was 2^-59.42). FB2's restart rule is mandatory, and the signer refuses the fallback when key 3 may have been used; the state problem stays open. |
| 17: F2 keeps a 32-byte K, which K2 forbids | unclear | 4.3 now says F2 is an exception to K2. |
| 18: the notes are out of sync | unclear | One synchronisation pass: this note's header and sections 1 and 6; W6' stated in `PROOF-E2.md` 1.6 beside W6; the cross-references and the status of premise R agree in the three notes (`proof_e2_r8.out` R9 checks the phrases). |

Reruns for revision 2: see `PROOF-E2.md` 11 (revision 8), which lists every script and saved output.

## 10. Revision 3 (round-9 external review, `REVIEW-R9.md`)

The round-9 items that belong to this note, in the reviewer's priority order, and what revision 3 does. The
main-theorem remarks (N_A wording in the main note, the 632 explanation, the premise R wording there, the T*(X)
rewrite of Lemma C) are answered by another author in `PROOF-E2.md` revision 9 and `PROOF-E2-QROM.md` revision 7.

| Round-9 item | Revision 3 | Status |
|---|---|---|
| 1. F3: chosen-message collision attack (about 2^106.7); withdraw 2^-58.43 | Attack written out (4.4) and run on a toy (A1); per-query criterion broken from about 2^96; revision 2's estimate and its constant 24 withdrawn | attack recorded |
| 1. Repair: 40-byte randomiser R_o (or sign the full intent) | Randomiser adopted with reasons (4.6): Der domain QW1/fbrnd, label with candidate and key index, computed after the message is final, carried in the signature (FB-R); exact layout (4.5); 3,441 B, 931.00 vB, 1,043.50 vB, 1,276 fallback-specific Keccak-f excluding the template hash (A2, A3). Full-intent signing kept as the alternative (1,401.00 vB) | specification |
| 1. A QROM proof of the repaired construction at n = 40 | Theorem F (4.7): Lemma H with a time-varying hidden set (chains below the signed digits, unsigned keys, prefix sets of unreleased randomisers), Lemma F-L, the randomised-target step, Lemma S' with one target per tweak, a deterministic extraction (A4). Multi-target over all N_fb leaves inside the statement. 2^-59.46 at 2^128, 2^-185 / 2^-169 at Q = 1, criterion met. The published reductions (Hülsing-Kudinov 2022, Bernstein et al. 2019) could not be read (ePrint 403); Hülsing 2013 and Hülsing-Rijneveld-Song 2016 were not read either; not used | proved in draft, unchecked |
| 2. Recovery: rebasing attack; immutable descriptors, no namespace reuse, never rebase, fail closed, fresh root | Attack written (5.1) and run (A10), including the shared fallback leaf; policy QW1-REC, RC1 to RC4 (5.3); birth-in-label option recorded, not adopted | specification |
| 2. F3 state: durable non-rollback state, clones, a stateless or reserved recovery path, or refusal; replace mixed FB2 | RC5 (durable state before release, SP 800-208 section 8.1 rule), RC6 (no fallback for pre-restore addresses; an optional separately committed stateless recovery leaf, not specified); FB2 withdrawn; reserved key rejected because it bounds one recovery only (5.2) | specification; the stateless leaf open |
| 3. Lemma W repair 1: A_ent with oracle independence and side-information scope | A_ent rewritten (2.1): clause 1 oracle independence (counterexample A7), clause 2 entropy given Z, tweaks and other inputs, clause 3 quantum side information declared open; "two sources" called a policy | done |
| 3. Repair 2: projected conditioning, p = Pr[G_seed] | Steps 0 and 6 (3.2): p P_guess\|G <= eps_seed, p P_right\|G <= P_ideal, AHU multiplied by sqrt(p); the 1 / (1 - delta) factor removed | proved in draft |
| 3. Repair 3: restricted independence; events preserved by the abstraction | Step 3 (simulation relation Sim reading neither e nor R), step 4; the admissible event class defined, BAD and not Fork shown admissible (3.1) | proved in draft |
| 3. Repair 4: charge delta_R; recompute | 3.3: delta_R <= N_T'^2 2^-257 inside the square root; -23.973593 / -15.974477 at 2^128, max log2 B/Q -151.974 / -137.000, reproduced (A6); the optional max form also proved (step 5): -24.125560 / -16.126493 | proved in draft |
| 4. ML-DSA: withdraw the exact one-key 2^126.15 | 4.2: two calls per iteration, false positives; the ideal one-key attack meets the criterion (A8); conclusion withdrawn; multi-key weakness kept qualitatively | corrected |
| 4. F2: deterministic-signing public tester for K | 4.3: the tester written; hedged signing with an analysed rnd required; F2 dropped from the candidates | corrected |
| 5. Ledger: Poisson vs fixed deficit; bound crossovers; consensus-difficulty wording | 6.3: both estimates labelled and computed (67 / 203 Poisson, 40 / 80 fixed deficit, A9); 6.4: "fails to certify", not an attack; 6.2: "blocks satisfying the branch's consensus difficulty rules" | corrected |
| 5. Lemma IA with actual immutable targets T*(X) | 6.4: requirement, targets, claims, "only freezes" limited to intent safety, Fork not narrowed; integrated into `PROOF-E2.md` revision 9 by another author | sketch here |
| Premise R discharge wording (main-theorem remark, also in 3.4 here) | 3.4 rewritten in five steps; the general sentence withdrawn | proved in draft |

**Reruns for revision 3** (every `proof_e2_*.py` with `python3 -I`; output compared with the saved file, not
overwritten): `proof_e2_bounds`, `check`, `check3`, `check4`, `check5`, `e2e`, `qrom`, `qrom3`, `r3`, `r4`, `r5`, `r7`,
`r8`, `r9` and `sim` reproduce their saved outputs byte for byte; `proof_e2_lemmas.py` has no saved output and passes.
`proof_e2_r6.out` differs in one line, Y5's printed body line counts of the two main notes, which grew with their
revisions (as in the earlier reruns); no check result changes. `proof_e2_r8.py` R9 reads this note's body: revision 3
keeps every phrase it requires and none it forbids. `proof_e2_e2e3.py` is new: 20 of 20, output
`proof_e2_e2e3.out`, byte-identical on a second run.

## 11. Revision 4 (sixth AI check, `PROOF-E2-CHECK6.md`)

The sixth check examined revision 3 with `PROOF-E2.md` revision 9 and `PROOF-E2-QROM.md` revision 7. It found no break
of F3 revision 3 or of the recovery policy, reproduced every figure independently, and listed 16 findings. Every finding
is answered here or in the main notes (`PROOF-E2.md` 14.7, `PROOF-E2-QROM.md` 19). Nothing is disputed. No figure moves.

| Check-6 finding | Category | Revision 4 |
|---|---|---|
| 1: the 0xC8 validation rule and `F3.verify` never check o < 4; with o = 4 the path ends at node tweak (2, 1), outside Theorem F's case split | gap | 4.5: "exact length and o < 2^h = 4" added to validation, with the reason; 4.7: hypothesis "validation as in 4.5" and o* < 4 stated at the start of step 5; `proof_e2_e2e3.py`'s `F3.verify` gets the rule (output unchanged); `proof_e2_r10.out` F1 and F2 test it at full size and on a toy. Still a 320-bit preimage without the rule, so no figure moved. |
| 2: write H1 to H3 out for S(t); W9's self-test must not evaluate QFB/msg under a real key's prefix | ok, two places to write out | 4.7 step 1: H1 to H3 written for S(t), with the release record and Good_P; 3.4 and 4.5 (FB-R): no owner evaluation of a real key's digest before it signs, self-tests included; `PROOF-E2.md` W9 says the same. |
| 3: the round-9 attack and the costs | ok | Nothing to do. |
| 4: F3's safety rests on signer hardware; the public line does not say so | unclear | A_dev (2.1) added to Theorem F's hypotheses, to 4.8 and to the status table as an assumption; the public line (section 7) now says "stateful" and "assumes signing devices cannot be cloned or rolled back". |
| 5: Hülsing-Rijneveld-Song credited in 4.7 while 4.8 says it was not read; SP 800-208 not re-read by the checker | unclear | 4.7: the attribution marked as from memory, the paper unread, the argument independent of it. SP 800-208 sections 8.1 and 9.1 were read for revision 3, as stated; this revision did not re-read them. |
| 6: the rebasing attack and RC1 to RC4 | ok | Nothing to do. |
| 7: clone detection written as a rule; no device can observe another live device | gap | A_dev clause 1 (2.1) states it as a device assumption next to A_ent; RC2, RC5, 5.4 and 5.5 now point to it; 5.4 stays "argued" and now says "under A_dev". |
| 8: descriptor storage contradicts the main note; stale pointers | unclear | RC3 says descriptors are kept in durable device storage and the backup holds none (as 2.2 already did); `PROOF-E2.md` section 3 corrected to match (revision 10), and the stale pointers in both main notes updated. |
| 9: Lemma W step 4's independence claim is false in tweak mode (exact toy 9/25 against 1/2) | error (in a justification) | Step 3 now states the conditional independence actually used; step 4 replaced by the coupling D' = D_run on G_seed, fresh otherwise, giving p P_right\|G = Pr_G[E and G_seed] <= Pr_ideal[E]; the equality is no longer claimed in either mode (in v1 it would also need Z independent of the entropy inputs, which A_ent does not assume). `proof_e2_r10.out` W1 recomputes the toy. No figure moves. |
| 10: the other Lemma W repairs | ok | Nothing to do; AHU 2019 Theorem 3 still unread by us (403), as stated in 3.2. |
| 11: a privately kept creation body is not a function of the transcript that S4' needs | gap | Answered in `PROOF-E2.md` 2.2 (revision 10) and `PROOF-E2-QROM.md` 5.2 (c) (revision 8): a creation body is a **published** one; here 6.4's requirement says "published" and records that Fork gains the unpublished-body case. |
| 12: the T* rewrite | ok | 6.4 and section 7 now record the check's result. |
| 13: W9's "own coins" inconsistent between the notes; "coins" means random bits elsewhere | unclear | 3.4 (R-c) aligned with `PROOF-E2.md` W9 (leaf data only; not the chain, messages or UTXOs); a paragraph on the two senses of the word; the main notes write "random bits" or "UTXOs". |
| 14: the main-theorem figures and the constant; N_I counts fallback-signed intents | ok | 4.7 now says that even N_I = 2^60 moves no printed digit (the check's K9). |
| 15: ML-DSA and ledger wording | ok | Nothing to do. |
| 16: P is F3's public seed here and the epoch period in `PROOF-E2.md`'s DESC | unclear | `PROOF-E2.md` DESC now writes P_alpha. |

**Reruns for revision 4** (every `proof_e2_*.py` with `python3 -I`, before and after the edits; outputs compared with
the saved files, not overwritten): listed in `PROOF-E2.md` section 11 (revision 10).

## 12. Revision 5 (round-10 external review, `REVIEW-R10.md`)

The round-10 items that belong to this note, in the reviewer's priority order, and what revision 5 does. The ledger
items for the main notes (the Fork redefinition in their text, body availability, the garbage body) are the other
author's; this note records them in 6.4. Nothing is disputed.

| Round-10 item | Revision 5 | Status |
|---|---|---|
| 1. Recovery: the alternative-birth counterexample (A' with birth 90 over the public G of an unfunded A of birth 100; g_12 released at 614; theft of A at 621) | Written out (5.2) and run at full size with real SHAKE256 (V1): the scan's unique match is A', the theft passes V3 to V7 | attack recorded |
| 1. Repair: authenticated equality RecoveredDesc = OriginallyIssuedDesc, or fail closed | **Birth binding** (RC0): the address secret's label includes (e_0, pcode, vf); recognition by recomputation (RC3); hints need no authentication. **Theorem RC** (5.5): equality off Spoof, Pr[Spoof] 2^-222.5 / 2^-214.5 at Q = 1, 2^-30 / 2^-22 at 2^128. Attacks reusing the genuine e_0, pcode, subtree or other fields tried (V2): none recognised. The MAC alternative is described and not adopted, with reasons (5.4). Cost: no on-chain byte; restore scan about 500 times slower (V3); Lemma BB (5.6): Theorem 1-Q' re-counted over every potential birth (headline +0.0014 bit at budget I; a slot coupling first claimed to move nothing is withdrawn as stated, its leaf mass doubles) | specification; Theorem RC and Lemma BB proved in draft, unchecked |
| 1. (a) Outstanding future-epoch records | Excluded: rule W1' and first restored epoch e_R under premise NV(W) (RC7, V4); the multiplicity case is not claimed | specification; NV(W) an assumption |
| 1. (b) A_dev allows one active device per root; RC2's disjoint ranges do not | RC2 rewritten: one active device per root; A_dev clause 1 says so; multi-device setups use several roots | done |
| 1. (c) DESC wording | "no derivation label is reassigned to a different address or creation descriptor" in K3 and 5.4; proposed to the main note's author, not edited there | proposed |
| 1. (d) RC5 and RC6 do not authenticate the delayed-path descriptor | Scope stated in 5.4 | done |
| 4. The recovery trace satisfies the main theorem's premises | 5.7: premise by premise (one owner, secrets, DESC, caps, W1, W2 and Lemma K, W10 off Spoof, F3, Lemma W, authorised intents) | proved in draft under A_dev, NV(W), off Spoof; liveness open |
| 2. F-L: independent-coordinate coupling | 4.7 step 2: E_aux with every labelled coordinate independent and one programmed point per tweak; exact on Good_P with no collision term; exposure of labelled coordinates, public outputs with hidden inputs; exact toy (V6) | proved in draft |
| 2. Owner-policy premise (the 3/(2N) counterexample) | Rule W10-F3 (3.4): acceptance, timing, signing index, intent and release choices read no unreleased F3 value; self-tests always pass; W10 applies to F3 and W9 is subordinate; counterexample exact (V6) | specification |
| 2. Randomised target as consistent programming | 4.7 step 3: H(x_o) := t_o, every later response at x_o included | done |
| 2. Lemma S' domain and honest evaluations | 4.7 step 4: D = non-owner chain, key and node inputs U all well-formed digest inputs; x_o withdrawn at signing before its prefix opens; owner evaluations confined to programmed owner points and the signing operation; validators, relays and terminal verifier counted | done |
| 2. Extraction A (zero-length walk) | 4.7 step 5.4: checksum chain k = 80, sum (15 - d_i) <= 1,200 = 0x4B0, leading digit <= 4, walk length >= 11 (V6) | done |
| 2. Extraction B (verification timing) | Terminal verification experiment with the signing history fixed; reduction from the protocol experiment (deterministic re-verification); V_F = 1,236 extra calls; Pr[Forge] <= B_F(Q + V_F), same printed figures; convexity of B_F(Q + V)/Q proved (4.7) | proved in draft |
| 2. Keep B_F(Q), 4,987 and convexity | Kept | done |
| 3. Lemma W step 5 through the coupled query | 3.2 step 5: p P_guess\|G <= Pr[x' in S] <= N_W 2^-k_in + N_W 2^-s; figures unchanged; toy (V7) | proved in draft |
| 3. v2 false under average A_ent (2^-289 against about 2^-315) | Revision 4's v2 form withdrawn; v2 restated with N_W in the source-input term (2^-284 on the example); 2.4 corrected (v2 at 256 bits: 2^34 / 2^42, not 2^3) | withdrawn and restated |
| 3. Max form unproved (23/128 > 1/8) | Withdrawn under A_ent; both old forms restated under the pointwise premise A_ent^pw, not adopted | withdrawn |
| 1. Repeated restores and races between loss and funding (work order) | 5.5: the scan is deterministic, I never grows after the first loss (RC3, A_dev), bindings depend on the set of on-chain programs, not their order; each later restore is a recovery trace with e_R recomputed; V9: 720 restores over all 120 orders of five fundings bind exactly the issued births | proved in draft (argument in 5.5); run at full size |
| (this revision's own correction) A first draft of revision 5 claimed that a slot coupling leaves Theorem 1-Q' as printed for birth-bound secrets with the restore scan | Withdrawn as stated: masking the unused births makes a leaf input match the slot's anchor or the unused birth's anchor of each label, so the leaf mass is 2 N_A 2^-n, not N_A 2^-n (a max taken for a sum); Lemma BB is the re-count (5.6); the corrected coupling (2^-23.829230 / 2^-15.830072) and Spoof outside the square root (2^-23.947031 / 2^-15.947898) are printed for comparison (V5) | corrected |
| 5. Ledger: Fork redefined, body availability, first published against valid body | 6.4 corrected; definitions stay the main note's | recorded |

**Reruns for revision 5** (every `proof_e2_*.py` with `python3 -I`, before and after the edits; outputs compared with
the saved files, not overwritten): all 21 earlier scripts exit 0. Byte-identical: bounds, check, check3, check4,
check5, e2e, e2e3 (20 of 20, A12 still passes), qrom, qrom3, r3, r4, r5, r7, r8 (R9 still passes), r9, r10 (T1 still
passes), sim. Different, explained: `proof_e2_check6` (11 of 12; its K10 passes only while the six passages it listed
are present, and revision 4 removed them, as section 11 records); `proof_e2_r6` (18 of 18; it prints the body line
counts of `PROOF-E2.md` and `PROOF-E2-QROM.md`, which the other author is revising); `proof_e2_r11` (the other author's
new script, being edited during this revision: its saved output has 15 checks, the current script 16, adding B8 on this
note's design; all pass). `proof_e2_lemmas` has no saved output; it prints ALL CHECKS PASS. New: `proof_e2_e2e5.py`,
10 of 10, output saved and byte-identical on a second run. **Final rerun** (after the last edit of this revision, with
the other author's notes and `proof_e2_r11.py` settled): every earlier script byte-identical to its saved output except
`proof_e2_check6` (11 of 12, as above) and `proof_e2_r6` (one line, the body line counts of the two main notes, now 2,417
and 1,259); `proof_e2_r11` is now byte-identical to its saved output (16 of 16).

## 13. Revision 5, final pass (seventh AI check, `PROOF-E2-CHECK7B.md`)

The first pass of revision 5 was interrupted before it was complete; an AI agent then checked that draft (kept as
`PROOF-E2-E2E-r5-draft.md`) with the drafts of `PROOF-E2.md` revision 11 and `PROOF-E2-QROM.md` revision 9:
`PROOF-E2-CHECK7B.md`, 13 findings, **no break, no error, three gaps**, several unclear points; every figure
reproduced. The final pass answers each finding below. Nothing is disputed. No displayed figure moves
(`proof_e2_r11b.out` C1, C4). The attacks and toys cited are the round-10 reviewer's unless marked; the gaps were found
by the check. The final pass has not been checked by anyone.

| Check-7B finding | Category | Final pass |
|---|---|---|
| 1: birth binding stops the alternative-birth attack class (nine programs from public fields, full chain; label-only derivation adopts four) | ok | Nothing to do; recorded in 8.2 and section 7. |
| 2: the restore scan's leaf and root values left out of term (d) for a reason about usefulness, not about S4'; counting them breaks budget II (-122.54); term (b) and (d) count inconsistently | gap | 5.6 item 4: **Lemma D per label** over the birth-indexed set C_lambda (D1 to D4 checked; the scan runs after the last creation), so T stays at N_T' setup-fixed values and the scan's values join B_treeown (2^-204.1 / 2^-188.1); argument (b), honest calls, as a cross-check (-151.97 / -136.84); a paragraph on why term (b) keeps every pre-sampled chain (no per-label chain slot without Lemma BCP, which fails with Lambda in the birth) while term (d) does not. C1, C2. The same in `PROOF-E2-QROM.md` 9.7. |
| 3: Theorem RC's masked set "never created" depends on the future; Lemma H needs a function of the registers | gap | 5.5 (ii): indices **not created by time t**, an index leaves at its creation (AC's D4); after the first restore the two sets coincide, so the bound is unchanged. Lemma BB item 2 and the QROM note say the same. |
| 4: the recovery claim does not say which coins a restore freezes | gap | 5.4 "Recovery window": necessary condition h_R - e_0 P_alpha <= (L - 2) P_alpha - 1 - W, table of L P_alpha (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6; 2.8 years at P 144), late payments frozen; rule **RC8** (sweep before half the window) with its restore deadline; the header, (d), 5.7, 5.8 and section 7 carry the condition; the public line says "only for recent addresses". C3. |
| 5: the backup holds neither the start of the birth space nor the label caps; hints above the cap | unclear | 2.3: birth space and label cap are constants of QW1 version 1 (E_act(P) = floor(H_act / P), window 2^20 epochs; C_lab in fixed index order), so a restore needs the root only; RC3 ignores hints outside the birth space or at or above C_lab, so the scanned set is the N_A N_beta pairs Theorem RC counts. C5. |
| 6: RC3 recomputes candidates "in the creation order" | unclear | RC3 and 3.4 step 4: W9's duplicate check runs in fixed index order over every label below C_lab, created or not, at creation and restore alike; a deviating device differs only on a repeated 128-bit salt (C_lab^2 2^-129, liveness only). C5 (exact toy: creation order not reproducible, index order always). |
| 7: Spoof defined on the final chain only | unclear | 5.5: Spoof over every chain view any scan reads; N_X counts those programs (section 1); the bound and Lemma W's admissibility unchanged (3.3). |
| 8: Theorem F repairs correct; nits: V_F = 1,237 with the intent hash; state the digit order | ok, two nits | 4.7: V_F = 1,237, no digit moves (C4); 4.5: every value most significant first, and 4.7 step 5.4 says that the leading-digit bound needs it (with least significant first a zero-length walk exists, C4). |
| 9: Lemma W step 5 correct; reword as conditional independence given (u, Z); v2 and max withdrawals right | ok, one wording | 3.2 step 5 reworded. |
| 10: RC7 and section 5.7 hold (+ 2 is the smallest offset that works) | ok | Nothing to do. |
| 11: E2E 6.4 still says "published bodies" without "valid", AV, CB or Fact F2 | unclear | 6.4 aligned with `PROOF-E2.md` 2.2 (first valid published body, AV, CB, Fact F2); header bullet (f) and section 7. |
| 12: stale cross-references (5.6 and section 7 say the QROM note is not updated; the DESC message to the main note's author is answered; the main note's DESC row) | unclear | 5.6's closing paragraph, 5.4's DESC paragraph and section 7 updated; the main note's DESC row now points to Theorem RC (`PROOF-E2.md` 14.9). |
| 13: figures reproduce | ok | Nothing to do. |

**Reruns for the final pass** (every `proof_e2_*.py` with `python3 -I -B`, before and after the edits; outputs
compared with the saved files, not overwritten): listed in `PROOF-E2.md` 14.9.

## 14. Revision 6 (external review round 11, recovery items)

External review round 11 examined revision 5 with `PROOF-E2.md` revision 11 and `PROOF-E2-QROM.md` revision 9. For
recovery it gave **GO for provenance** of accepted bindings outside Spoof and put the quantitative theorem **on hold**;
end to end it gave **NO-GO**. Revision 6 answers the recovery items (its items 1 and 2, and the rounding remarks). The
Theorem F corrections, the ledger items and the main note are not handled here. Every figure is from
`proof_e2_e2e6.out`; a second run of `python3 -I proof_e2_e2e6.py` prints the same bytes. Nothing below has been
checked by anyone.

| Round-11 item | Revision 6 |
|---|---|
| RC: false independence step; two candidate programs of one label are equal with probability 2/N - 1/N^2 | 5.5 step 4: the leaf half (two equal slots) is inside B_treeown+, the branch half is the union term over H at distinct inputs; the uniformity claim is withdrawn. G1. |
| RC: Lemma H / Corollary P' projected on Good', display used unconditionally | 5.5 step 1: Pr[not Good'], Pr[B_salt] and Pr[B_treeown+] charged; the bound at Q = 1 becomes about 2^-161 / 2^-137 (proof costs), at 2^128 ≈ 2^-30 / 2^-22; max log2(Pr/Q) -158.0 / -137.0, met. G4. |
| RC: sorted branches, 2 m N_beta candidates per input | 5.5 step 2 and 5.6 item 2: both orders counted; 2^27.46 < N_A, eps_S'^BB unchanged. G2. |
| RC: adaptive repeated scans | 5.5 step 3: the real scan against Scan_I (issued pairs only, RC4 on both sides) up to the first Spoof; the root's issued set is final at its first restore, other roots keep creating. |
| RC: qualify (shared programs, gap-limited scans, reorganised funding) | 5.5, "Qualifications". |
| BB item 4: per-label Lemma D insufficient (search domain depends on beta*; pre-issuance branch masks depend on leaf values) | 5.6 item 4: **Lemma DP**, pool of N_beta slots per label with a distinguished slot fixed at setup, permutation invariance of the pre-issuance transcript and adversary state, issuance by a uniform bijection, never-issued labels specified, D and T fixed at setup, aliases in the tree step, halt at the first Spoof, a distinguished leaf and root per potential label within N_T' (premise TB). The proof goes through in draft; G3 checks it exactly on a toy and shows revision 5's construction failing. |
| BB: if the repair failed | Honest fallback (every potential leaf and root a target): -130.54 (I, met) / -122.54 (II, not met). The honest-call cross-check is withdrawn. G5. |
| BB: display should bound (BAD_rest or Spoof) and not Fork, or include the fallback term | 5.6: both forms displayed. |
| Rounding: "≈" for the high-Q Spoof values; -182.081841 / -166.081841 and -204.081136 / -188.081136 rounded the wrong way | 5.5 and 5.6: "≈ 2^-30 / 2^-22" (the bound exceeds them by a factor 1 + 2^-95.27); 2^-182.08 / 2^-166.08 and 2^-204.08 / 2^-188.08. G4, G6. |
| Figures | Lemma BB at Q = 2^128: 2^-24.527598 / 2^-16.530308; composed 2^-23.972237 / 2^-15.974472; at Q = 1 about 2^-161.0 / 2^-137.0; max log2(B/Q) -151.972 / -137.000. Unchanged digits; the per-query criterion holds for these terms at both budgets. G5. |

**Owed in `PROOF-E2.md` (another author), done in its revision 12** (check 8 finding 6 noted that this paragraph and
the end of 5.6 had become stale): its section 3 (before Lemma K) and section 7 quote revision 5's Spoof
figure (2^-222.54 / 2^-214.54 at Q = 1), now withdrawn as an unconditional bound; its sections 11 and 12 and its
check-7B table describe item 4 as "Lemma D per label", replaced by Lemma DP.

**Still open after revision 6.** Lemma DP and the charged Theorem RC have been checked by no one; budget II's verdict
rests on Lemma DP. The premise TB is a budget rule, not enforced by a protocol check. Liveness after a restore, the
recovery window, NV(W) and A_dev are as in revision 5. End to end remains NO-GO: the ledger events (Fork, AV, CB,
SHA256d content binding) are excluded, not bounded, and the Theorem F corrections of round 11 are not made here.

**Reruns.** `proof_e2_e2e5.py` prints its saved output. Two older text checks now fail by design: `proof_e2_r11.py`'s
last check looks for the QROM note's revision-9 header, and `proof_e2_r11b.py`'s C6 looks for "C_lambda" (revision 5's
Lemma D per label, withdrawn) and for "`PROOF-E2-E2E.md` (revision 5)" in the QROM note (now revision 6). Their saved
outputs are kept as the record and not overwritten.

## 15. Revision 6, second part (external review round 11: Theorem F, ledger, Lemma W)

Made together with `PROOF-E2.md` revision 12, after section 14's recovery pass; sections 5 and 14 are not touched.
Round 11's verdicts on this note's other items: Theorem F **GO after local corrections** (game order, freshness;
2^-59.46 and convexity stand); Lemma W step 5 **correct**, with an optional v2 wording; ledger: the theorem bounds
Pr[BAD and not Fork]; end to end **NO-GO**. Every figure below is from `proof_e2_r12.out`; a second run of
`python3 -I proof_e2_r12.py` prints the same bytes. Nothing in this section has been checked by anyone.

| Round-11 item | Revision 6, second part |
|---|---|
| Theorem F: the lines applying Lemma H and then the E_aux equality extend that equality too far (adaptive digest programming on the unmasked side; an earlier quantum query may have support on the future digest point) | 4.7 "Order of the games", step 1 and step 2 (b): Lemma H is applied first, in E_ideal, with nothing programmed; the setup programming of owner points is an identity of setup laws; the digest is programmed only in the fully masked game, where the oracle circuit does not read H on an unsigned prefix set, by lazy sampling. H2 shows the order matters: total variation 1/2 unmasked, 0 masked, on a one-qubit toy. |
| Theorem F: make the hidden-coordinate mass factorization explicit | 4.7 step 3: the merged table U (R on owner points and prefix sets, H_0 elsewhere) is uniform and independent of every coordinate; the oracle differs from U only at exposed owner points and signed prefixes (exposure identifies the changed answers; the signing-prefix switch to V_o with x_o its one programmed exception); hence Lemma F-L and mu_k <= 2^-320 under W10-F3. H3 checks both parts on exact toys. |
| Theorem F, Lemma S': withdraw the signing point before its prefix opens; unused tweaks get empty target sets; marked-search form | 4.7 step 4: target sets fixed at setup, one-element at owner tweaks and empty elsewhere (P no owner seed, o >= 4, k >= 83, j >= 15, other node tweaks); each point marked independently with probability at most 2^-320; signing step ordered as withdraw x_o, evaluate it, open Pre_o \ {x_o}. Constant 8 (Q + V_F + 1)^2 2^-320 unchanged. |
| Theorem F: freshness; "unauthorized when accepted" | 4.7 "Freshness, stated exactly": Signed(leaf, t), fresh for the leaf at t, accepted at t_a; Forge^end (never signed during the run, revision 5's event) and Forge^acc (fresh at its own acceptance; the run stops at the first such acceptance, terminal verification on that history). Forge^end implies Forge^acc; both bounded by B_F(Q + V_F). H4. |
| Theorem F figures | 2^-59.456893 at Q = 2^128 (both budgets), 2^-185 (I) / 2^-169 (II) at Q = 1, max log2(B_F/Q) -185.0 / -169.0, convex. H1. |
| Ledger: the theorem bounds Pr[BAD and not Fork] | 6.1 rewritten: revision 5's sentence that read as Pr[BAD \| not Fork] withdrawn; division by Pr[not Fork] needed unless ledger agreement holds on every execution; an unconditional Pr[BAD] needs bounds on common prefix, eclipse, AV, CB (with the SHA256d crossover of 6.4) and validity verdicts available before the record-search opening; 6.2's list gains eps_av. |
| Lemma W step 5 | correct; unchanged. |
| Lemma W optional v2: mult is an upper bound on the expected largest multiplicity; tweaks independent of the entropy-input vector, or keep v1's allowance | 3.1 (display and "v2 wording"), 3.2 steps 0 and 5, K5. H7: the inequality on exact toys; a tweak taken from the entropy breaks the product (1/4 against 1/8); with v1's allowance the v2 rows keep 2^-24.125560 / 2^-16.126493. |
| Reorganisations at both window edges | specified in `PROOF-E2.md` 1.8 (the reviewer's rule); H5 and H6 check it on a toy ledger. |

**What did not change.** No parameter and no displayed figure: Theorem F's bound, the composed 2^-23.972237 (I) /
2^-15.974472 (II) at Q = 2^128, the v1 and v2 rows of 3.3. **Still open:** an external and a human check of revision 6
(both parts); a bound on any of the excluded ledger events; the published reductions behind Lemma S' and Lemma W's
source theorem, which we could not read. End to end remains **NO-GO**.

**Reruns.** `proof_e2_e2e6.py` was rerun after these edits and prints its saved output byte for byte (its text check G7
reads only strings this part does not touch).

## 16. Revision 6, third part (eighth internal check, `PROOF-E2-CHECK8.md`)

The eighth internal check examined both parts of revision 6 with `PROOF-E2.md` revision 12 and `PROOF-E2-QROM.md`
revision 10: **no break**; Theorem RC and Lemma DP held against every attack it tried (permutation invariance with
adaptive queries, aliases, labels never issued, repeated restores, several roots), and every figure reproduced from an
independent script. It found three gaps, one error, two unclear points and two nits, none moving a figure of the
adopted design. This third part answers each one, in the three notes; the revision numbers stay 12 / 10 / 6. Figures
from `proof_e2_r12b.out` (5 of 5 checks; a second `python3 -I -B` run prints the same bytes). **Nothing in this
section has been checked by anyone, and no human has reviewed any of the notes.**

| Check-8 finding | Answer (status) |
|---|---|
| 1 (gap). Lemma H applied "in the pool run", which has no unmasked counterpart; the round-11 ordering defect in a second place | 5.5 step 2, 5.6 "Order of the hybrids" and Lemma DP's statement, `PROOF-E2-QROM.md` 9.7: Lemma H is applied between Aux' and the masked run M with real leaf values, whose hidden branch set {sort(H(c(lambda, beta)), B_lambda) : beta not created by t} is a function of H at the candidate leaf inputs (part of omega, written by no call) and the creation record, so H1 to H3 hold; Lemma DP only evaluates the right-hand side (mass, Spoof, term (d)). P4: on an exact toy the hidden set at every call, the membership of every query point and the transcript have one joint law in M and in the pool run (201 policies); a mask by birth breaks it. **Proved in draft**; no figure moves. |
| 2 (gap). The tree step omits a hidden pool branch input as the validator's branch input; Lemma DP (c) wrong when an unheld slot repeats slot 1 | 5.6 item 4 and QROM 9.7 step 1: the case is named, a classical call in the hidden set, event (a), charged through Q eps_S'^BB. Lemma DP (c) now says the branch input over slot 1 stays masked when an unheld slot has its value; that is Coinc', inside B_treeown+, and both runs apply the same rule (P4: it occurs only on a leaf collision). **Proved in draft**; no figure moves. |
| 3 (gap). D2 rests on an unwritten policy rule: nothing stops the active device from scanning, then creating | New rule **RC3'** (5.4): a device that evaluates a candidate leaf input of a root other than at that pair's creation (scan, backup test, dry run, test vector from a real root) never creates under that root again; any scan counts as a restore; backup tests use a test root. Cited in Lemma DP (a), Lemma BB, Theorem RC and its step 3 ("final at its first scan"). **Specification**; without it Lemma DP's premise is not established for labels created after a scan. |
| 4 (error). The 3.3 row "Spoof added outside the square root" called valid, with max -137.000; `PROOF-E2.md` section 12 lists the route as proved in draft | 3.3: both Lemma-BCP rows are marked "not used, **not established for RC0**", figures in parentheses; with the charged Spoof bound their 2^128 digits do not move and their budget-II maximum is **-135.999999998** (P2), still below -128. 5.6 "Alternatives not used" says the same. `PROOF-E2.md` section 12 row restated (its revision 12, second part). |
| 5 (nit). "2^-161.00", "-137.000" at Q = 1 sit below the exact bounds | Section 1 states the rounding convention; current claims in 0, 3.3, 5.5, 5.6 and 7 now read "≈ -137.0" and "≈ 2^-161.0 / ≈ 2^-137.0", with the exact values 2^-160.999999178 / 2^-136.999999997 (composed) given in 3.3. P1 lists every exact value. Historic rows of sections 9 to 15 are kept as written. |
| 6 (nit). Stale text: 5.6 says the main note still quotes the old Spoof figure; 14 "Owed in `PROOF-E2.md`"; the verdict of 7 credits "Lemma D per label"; section 1 cites QROM revision 9's 9.7; QROM 9.7's truncated sentence | All corrected: 5.6's last paragraph, 14's paragraph marked done, 7's verdict says the per-label answer was withdrawn and replaced by Lemma DP, section 1 cites `PROOF-E2.md` revision 12 and `PROOF-E2-QROM.md` revision 10, the QROM sentence completed. |
| 7 (unclear). The classical composition predates birth binding and the restore scan | 3.3 and 7: revision 4's classical total 2^-137.0 is labelled as such. For RC0 with a scan, (a) the quantum composed bound bounds classical adversaries too (**proved in draft**: 2^-23.972237 / 2^-15.974472 at q = 2^128, met); (b) a conservative classical re-count (every potential leaf and root a target, J with N_beta, Spoof's union) gives **2^-133.54 (I) / 2^-125.54 (II)** at q = 2^128, max log2(B/q) ≈ -161.0 / ≈ -137.0, met (P3; **sketch**, not written out); the classical form of Lemma DP is **open**. |
| 8 (unclear). Theorem RC (ii) samples never-held branch values "at the end" while the halting rule reads Spoof at each scan | 5.5 step 4: Spoof is evaluated in the unhalted run G_I, whose scans never read those values, and transferred because G_I and the halted run agree up to the first Spoof. **Proved in draft** (one sentence added). |

**What did not change.** No parameter and no figure of the adopted design: Theorem RC ≈ 2^-30 / 2^-22 at 2^128 and
about 2^-161 / 2^-137 at Q = 1; Lemma BB 2^-24.527598 / 2^-16.530308; composed 2^-23.972237 / 2^-15.974472 (max
-151.972 / ≈ -137.0); Theorem F 2^-59.456893; the honest fallback without Lemma DP -130.54 (met) / -122.54 (not met).

**Verdicts after this part** (statuses of these notes; the external verdicts are round 11's, given on revision 5):

| Claim | Status | Q = 2^128 (I / II) | Q = 1 (I / II) | max log2(B/Q) (I / II) |
|---|---|---|---|---|
| Main delayed-path theorem, Theorem 1-Q' single chain, D40 (`PROOF-E2-QROM.md`) | proved in draft; round 11: conditional GO | 2^-24.529242 / 2^-16.530315 | ≈ 2^-161.0 / ≈ 2^-137.0 | -152.529 / ≈ -137.0 |
| Theorem F (4.7) | proved in draft; round 11: GO after local corrections, made in revision 6 (second part); unchecked since | 2^-59.456893 / 2^-59.456893 | 2^-185 / 2^-169 | -185.0 / -169.0 |
| Recovery: Theorem RC (i) provenance | proved in draft; round 11: GO | (deterministic, off Spoof) | | |
| Recovery: Theorem RC (ii) Spoof, Lemma BB with Lemma DP | proved in draft; round 11's hold answered in revision 6; check 8: no break; third part unchecked | Spoof ≈ 2^-30 / ≈ 2^-22; BB 2^-24.527598 / 2^-16.530308 | about 2^-161 / about 2^-137 | Spoof -158.0 / ≈ -137.0; BB -152.528 / ≈ -137.0 |
| Composed hash components (Lemma W, delta_R, Theorem F, Spoof) | proved in draft, criterion met | 2^-23.972237 / 2^-15.974472 | ≈ 2^-161.0 / ≈ 2^-137.0 | -151.972 / ≈ -137.0 |
| End to end, 128 bits | **NO-GO** (round 11); not established | | | |

**Open, in priority order.** (1) An external and a human check of revision 6, all three parts, above all Lemma DP and
the order of the hybrids (budget II rests on Lemma DP). (2) The ledger: bounds on common prefix, eclipse, AV, CB,
SHA256d content binding and the timing of validity verdicts, needed for any statement beyond Pr[BAD and not Fork];
this is what keeps end to end at NO-GO. (3) Wallet and fallback assurance: A_ent on real devices, A_dev (one active
signer per root, no rollback), durable one-time-key consumption before signature release, NIST SP 800-208, RC3' and
TB as implemented rules. (4) Recovery availability and liveness after a restore (the window of 5.4; NV(W)). (5) The
classical form of Lemma DP (only tightens the classical row). (6) D40 and 0xC8 consensus semantics, an implementation,
independent test vectors with reorganisations at both window edges; the published reductions we could not read.

**Public status (unchanged in substance):** "E2 has a conditional quantum proof draft for its 40-byte delayed spending
path. The stateful fallback and wallet-recovery proofs remain under review, and end-to-end 128-bit security has yet to
be established."

**Reruns.** After the edits, every `proof_e2_*.py` (29 scripts) was rerun with `python3 -I -B` and compared byte for
byte with its saved output, which is kept as the record and not overwritten. 23 reproduce exactly, among them
`proof_e2_e2e6.py`, `proof_e2_r12.py`, `proof_e2_e2e5.py`, `proof_e2_qrom3.py` and `proof_e2_sim.py`; `proof_e2_r12b.py`
reproduces its new output on a second run. `proof_e2_lemmas.py` has no saved output (it runs, exit 0). Five differ,
all in text checks or line counts, none in a figure: `proof_e2_check8.py` K9 now prints "absent" for the eight stale
passages it listed (its check passes either way; this is the intended effect of this part); `proof_e2_r11.py` (last
check: the revision-11 / revision-9 headers) and `proof_e2_r11b.py` C6 ("C_lambda", "`PROOF-E2-E2E.md` (revision 5)")
fail by design, as section 14 already recorded; `proof_e2_check6.py` (its last check looks for six passages fixed in
revision 4, already failing before this part) and `proof_e2_r6.py` (it prints the notes' line counts, 2,601 and 1,389
lines now against 1,626 and 906 when saved) differ for the same kind of reason.

## 17. Revision 7 (external review round 12, recovery items)

External review round 12 examined `PROOF-E2.md` revision 12, `PROOF-E2-QROM.md` revision
10 and this note's revision 6. Its verdicts: main theorem **conditional GO**; Theorem F **GO** for Forge^end and
Forge^acc; wallet recovery **GO for provenance** and **quantitative GO after the specified proof corrections**; end to
end **NO-GO**. Revision 7 makes the recovery corrections exactly as specified, in 5.5 and 5.6 here and in
`PROOF-E2-QROM.md` revision 11, section 9.7. Revision 6 is kept as `PROOF-E2-E2E-r6.md`. Figures from
`proof_e2_e2e7.out` (6 of 6 checks; a second `python3 -I` run prints the same bytes). **Nothing in this section has
been checked by anyone, and no human has reviewed any of the notes.**

| Round-12 item | Answer (status) |
|---|---|
| Gap: after an issuance, unissued slot values treated as independent of the adversary's registers; false on a pool collision (s_2 = s_1 keeps the issued input masked; an answer other than p reveals it), also across labels; not B_treeown+ in E is not in the masses | 5.5 "What revision 6 got wrong" and step 2: Lemma H projected on **Gamma = Good' and not B_salt and not B_treeown+** for every call's mass, the classical hidden-call event included. H1 (c) runs the collision on two exact toys. **Proved in draft.** |
| Mass calculation through an unhalted issued-only reference run with two independent branch tables C, D; coupling C = R, D = H on setup-fixed pool branch inputs, C = H, D = R elsewhere; the swap preserves the joint law, F3 subtree pool partition included | 5.5 step 2, "The reference run Ref", "Coupling" (the pool partition is a function of the Leaf40 domain and setup data, independent of H and R on Branch40, D5). H1 (a): the swap is a bijection of table pairs for every subtree value and leaf vector. **Proved in draft.** |
| On Gamma, reference and M agree up to the first Spoof; in Ref an unheld slot never determines an answer or scan output | 5.5 step 2, "Agreement on Gamma" and "In Ref no unheld slot determines an answer or a scan output". H1 (b) pointwise on both toys; H1 (d). **Proved in draft.** |
| Bound surviving good mass by the reference mass; keep the salt restriction; branch component <= 2 m N_beta / 2^n; chain and key through Corollary P' with Good' normalization; N_A / 2^n without claiming i.i.d. slots after conditioning | 5.5 step 2, "The masses"; 5.6 item 2. mu_k^Gamma <= eps_S'^BB = N_A 2^-n, unchanged. H1 (e) on both toys, and the non-uniform conditional law after Gamma. **Proved in draft.** |
| Spoof term through the reference run | 5.5 step 4: Pr_M[Spoof and Gamma] = Pr_Ref[Spoof and Gamma] <= Pr_Ref[Spoof and not Coinc'] <= N_X N_A N_beta 2^-n. H1 (f): the per-program, per-pair equality exact on both toys. **Proved in draft.** |
| Charge the tree exception once outside the hybrid: r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2 | 5.6 "The tree exception, charged once outside the hybrid": the printed expression is a conservative upper bound; the two forms agree to 9 decimals (H2). No scan value counted as a target. **Proved in draft.** |
| Amend the extraction (revision 6, 5.6 item 4): a leaf call at an uncreated candidate of another label receives R, event (a) | 5.6 item 4, tree step; `PROOF-E2-QROM.md` 9.7. A created pair's candidate leaf input of another label and a subtree leaf input stay B_treeown+ (excluded on Gamma). **Proved in draft.** |
| RC edit (a): Spoof = "there exists a scanned view containing such a program" | 5.5 Notation. |
| RC edit (b): Scan_I at time t over I_root and R_t (the range actually examined: height, hints, gap limits), identical RC4 tests, N_X cap in the comparison run; delete the unqualified "never withdrawn" | 5.5 Notation and step 3; the "Repeated restores" paragraph now says when a binding persists and when RC4 can later decline it (only on B_treeown+). |
| RC edit (c): W9/W10, population and F3 subtree premises for RC (ii); charge or absorb delta_R | 5.5 "Premises of (ii)". delta_R absorbed: C(N_A, 3) (1 + 2^-63)^2 2^-256 + N_T'^2 2^-257 <= N_A^3 2^-257 at N_T' = 16 N_A for every N_A >= 2^32, ratio at most 0.33333339 (H3; revision 8: false at budget I, where it is 0.333333392705147; the ratio is less than 0.33333340, section 20). 3.3 still charges delta_R separately as well. |
| TB must be a cap on the experiment (N_T' = 16 N_A: at most 14 N_A candidate subtree evaluations in total plus two reserved values per label) | 5.6 item 4, "Budget cap TB": enforced at setup (W9 runs there in fixed order); a loop that would exceed the total stops and later labels are never created (liveness, not security). H5. **Specification** of the experiment. |
| Figures | Recomputed (H4), every digit equal to round 12's: charged RC 2^-160.999999350 / 2^-136.999999997 at Q = 1, ≈ 2^-30 / ≈ 2^-22 at 2^128 (above by a factor 1 + 2^-95.27), max log2(Pr/Q) -158.0 / -136.999999997; Lemma BB 2^-160.999999350 / 2^-136.999999997 and 2^-24.527598014 / 2^-16.530308199; composed 2^-160.999999178 / 2^-136.999999997 and 2^-23.972236621 / 2^-15.974472112, max log2(B/Q) -151.972237 (I, at 2^128) and -136.999999997 (II, at Q = 1), log2(B/Q) at 2^128 at budget II -143.974472; Theorem F 2^-185 / 2^-169 and 2^-59.456893394. **Criterion met** at both budgets, with the corrected mass proof and the TB cap. |

**Not answered here.** Round 12's items for Theorem F's composition wording (`PROOF-E2.md` section 2.4), the reorganisation rule R3,
and the ledger details (Fork inside the listed ledger failures, timely availability of the validity verdict) concern
`PROOF-E2.md` and section 6; they are not part of this revision. End to end stays **NO-GO**: the ledger events and the
operational assumptions (A_ent, A_dev, NV(W), durable one-time-key consumption) are not bounded, recovery liveness is
open, and D40 and 0xC8 have no consensus specification or implementation.

**Status after this revision.** The quantitative recovery theorem (Theorem RC (ii)) and Lemma BB are **proved in draft
with the round-12 correction made**; that correction has not been checked by anyone. Until it is, the public status
line of section 7 (round 12's wording, "the wallet-recovery proof needs one further correction") stands.

## 18. Revision 7, second part (edits made with `PROOF-E2.md` revision 13)

The items of external review round 12 that section 17 left to `PROOF-E2.md` are answered in that note's revision 13
(its section 14.12). They touch four places of this note, outside 5.5 and 5.6; the revision number stays 7. Figures
and toys in `proof_e2_r13.out` (8 of 8 checks; a second `python3 -I` run prints the same bytes). **Nothing in this
section has been checked by anyone, and no human has reviewed any of the notes.**

| Round-12 item | Where (status) |
|---|---|
| Theorem F: Q a deterministic cap before stopping plus at most 1,237 terminal calls; Signed(leaf, t) monotone; the first fresh acceptance a classical stopping time; F proves freshness of an intent, not distinct signature bytes | 4.7, "Q, monotonicity and the stopping time" (statement made explicit; figures unchanged, 2^-185 / 2^-169 at Q = 1 and 2^-59.456893394 at 2^128, R4; the monotonicity and the stopping-time property checked on event toys, R3 and R4) |
| Ledger: the union bound needs Fork contained in the listed ledger failures; timely availability of the validity verdict a separate premise; a uniform CP(min M_T) suffices and can be stronger | 6.1, last paragraph (revision 6's reverse wording replaced); `PROOF-E2.md` 2.2 (premises TV and AVT; R2). Charging TV as an event, with a classical stop at the first failing release, is **open** |
| Recovery scope: the spend window is a necessary age condition; RC8's half window only for coins meeting the age invariant at the loss; late deposits and reorganised sweeps can violate it | 5.4 (RC8 and "Recovery window"), 5.8, section 7's table (R5). The header of this note still says that RC8 "bounds the exposure"; read it with this qualification |
| Reorganisation rule R3 and the definition behind BAD(iii) | `PROOF-E2.md` 1.8 and 2.4 only (R1, R3) |

End to end stays **NO-GO**: ledger events and operational assumptions are not bounded, and recovery liveness is open.

## 19. Revision 7, third part (ninth internal check, `PROOF-E2-CHECK9.md`)

The ninth internal check examined `PROOF-E2.md` revision 13, `PROOF-E2-QROM.md` revision 11 and this note's revision 7
(both parts) against external review round 12. Its verdict: no break and no wrong figure; the projected mass argument
(5.5 step 2 with 5.6, and `PROOF-E2-QROM.md` 9.7) correct and complete up to its findings 1 and 3; the coupling's
joint law, the agreement of M and Ref, the projected masses, the Spoof union and the tree exception checked on exact
toys; every recovery digit reproduced by an independent script. Its findings are answered here, in the second part of
`PROOF-E2-QROM.md` revision 11 (section 25 there) and in the second part of `PROOF-E2.md` revision 13 (section 14.13
there); the revision number stays 7. Figures and toys in `proof_e2_r13b.out` (6 of 6 checks; a second
`python3 -I -B` run prints the same bytes). **Nothing in this section has been checked by anyone, and no human has
reviewed any of the notes.**

| Check-9 finding | Answer (status) |
|---|---|
| 1 (gap). TB is a population-wide cap that exists only in E_ideal; real wallets cannot apply it, Lemma W relates a real wallet only to E_ideal with the same program, and RC3's determinism fails inside E_ideal once the cap can fire; "it costs liveness, not security" is wrong as a reduction step | 5.6 item 4, "TB is charged, not called a liveness loss": the capped experiment is named E_ideal^TB, and the uncapped E_ideal (the one Lemma W uses) differs from it only on the setup event TB_fire; **eps_TB = Pr[TB_fire and R] <= C(14 N_A, 13 N_A) p^(13 N_A) <= 2^(-1242.803 N_A) (I) and 2^(-1138.803 N_A) (II)**, the part outside R paid by the salt term and by 3.3's delta_R (revision 8, round 13: the second inequality was false, the union gives -1242.8027 per N_A, and delta_R was applied to the uncapped run; replaced by the prefix event and the sharper bound 2^(-1243.252 N_A) / 2^(-1139.252 N_A), section 20). Charged in Theorem RC (ii)'s premises (5.5), Lemma BB's statement (5.6) and 3.3. RC3 (5.4) says that its determinism holds for the wallet program and the uncapped E_ideal. The per-root wallet rule (check 9's repair (b)) is described and not adopted (it would change W9, which `PROOF-E2.md` owns). T1 (counting bound against the exact probability on six small populations), T2 (no digit moves). **Proved in draft.** |
| 2 (error). The main note credits this note's revision 6 with the quantitative recovery bound (four places) and one row cites revision 5 | `PROOF-E2.md` revision 13, second part (its section 14.13). Nothing to change here. |
| 3 (unclear). Step 4's union over N_X programs is taken in the unhalted Ref, while the cap was justified only for the comparison run | 5.5 Notation: N_X is a rule of every run, a restriction on the adversary and the ledger that holds whatever the oracle answers, so it holds in Ref; step 4 cites it. The alternative (a union over the programs read up to the first Spoof) is noted. T5 shows on a toy that without such a rule an unhalted run can exceed the union bound. **Specification** of the model, as in section 1. |
| 4 (nit). "Uniform without conditioning on Gamma" needs Good' | 5.5 step 2: "for V in Good'", with the reason (equal candidate leaf inputs, off Good', make an "unheld" slot a read one); `PROOF-E2-QROM.md` 9.7 likewise. T4. |
| 5 (nit). "Coinc' implies B_treeown+" is false when two pairs have the same candidate leaf input | 5.5 step 2 ("Agreement on Gamma") and step 4, 5.6 item 4 (Lemma DP (c), "Owner collisions"): Coinc' is contained in B_treeown+ or not Good'; Gamma excludes both. T3 enumerates a toy (46,656 configurations) where every Coinc' outcome is in B_treeown+ or outside Good', and some is outside Good' with no owner collision. |
| 6 (nit). What H1 (a) and H1 (f) of `proof_e2_e2e7.py` can detect | 5.5 step 2 ("Coupling"): D5 carries the law; H1 (a) cannot detect a partition that reads Branch40 values, which check 9's K2 does; "swap nowhere" and "swap everywhere" preserve the law and are caught only by agreement (K3). Step 4: H1 (f)'s printed policy has Spoof probability 0 on Gamma, and the Spoof step is tested non-degenerately by K3. `proof_e2_e2e7.py` is kept unchanged as the record of revision 7. |
| 7 (nit). Header bullet (d) says RC8 "bounds the exposure"; section 7 cites only round 11's NO-GO | Header bullet (d) qualified (RC8 only for coins meeting its age invariant at the loss); section 7's verdict cites rounds 11 and 12. |

**What the check held, kept as is:** the projected mass argument and its domain split; the coupling's joint law under D5;
the pointwise agreement of M and Ref off Coinc' (stronger than on Gamma); the tree exception and its direction; the
extraction amendment; the absorption of delta_R; every figure (RC 2^-160.999999350 / 2^-136.999999997 at Q = 1 and
≈ 2^-30 / ≈ 2^-22 at 2^128; Lemma BB 2^-24.527598014 / 2^-16.530308199; composed 2^-23.972236621 / 2^-15.974472112,
max log2(B/Q) -151.972237 and -136.999999997, -143.974472 at 2^128 for budget II; Theorem F 2^-185 / 2^-169 and
2^-59.456893394), each recomputed in T2 with eps_TB added and unchanged.

**Status after this part.** Theorem RC (ii) and Lemma BB: **proved in draft**, with round 12's correction made, checked
once internally (check 9), and with check 9's points answered here, unchecked. End to end stays **NO-GO**: the ledger
events and the operational assumptions (A_ent, A_dev, NV(W), durable one-time-key consumption) are not bounded,
recovery liveness is open, and D40 and 0xC8 have no consensus specification or implementation. The public status line
of section 7 stands until an external check of revision 7.

**Reruns.** After the edits, every `proof_e2_*.py` (33 scripts, `proof_e2_r13b.py` included) was rerun with
`python3 -I -B` and compared byte for byte with its saved output, which is kept as the record and not overwritten; a
run before the edits gave the baseline. 26 reproduce exactly, among them `proof_e2_e2e7.py`, `proof_e2_r13.py`,
`proof_e2_r12b.py`, `proof_e2_e2e6.py`, `proof_e2_e2e5.py` and `proof_e2_qrom3.py`; `proof_e2_r13b.py` reproduces its
new output on a second run. `proof_e2_lemmas.py` has no saved output (it runs, 11 of 11, exit 0). Six differ, all in
text checks or line counts, none in a figure: `proof_e2_check9.py` K6 no longer finds the stale citations of the main
note and finds TB charged, so it reports 5 of 6 by design (that check passes only while its findings are present; K1
to K5, every figure and toy, print their saved lines); `proof_e2_r6.py` prints the notes' line counts, which grew;
`proof_e2_check6.py`, `proof_e2_check8.py`, `proof_e2_r11.py` and `proof_e2_r11b.py` differ from their saved outputs
exactly as they did before these edits (section 16), for passages fixed in earlier revisions.

## 20. Revision 8 (external review round 13, recovery and TB items)

External review round 13 examined `PROOF-E2.md` revision 13, `PROOF-E2-QROM.md` revision 11 and this
note's revision 7 (all three parts). Its verdicts: main theorem **conditional GO** under pre-opening transcript
determination of body* and the other model premises (premise TV as quantified does not establish that property);
Theorem F **GO** for both freshness games; wallet recovery **GO for RC(i)** and **quantitative GO for RC(ii) and the
recovery part of Lemma BB with local edits**, the endpoint figures surviving and recovery liveness open; end to end
**NO-GO** for an unconditional 128-bit claim (ledger, Bitcoin binding, device). Revision 8 makes the local edits that
concern this note, in 3.3, 5.4, 5.5, 5.6, 5.8, 6.4 and section 7, and `PROOF-E2-QROM.md` revision 12 makes those that
concern its 9.7. Revision 7 is kept as `PROOF-E2-E2E-r7.md`. Figures from `proof_e2_e2e8.out` (7 of 7 checks; a second
`python3 -I -B` run prints the same bytes). **Nothing in this section has been checked by anyone, and no human has
reviewed any of the notes.**

| Round-13 item | Answer (status) |
|---|---|
| TB prefix event: A = N_A, K = 14 A, stop at setup completion or the K-th candidate evaluation; a repeated public seed in the prefix <= C(K, 2) 2^-256 <= delta_R; candidates couple to fresh salts until a repeat; whether evaluation K + 1 is needed is decided by the prefix. Revision 7 applied a bounded-count birthday allowance to R over the uncapped run | 5.6 item 4, "The prefix event" and "The coupling to fresh salts": TB_fire and Rep_K are prefix events; Pr_{E_ideal}[E] <= Pr_{E_ideal^TB}[E or Rep_K] + eps_TB with eps_TB = Pr[TB_fire and not Rep_K]; Pr[Rep_K] <= C(K, 2) 2^-256 = 2^-185.39 (I) / 2^-169.39 (II) <= delta_R; the allowance over the uncapped run is removed. X1: on five exact toys Pr[Rep_K] <= C(K, 2) / SP, Pr[TB_fire and not Rep_K] is the same in the real and the fresh-salt run, Pr[TB_fire] <= Pr[Rep_K] + Pr_fresh[TB_fire]; a toy where the uncapped run repeats a seed with probability >= 0.0355 against C(K, 2) / SP = 0.0273. **Proved in draft.** |
| The second inequality of 5.6 (to 2^(-1242.803 A) / 2^(-1138.803 A)) is false: A^-1 log2[C(14A, 13A) p^(13A)] = -1242.8027 / -1138.8027. Print 1242.8 / 1138.8, or prove the sharper bound p^(13A) [x^(13A)] (1 + x/2)^(A/2) (1 + x)^(27A/2) at x = 13 | 5.6 item 4, "The successive conditional discard bounds": proved. In the first A/2 evaluations at most A/2 - 1 salts are accepted, so the conditional discard probability is at most p/2 there and p after; successive conditioning gives the product bound for a fixed set of positions, the union gives the elementary symmetric sum, and the coefficient is at most the polynomial at x = 13 over 13^(13A). Exact closed form for every even A: **eps_TB <= 2^(c A)** with c = -1243.252979590 (I) and -1139.252979590 (II) (100 digits; X2), printed **2^(-1243.252 N_A) / 2^(-1139.252 N_A)** (rounded toward zero), which implies 2^(-1242.803 N_A) / 2^(-1138.803 N_A). The old union's exponent, -1242.802747427 per A (entropy form), is above -1242.803, confirming the reviewer. X2 also checks exact <= new union <= old union on six small populations and the x = 13 form against the exact coefficient for A = 2 to 128. **Proved in draft.** The optional per-root rule's liveness figure becomes 2^-185.39 (I) / 2^-169.39 (II) once repeated seeds are counted (X3). |
| eps_TB explicit in the uncapped RC(ii) display and inside the ideal-probability square root in 3.3 before Lemma W; the 5.5 display labelled the capped formula E_ideal | 5.5 Theorem RC (ii): the capped display is labelled E_ideal^TB, and the uncapped display adds eps_TB; 3.3: Pr_ideal[(BAD or Spoof) and not Fork] <= B_E2^BB(Q) + eps_TB + delta_R + B_F(Q + V_F), with eps_TB inside the square root of the real bound; 5.6 Lemma BB writes the uncapped form. X4: every printed digit stays (RC 2^-160.999999350 / 2^-136.999999997 at Q = 1, ≈ 2^-30 / ≈ 2^-22 at 2^128; BB 2^-24.527598014 / 2^-16.530308199; composed 2^-23.972236621 / 2^-15.974472112; max log2(B/Q) -151.972236621 (I) / -136.999999997 (II); -143.974472 at 2^128 for budget II). |
| Salt-domain weighting (5.5 relaxed to Good' alone for non-branch domains, then used m = 2): retain the good-salt restriction in every term using m; weight each domain bound by its measured query-domain probability under the reference distribution given Good'; Corollary P' gives the normalization; mu_k^Gamma <= N_A / 2^n | 5.5 step 2, "Relaxing Gamma" and "Weighting by the measured query domain": Gamma relaxed to Good' and not B_salt in every domain; a sum over admissible salt setups; weights omega_D = Pr[w in D | Good', sigma] summing to one; each domain bound holds for every measured input given Ref's state, Good' and sigma, Corollary P' supplies the Good' normalization, so mu_k^Gamma <= max_D c_D 2^-n = N_A 2^-n. `PROOF-E2-QROM.md` 9.7 likewise. **Proved in draft.** |
| DP post-issuance wording: a branch stays masked if any unheld slot has that sorted input, including a slot of another label | 5.6 item 4, Lemma DP proof (c); `PROOF-E2-QROM.md` 9.7 Lemma DP (c). Wording only: the formal rule already said so. |
| Salt-absorption ratio: "less than 0.33333340" (budget I gives 0.333333392705147) | 5.5, premises of (ii): less than 0.33333340 for every N_A >= 2^32 (at most (1 + 2^-63)^2 / 3 + 2^-24); revision 7's "at most 0.33333339" was false at budget I. X5. |
| Replace "freezes the coin for good" with "leaves no eligible epoch for this restore" where only the current restore tip is used | Header bullet (d), 5.4 "Recovery window", 5.8 and section 7's table; the same phrase in `PROOF-E2.md` (its Theorem RC scope paragraph, "frozen for good") was replaced in place, with no other change to that note. |
| Bitcoin content binding: the generic 8 (Q + 1)^2 2^16 2^-256 reaches 1 near 2^118.5 but stops certifying the per-query criterion near 2^109; needs a stronger argument or an explicit Bitcoin binding assumption | 6.4 and section 7's table: the criterion holds exactly while Q + 2 + 1/Q <= 2^128 / (8 N), up to Q* = 2^109.000000000 for N = 2^16 (2^101 for N = 2^24), and fails for every larger Q; the bound reaches one at 2^118.5 (2^114.5). The two ways to close it are stated, the second as an explicit premise. X6. **Not certified; an assumption.** |
| Figures | Recomputed (X4) and equal to round 13's: RC -160.999999350 / -136.999999997 at Q = 1, ≈ -30 / ≈ -22 at 2^128; BB -24.527598014 / -16.530308199; composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 (I, at 2^128) / -136.999999997 (II, at Q = 1); budget II at 2^128 -143.974472112 (printed -143.974472). A second charge of Rep_K outside the salt term, which revision 8 does not use, would move the Q = 1 exponents by less than 1e-7 bit (X4). **Criterion met** at both budgets for these hash bounds. |

**Not answered here.** Round 13's items for the main theorem (TV/AVT quantifier: by each relevant opening, a public
positive verdict on the selected body and public negative verdicts on all earlier published candidates under that
header; deterministic publication order; placeholders; the stopped-experiment proof) and for reorganisation rule R4
concern `PROOF-E2.md` and are not part of this revision. The public status line of section 7 now quotes round 13's
wording.

**Status after this revision.** Theorem RC (i): proved in draft, GO in round 13. Theorem RC (ii) and Lemma BB: proved in
draft with round 13's local edits made; the edits are unchecked. End to end stays **NO-GO**: the ledger events
(common-prefix failure, signer eclipse, timely availability and the body-selection premise), Bitcoin content binding
(an assumption beyond about 2^109 calls for the generic bound), the wallet and device premises (A_ent, A_dev, NV(W),
durable one-time-key consumption, an irrevocable state update before a signature is released) are not bounded,
recovery liveness is open, and D40 and 0xC8 have no consensus specification or implementation.

**Reruns.** Before the edits, every earlier `proof_e2_*.py` (33 scripts) was rerun with `python3 -I -B` on a copy of
the notes as they stood (this note's revision 7, `PROOF-E2-QROM.md` revision 11), to give a baseline; after the edits
all 33 were rerun on the revised notes and compared byte for byte with the baseline and with their saved outputs,
which are kept as the record and not overwritten. Every script exits 0. 26 reproduce their saved outputs exactly,
among them `proof_e2_e2e7.py`, `proof_e2_r13b.py`, `proof_e2_r13.py`, `proof_e2_r12b.py`, `proof_e2_e2e6.py`,
`proof_e2_e2e5.py`, `proof_e2_e2e3.py` and `proof_e2_qrom3.py`. `proof_e2_lemmas.py` has no saved output (it runs,
exit 0). Six differ from their saved outputs, none in a figure: `proof_e2_check6.py`, `proof_e2_check8.py`,
`proof_e2_check9.py`, `proof_e2_r11.py` and `proof_e2_r11b.py` print exactly their baseline output (they differed
before these edits, for the reasons section 19 gives), and `proof_e2_r6.py` prints the line count of
`PROOF-E2-QROM.md`, which grew. One text check of `proof_e2_e2e3.py` (a withdrawn phrase of revision 2) matched a
sentence of the first draft of 5.5 by coincidence; the sentence was reworded and the script again reproduces its saved
output. `proof_e2_e2e8.py` is new and reproduces its own output on a second run.

## 21. Revision 8, second part (tenth internal check, `PROOF-E2-CHECK10.md`)

The tenth internal check examined `PROOF-E2.md` revision 14, `PROOF-E2-QROM.md` revision 12 and this note's revision 8
against external review round 13. Its verdict: no break and no wrong figure; the TB prefix argument, the sharper
discard bound (exact per-A exponents -1243.252979590 (I) and -1139.252979590 (II)), the placement of eps_TB, the
salt restriction and premise TD correct; every composed figure reproduced by an independent script. Its findings are
answered here, in the second part of `PROOF-E2-QROM.md` revision 12 (section 27 there) and in the second part of
`PROOF-E2.md` revision 14 (section 14.15 there); the revision number stays 8. Figures and toys in
`proof_e2_r14b.out` (6 of 6 checks; a second `python3 -I -B` run prints the same bytes). **Nothing in this section has
been checked by anyone, and no human has reviewed any of the notes.**

| Check-10 finding | Answer (status) |
|---|---|
| 1 (error). Revision 8 never mentions premise TD, yet Lemma BB, 3.3 and the composed figures are re-counts of Theorem 1-Q', which `PROOF-E2.md` revision 14 made conditional on TD | 3.3 (opening paragraph), 5.6 (Lemma BB's statement; Theorem RC does not use the premise), 5.7, 6.1 (the quoted claim and the paragraph on verdict timing, which still cited revision 13's TV) and section 7 (the Theorem 1-Q' row, the composed-bound row, the verdict and the status line's assumptions) now say "conditional on premise TD of `PROOF-E2.md` 2.2, or on TV with CB", the second premise being proved sufficient in draft in that note's second part (finding 4). E6. |
| 5 (gap, justification). 3.4 item 2 and 3.3's parenthetical still apply delta_R to the uncapped run | Both now cite the prefix route: a repeat among the first K = 14 N_A evaluations is Rep_K, and a repeat after the cap would need evaluation K + 1 without Rep_K, which is TB_fire and not Rep_K; so the probability is at most C(K, 2) 2^-256 + eps_TB = 2^-185.3853 (I) / 2^-169.3853 (II) plus at most 2^-1000, below delta_R = 2^-185 / 2^-169. 3.3's "the at most N_T' candidates that the budget allows" is replaced (the budget is not a cap on real wallets). E2. No figure moves. **Proved in draft.** |
| 6 (nit). The X1 toy shows the logical gap at a cap of 2A, not at 14A | 5.6 item 4: the toy is at a cap of 2A (A = 4, K = 8; repeat probability 0.035512 against the allowance 0.027344); at K = 14 A = 56 the allowance is 1.503906 and the toy says nothing; at the real parameters revision 7's conclusion was true and only its derivation was missing. E2 computes the toy exactly (the uncapped repeat probability to six decimals) and checks the prefix route on it at K = 8 and K = 56. |
| 7 (nit). x = 13 is near-optimal, not optimal; exact per-A exponents converge to the saddle value | 5.6 item 4: x* = 13.435213074, exponent per A -1243.253711389 (I) / -1139.253711389 (II), 0.000732 bit per A below c(13); the exact per-A exponents for A = 2 to 2048 increase toward c(x*) (E3). The printed bound is unchanged and is not called a limit. |
| 8 (nit). The union counts 13A discards where TB_fire needs 13A + 1; odd A not covered | 5.6 item 4: the union over 13A positions is stated as conservative; odd A works with floor(A/2) positions of weight p/2; both budgets have even N_A. No figure. |
| 9 (nit). The weighting display in 5.5 step 2 is not literal | 5.5 step 2 and `PROOF-E2-QROM.md` 9.7: the mixed weights are written out (below); same conclusion, mu_k^Gamma <= N_A 2^-n; N_A is the largest constant at both budgets (E4: record 2^22.46, chain-top 2^26.46, branch 2^27.46, leaf 2^32 or 2^40). |
| 2, 3, 4, 10 | Owned by `PROOF-E2.md` and `PROOF-E2-QROM.md` (their sections 14.15 and 27). Finding 4's consequence for this note is the second sufficient premise, TV with CB, now named wherever TD is. |

**Figures** (E5, 100 digits, eps_TB <= 2^-1000 added; every digit as printed): RC 2^-160.999999350 / 2^-136.999999997 at
Q = 1 and 2^-30.000000000 / 2^-22.000000000 at Q = 2^128; Lemma BB 2^-24.527598014 / 2^-16.530308199; composed
2^-160.999999178 / 2^-136.999999997 at Q = 1 and 2^-23.972236621 / 2^-15.974472112 at Q = 2^128; max log2(B/Q)
-151.972236621 (I, at 2^128) and -136.999999997 (II, at Q = 1); budget II at 2^128 -143.974472112; Theorem F
2^-59.456893394 at 2^128; absorption ratio 0.333333392705147; content binding certified to 2^109.000000000 (2^101 for
N = 2^24), reaching one at 2^118.5 (2^114.5). **Criterion met** at both budgets for these hash bounds, under the
premises they state, now including TD or TV with CB.

**Status after this part.** Theorem RC (i) and (ii), Lemma BB: proved in draft, unchanged in substance; Lemma BB and
the composed bound are conditional on TD or TV with CB. End to end stays **NO-GO**: the ledger events (common-prefix
failure, signer eclipse, timely availability, and the charge of TD or TV, whose stopped-experiment proof is open),
Bitcoin content binding beyond about 2^109 calls for the generic bound, the wallet and device premises, recovery
liveness, and D40 and 0xC8 (no consensus specification or implementation) remain; no human has reviewed any of it.

**Reruns.** Before the edits every `proof_e2_*.py` (36 scripts) was rerun with `python3 -I -B` on a copy of the three
notes as they stood, to give a baseline; after the edits all 37 (`proof_e2_r14b.py` included) were rerun on the revised
notes and compared byte for byte with the baseline and with their saved outputs, which are kept as the record and not
overwritten. Every script exits 0. 28 reproduce their saved outputs exactly, among them `proof_e2_r14.py`,
`proof_e2_e2e8.py`, `proof_e2_r13b.py`, `proof_e2_e2e7.py`, `proof_e2_e2e6.py`, `proof_e2_e2e5.py` and
`proof_e2_qrom3.py`; `proof_e2_r14b.py` reproduces its new output on a second run (SHA-256 c0fec900...).
`proof_e2_lemmas.py` has no saved output (exit 0, output equal to the baseline). Eight differ from their saved outputs,
none in a figure: `proof_e2_check6.py`, `proof_e2_check8.py`, `proof_e2_check9.py`, `proof_e2_r11.py`,
`proof_e2_r11b.py` and `proof_e2_r13.py` print exactly their baseline output (they differed before these edits, for
text checks of earlier revisions); `proof_e2_r6.py` prints the line counts of `PROOF-E2.md` and `PROOF-E2-QROM.md`,
which grew; `proof_e2_check10.py` reports 7 of 8 by design, its text check C8 finding that the TD condition now
reaches E2E, the QROM statements and sections 6 and 9 of the main note (its three remaining matches are this note's
retained true sentence of 3.4 item 2, now followed by the prefix route, and quotations of replaced wording in 3.3 and
in `PROOF-E2-QROM.md` section 27); its figures and toys (C1 to C7) print their saved lines.

## 22. Revision 9 (external review round 14)

External review round 14 examined `PROOF-E2.md` revision 14, `PROOF-E2-QROM.md` revision 12 and this note's revision 8
(both parts). Its verdicts: main theorem **conditional GO** with the release-frozen P predicate carried through the
hybrids (TD and TV with CB each sufficient on real traces); Theorem F **GO** (2^-59.456893394 at Q = 2^128); wallet
recovery **GO for RC(i) and the quantitative RC(ii) bound** (common-weight proof and prefix coupling); end to end
**NO-GO** for an unconditional claim (ledger, content binding and device risks are not bounded together). The items
for the main theorem were made by `PROOF-E2.md` revision 15 and `PROOF-E2-QROM.md` revision 13, which did not edit this
note; revision 9 makes the items that concern it and carries their Fork_P form into it. Revision 8 is kept as
`PROOF-E2-E2E-r8.md`. In `PROOF-E2-QROM.md` only the 9.7 passage on the weights was changed (its section 28 still lists
that item as owed, which was true of revision 13). Figures and toys in `proof_e2_e2e9.out` (7 of 7 checks; a second
`python3 -I -B` run prints the same bytes). **Nothing in this section has been checked by anyone, and no human has
reviewed any of the notes.**

| Round-14 item | Answer (status) |
|---|---|
| Delete the "literal mixed weights" paragraph in E2E 5.5 and QROM 9.7; use omega_D = Pr_Ref[w in D \| Good', s]; Corollary P' gives c_D/(N - J + 1) and Pr[Good' \| s] <= (N - J + 1)/N, product <= c_D/N; branch c_D/N given Good'; common weights sum to one: mu_k^Gamma <= N_A/2^n. Replacing the weights by Pr[w in D \| s] is not justified for adaptive queries | 5.5 step 2, "Common weights", and `PROOF-E2-QROM.md` 9.7: the paragraph is deleted in both; one Good'-conditioned weight per domain; for the non-branch domains the conditional per-point bound c_D / (N - J + 1) times the normalization Pr[Good' \| sigma] <= (N - J + 1) / N, for the branch domain c_D / N given Good'; summed with weights that add to one, mu_k^Gamma <= max_D c_D 2^-n = N_A 2^-n. Y1 checks every step exactly on a one-call toy with five adaptive policies (the conditioned and unconditioned weights differ under four; the toy does not show the mixed form false). **Proved in draft.** |
| 3.3: call Rep_K an upper bound on the exception (a repeated seed is necessary; the fallback root must also match) | 3.3: Rep_K is an upper bound on the capped experiment's failure of premise R, which also needs equal fallback roots R_fb and can be strictly smaller; 5.5 and 5.6 item 4 say "fails only on Rep_K" and cite 3.3. Wording; no figure. |
| 5.5: use the coupling directly, Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]; conditioning on no repeat through a salt-dependent stopping length does not preserve independent salts | 5.5, premises of (ii), "Premise R": the capped and fresh-salt setups agree on not Rep_K, so B_salt and not Rep_K lies in the fresh B_salt; Pr[B_salt or Rep_K] <= Pr_fresh[B_salt] + Pr[Rep_K] <= C(N_A, 3) (1 + 2^-63)^2 2^-256 + delta_R, as before. Y2: on five exact toys Pr[B_salt and not Rep_K] is equal in the real and fresh runs and at most Pr_fresh[B_salt]; on three, where the cap can fire, Pr[B_salt \| not Rep_K] exceeds Pr_fresh[B_salt] (for example 0.458333 against 0.375000), so revision 8's conditional wording was not a valid step. **Proved in draft**; the salt term does not move. |
| Per-root liveness row: "approximately 2^-185.39 / 2^-169.39", or outward-rounded 2^-185.38 / 2^-169.38 | 5.6 item 4: both are printed (approximately 2^-185.39 / 2^-169.39, at most 2^-185.38 / 2^-169.38); the same quantity is now printed outward as 2^-185.3852 / 2^-169.3852 in 3.3, 3.4 item 2 and 5.6's Rep_K display (revision 8 printed the nearest roundings 2^-185.39 and 2^-185.3853, which lie below the value -185.385290156); the fresh-salt figures 2^-1210.8 / 2^-1098.8 were already outward (exact -1210.802747 / -1098.802747). Y3. Section 20 keeps revision 8's prints as the record. |
| 6.4: remove the earlier sentence implying a second preimage of one node supplies a different valid body; for 2^16 targets the last certified integer Q is 2^109 - 3; a binding allowance must leave room in the same Q 2^-128 budget; the witness commitment is a 32-byte double SHA-256 | 6.4: the sentence is removed and replaced by one that states only what a second body would mean, and the missing step stays where it was; the last certified integer is Q = 2^109 - 3 (2^101 - 3 for 2^24 targets), exact in integer arithmetic (Y4); the binding assumption now carries an allowance that must fit, with the composed hash bound and every other end-to-end term, under Q 2^-128 (the hash bound uses at most 2^-23.972236621 (I) or 2^-8.999999997 (II) of it; an allowance Q 2^-129 fits at both budgets; with the generic bound in place of an assumption the sum stays within the budget only up to just below 2^109 - 3; Y5); the witness commitment is named as a 32-byte double SHA-256. **Not certified; an assumption.** |
| Standalone RC does not need TD; BB inherits the main theorem's ledger qualification | 5.5 (after the displays of (ii)) and section 7's Theorem RC row: Theorem RC uses no ledger premise; Lemma BB and the composed bound carry the Fork_P form (next row). |
| Carry the release-frozen predicate: theorems as Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q); ledger failure a separate obligation | Section 1 ("Fork_P and LP"), 3.3, Lemma BB (5.6), 5.7, 6.1 and section 7, following `PROOF-E2.md` revision 15 and `PROOF-E2-QROM.md` revision 13: every display bounds (BAD or Spoof) and not Fork_P, with no ledger premise, in E_ideal^TB, E_ideal and, through Lemma W (the event is admissible: Fork_P is decided by the public transcript and the signer's views), E_real; Lemma FP in E_real gives the same bound on (BAD or Spoof) and not Fork and LP. 6.1 states the charge Pr[BAD] <= B_comb(Q) + Pr[Fork or not LP0] and its inclusions (not bounded). The record term reads T_P(X), so no count moves. **Proved in draft** as a restatement of the main notes' theorems, which nobody has checked. |
| Figures: RC -160.999999350 / -136.999999997 (Q = 1), ≈ -30 / ≈ -22 (2^128); BB -24.527598014 / -16.530308199; composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 (I, 2^128) / -136.999999997 (II, Q = 1) | Y6 recomputes every one, at 100 digits with eps_TB <= 2^-1000 added, and they equal the printed digits; also budget II at 2^128 -143.974472112, Theorem F B_F(2^128 + V_F) = 2^-59.456893394, and eps_TB's per-N_A exponents -1243.252979590252 (I) / -1139.252979590252 (II). **Criterion met** at both budgets for these hash bounds. |

**Not answered here.** Round 14's priorities 1 (bounds on common-prefix failure, signer eclipse and timely
availability of bodies and verdicts over all releases), 3 (device and recovery premises, discovery and spending
liveness after loss, an irrevocable state update before a signature is released) and 4 (D40, 0xC8, wallet behaviour,
test vectors against the proof, the SHAKE256 / QROM instantiation assumption, independent human review) are open, and
no edit here closes them. Revision 9 also relies on one argument it did not make: that the premise failures enter by
inclusion, so that the stopped-experiment proof is no longer needed (`PROOF-E2.md` revision 15, which says nobody has
checked it).

**Status after this revision.** Theorem RC (i): proved in draft, GO in rounds 13 and 14. Theorem RC (ii) and Lemma BB:
proved in draft with round 14's local edits made; the edits are unchecked. Lemma BB and the composed bound bound the
event with Fork_P excluded, with no ledger premise, and with Fork excluded on LP. End to end stays **NO-GO**: the ledger
events (Pr[Fork or not LP0]: common-prefix failure, signer eclipse, availability and the body-selection premise), Bitcoin
content binding (an assumption beyond 2^109 - 3 calls for the generic bound alone; with the composed hash bound added,
beyond about 2^109 - 2^66.03 (I) / 2^109 - 2^74.03 (II), section 23), the wallet and device premises (A_ent,
A_dev, NV(W), durable one-time-key consumption, an irrevocable state update before a signature is released) are not
bounded, recovery liveness is open, and D40 and 0xC8 have no consensus specification or implementation.

**Reruns.** Before the edits every earlier `proof_e2_*.py` (38 scripts) was rerun with `python3 -I -B` on a copy of
the three notes as they stood (this note's revision 8, `PROOF-E2.md` revision 15, `PROOF-E2-QROM.md` revision 13), to
give a baseline; after the edits all 39 (`proof_e2_e2e9.py` included) were rerun on the revised notes and compared byte
for byte with the baseline and with their saved outputs, which are kept as the record and not overwritten. Every
script exits 0. 34 of the 38 earlier scripts print exactly their baseline output, and 25 of the 37 with a saved output reproduce it, among them `proof_e2_r15.py`, `proof_e2_e2e7.py`, `proof_e2_r13b.py`, `proof_e2_r12b.py`, `proof_e2_e2e6.py`,
`proof_e2_e2e5.py` and `proof_e2_qrom3.py`. Four differ from their baseline, each only in
text checks of an earlier revision's wording that revision 9 replaced, or in a line count: `proof_e2_e2e8.py` (its check
of the revision-8 status line), `proof_e2_r12.py` (its round-11 check H8 looks for the 6.1 claim in the form without
LP, now restated for Fork_P and Fork and LP, so it reports 8 of 9), `proof_e2_r14b.py` (its check of the 3.3 opening
sentence of the second part of revision 8, replaced by the Fork_P form) and `proof_e2_r6.py` (the line count of
`PROOF-E2-QROM.md`, which grew by four). The other eight that differ from their saved outputs already differed in the
baseline, for text checks of earlier revisions. No line with a computed figure differs from the baseline in any
script. `proof_e2_e2e9.py` reproduces its own output on a second run (SHA-256 078407ed...).

## 23. Revision 9, second part (eleventh internal check, `PROOF-E2-CHECK11.md`)

Internal check 11 (an internal checking agent, not a human) examined this note's revision 9 with `PROOF-E2.md` revision
15 and `PROOF-E2-QROM.md` revision 13: **no break**; the common-weight argument (on its own exact toy, where the query
reads a signal of not Good'), the salt coupling (conditioning on not Rep_K raises Pr[B_salt] on all four of its toys,
so the coupling form is the right one), the content-binding integer and every figure of the round-14 table were
reproduced. Three findings concern this note; the others are answered in `PROOF-E2.md` section 14.17 and
`PROOF-E2-QROM.md` section 29. Revision 9's first part is kept as `PROOF-E2-E2E-r9-part1.md`. Script `proof_e2_r15b.py`,
output `proof_e2_r15b.out`. **Nothing in this second part has been checked by anyone, and no human has reviewed any of
the notes.**

| Check-11 finding | Answer (status) |
|---|---|
| 5 (nit). Lemma IA's sketch (6.4) still ends on Fork(rho_g) | 6.4, *Requirement*: the main proof's form is added (the release-frozen P_{rho_g} view; a placeholder or a different final-chain body is Fork_P(rho_g), and on real traces in LP0 it is Fork(rho_g)), with bodies published strictly before tau_g; *Targets* adds that the main proof reads the frozen, truncated T_P(X). Wording; the sketch stays a sketch |
| 6 (unclear). 3.1's admissible class does not name what Fork_P reads (verdicts with their times, publication times, the signer's header views) and says "BAD and not Fork" | 3.1: the transcript now lists block publication events with their times and honest validators' verdicts with their times and prefixes, and the owner's state lists the signer's header views; the sentence says that **BAD and not Fork_P** are admissible, Fork_P being decided by those records strictly before each release, with verdicts computed outside the D_QW1 domains (K4); the semantic Fork is admissible too, but the bounds through Lemma W are the Fork_P bounds. Lemma W's step 3/4 preservation argument applies to every event decided by the listed records, so it covers Fork_P. **Proved in draft** (wording of the class; no step of Lemma W changes) |
| 7 (nit). 6.4's "slightly below 2^109 - 3" understates the integer gap, and status rows quote 2^109 - 3 as if it were the end-to-end limit | 6.4: with the composed hash bound added to the generic binding bound, the real crossover is 2^(109 - 1.672e-13) (I) and 2^(109 - 4.274e-11) (II), and the last certified integer lies about 2^66.03 (I) and 2^74.03 (II) below 2^109 (`proof_e2_r15b.out` G3: integer bisection, the next integer fails, Q = 1 certified, the sum log-convex in log Q, so the certified set is an interval); 2^109 - 3 is the binding term's own limit. The header item (5), the content-binding row of section 7, section 7's closing paragraph and section 22's status paragraph say "for the binding term alone" and give the combined value. **Figures recomputed**; no bound moves |

No figure of a bound moves (RC, Lemma BB, the composed bound, Theorem F and eps_TB keep every printed digit). Theorem RC
(i) stays proved in draft (GO in rounds 13 and 14); RC (ii), Lemma BB and the composed bound stay proved in draft in the
Fork_P form, checked once internally. End to end stays **NO-GO** (open): Pr[Fork or not LP0], Bitcoin content binding
beyond the binding term's crossover, the wallet and device premises (A_ent, A_dev, NV(W), durable one-time-key
consumption, an irrevocable state update before a signature is released), recovery liveness, and D40 and 0xC8 with no
consensus specification or implementation. Reruns: `PROOF-E2.md` section 14.17.

## 24. Revision 10 (external review round 15)

External review round 15 examined this note's revision 9 (both parts) with `PROOF-E2.md` revision 15
and `PROOF-E2-QROM.md` revision 13 (both parts). Verdicts: main theorem **GO** under its model for the internal
not Fork_P bound and the semantic joint bound with LP0; Theorem F **GO** under its ideal-oracle, population and
one-time-state premises, both freshness games; recovery **GO** for RC provenance and its quantitative Spoof bound,
with discovery and post-loss spending liveness separate; end to end **NO-GO** for an unconditional claim. The
reviewer reproduced RC, BB, the composed figures (-23.972236621 / -15.974472112), max log2(B/Q) (-151.972236621 /
-136.999999997), the cap-tail exponents (-1243.252979590 / -1139.252979590) and the content-binding crossovers, and
found no further blocking mathematical step. Revision 9 with its second part is kept as `PROOF-E2-E2E-r9.md`. Script
`proof_e2_r16.py`, output `proof_e2_r16.out` (a second `python3 -I -B` run prints the same bytes). **Nothing in
revision 10 has been checked by anyone, and no human has checked any of it.**

| Round-15 item | Answer (status) |
|---|---|
| 6.1 (lines 2267 to 2272 of revision 9) divides by Pr[not Fork] while dropping LP0; correct form Pr[BAD \| not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]; even perfect agreement with the final chain can coexist with a late verdict | 6.1 rewritten with B_comb(Q) for B(Q); the exception is a model where not Fork and LP0 hold on every execution; the 2^-100 example carries the extra term; 6.2's eps_av is the failure of AVT, so eps_av and eps_bind cover not LP0; section 7's "Fork / common prefix" row names revision 6's "the theorems bound Pr[BAD and not Fork]" as that revision's wording and adds the conditional bound. H1 (toy pairs with not Fork and not LP0, some with Fork_P) and H2 (an exact finite example). **Corrected** |
| Common weights: the actual j = j(s) in both normalization factors; J only for the birthday estimate (or pad the table) | 5.5 step 2 and `PROOF-E2-QROM.md` 9.7: j = j(sigma) in c_D / (N - j + 1) and in Pr[Good' \| sigma] <= (N - j + 1) / N; J <= N_A N_beta (L + K) kept for Pr[not Good']. H4. **Corrected; no figure moves** |
| 5.5: qualify "two restores bind the same X whenever it remains on-chain": the pair must also remain in the scan range and pass the uniqueness tests | 5.5, "Repeated restores", reason (1): X on chain, the pair in R_t, and RC4's two tests passed, at both restores. **Qualified** |
| Content binding: the 2^109 crossovers are those of a fixed-target estimate; pricing CB for adversarially chosen headers and valid bodies needs a reduction (BIP 141 witness commitment, 32-byte double SHA-256) | 6.4, "What these crossovers measure"; `PROOF-E2.md` section 12, open item 2. **Stated; the reduction is open** |
| Status | section 7's public status line in round 15's wording |
| Main 2.2, section 4, Theorem 2; QROM 5.2 (c); 64 N_e | `PROOF-E2.md` section 14.18 and `PROOF-E2-QROM.md` section 30 |

No figure of this note moves (`proof_e2_r16.out` H5 compares every numeric token of the three notes with revision 15 /
13 / 9 and recomputes the figures quoted above). End to end stays **NO-GO** (open): Pr[Fork or not LP0] over the
population and the horizon, Bitcoin content binding within the remaining budget (a valid-body binding reduction or a
quantitative assumption), the wallet and device premises, recovery liveness, D40 and 0xC8, the SHAKE256 / QROM
instantiation, and independent human review.
