# Sealed epochs (E2): Theorem 1-Q (quantum random oracle model), repaired

Status: revision 14 of this file (2026-12-06), written by an AI agent. Revisions 2, 3, 4, 5, 6, 7 and 8 are kept unchanged
in `PROOF-E2-QROM-r2.md`, `PROOF-E2-QROM-r3.md`, `PROOF-E2-QROM-r4.md`, `PROOF-E2-QROM-r5.md`, `PROOF-E2-QROM-r6.md`,
`PROOF-E2-QROM-r7.md` and `PROOF-E2-QROM-r8.md`. Revision 3 answered the quantum items of the round-7 external review
(`REVIEW-R7.md`): items 1 (SP Lemma L), 2 (AC Lemma L'), 3 (counter range), 9 (S1' at equality), Lemma D, the constant
216 and item 10 (the headline figures); section 14 lists each item. An AI agent then checked revision 3
(`PROOF-E2-CHECK4.md`): no break, items 1, 2, 3, 9 and 10 judged fixed, every figure reproduced independently.
Revision 4 changes no lemma and no figure: it synchronises this file with `PROOF-E2.md` revision 6 (wallet rules W9
and W10, the signer's view renamed View(tau)), gives the b = 256 rows per model, and replaces the grid argument for
the per-query criterion by an exact one (section 15). An external reviewer then examined revision 4 (round 8,
`REVIEW-R8.md`): "GO after the local corrections" for the theorem's own terms, end to end "not established".
Revision 5 makes the corrections that concern this file (round-8 items 1, 2, 8, 9 and 10; section 16): the missing
key-point case under AC, Lemma L restricted to the adversary's view, the intent-collision constant traced to the
published proofs (now 632 (q + 1)^3, which moves no displayed figure), no exact-match claim for the tree term, and the
prefix-collision event kept in the optional variant of 7.2. A fifth AI check (`PROOF-E2-CHECK5.md`) found those
corrections made, with one loose phrase in Lemma L's proof, one stale expansion in section 6 and the constant C' not
yet read from the ECCC report; revision 6 fixes the first two, reads C' from the report, and synchronises with
`PROOF-E2.md` revision 8 (premise R, W6') and `PROOF-E2-E2E.md` revision 2 (section 17); it changes no lemma and no
figure. An external reviewer then examined revision 6 with `PROOF-E2.md` revision 8 and `PROOF-E2-E2E.md` revision 2
(round 9, `REVIEW-R9.md`): **"GO"** for the theorem's own terms ("no new blocking mathematical defect in the repaired
delayed-path core"; recomputed log2 B_E2(2^128) = -24.529242 (budget I) and -16.530315 (budget II) for the single-chain
AC D40 row), **"NO-GO"** end to end. Revision 7 answers the remarks that concern this file (section 18): the record
search's targets T*(X) now come from the actual block bodies of the authenticated headers (5.2 (c), 5.3, 9.4), the salt
premise is discharged only for the concrete fallback leaf, the explanation of the constant 632 is corrected (5.2), and
the assumption on secrets gains premise DESC (section 2); no lemma's statement and no figure changes. A sixth AI check
(`PROOF-E2-CHECK6.md`) examined revision 7: no break; for this file it found that a creation body kept private by the
adversary is not a function of the public transcript, as S4' needs in 5.2 (c). **Revision 8** (section 19) takes a
creation body to be a **published** one (`PROOF-E2.md` revision 10, 2.2), replaces "coins" by "random bits", and
updates the cross-references; no lemma's statement and no figure changes. An external reviewer then examined revision 8
with `PROOF-E2.md` revision 10 and `PROOF-E2-E2E.md` revision 4 (round 10, `REVIEW-R10.md`): **conditional GO
retained** for the theorem's own terms, "under its stated premises, including DESC and the revised published-body
definition of Fork", with corrections owed in how that Fork is related to earlier definitions and to a header common
prefix; end to end NO-GO. **Revision 9** (section 20) takes a creation body to be the first **valid** published one,
says that Fork is redefined (not enlarged) and that the theorem is proved directly for it, points to the ledger
premises AV and CB of `PROOF-E2.md` 2.2, rewords DESC, and adds **section 9.7: birth binding under AC** (the birth
descriptor inside the secret derivation label): Theorem 1-Q' applies as printed through a coupling (Lemma BCP of
`PROOF-E2.md` section 3), with every displayed figure unchanged; with Lambda or the chain variant chosen at creation,
corrected counts and figures are given; for `PROOF-E2-E2E.md` revision 5's RC0 (Lambda and the variant inside the
birth, restores scanning the birth space) the figure is the pre-sampled re-count that that note adopts as its Lemma BB,
2^-24.527598 / 2^-16.530308 (section 9.7). **No human
cryptographer has reviewed this file, its earlier revisions or the checks.** Revision 2 called its Lemma L "proved", and the reviewer showed it was false as
stated, so every "proved" below means "proved in this draft", checked by AI agents and one external reviewer and by
no human. Revision 5 was checked once by an AI agent, revision 6 by the round-9 reviewer and revision 7 by an AI agent
(check 6), revision 8 by the round-10 reviewer. A draft of revision 9 (kept as `PROOF-E2-QROM-r9-draft.md`) was
checked once by an AI agent (`PROOF-E2-CHECK7B.md`: no break; for this file one gap, the reason given in 9.7 for not
counting a restore scan's tree values as targets); the **final pass** of revision 9 replaces that reason by **Lemma D
per label** (section 9.7, section 21) and moves no figure. The final pass has not been checked by anyone. External
review round 11 held the quantitative recovery results: per-label Lemma D does not fix the search
domain of term (d) at setup. **Revision 10** (kept as `PROOF-E2-QROM-r10.md`; revision 9 as `PROOF-E2-QROM-r9.md`) changes section
9.7 only (section 22): **Lemma DP**, a pre-sampled pool of leaf slots per label with a distinguished slot, replaces
Lemma D per label; the sorted branch inputs are counted in both orders; the display bounds (BAD_rest or Spoof) and not
Fork; two exponents that rounded the wrong way are corrected; no displayed digit moves (`proof_e2_e2e6.py`). Revision
10 was then checked once by an internal check (`PROOF-E2-CHECK8.md`: no break; for this file the order of Lemma H and
Lemma DP, a missing case of step 1, an unwritten policy premise and a truncated sentence). **A second part of revision
10** (section 23, script `proof_e2_r12b.py`) answers them: Lemma H is applied between Aux' and the masked run with real
leaf values and Lemma DP evaluates only its right-hand side; step 1 names the hidden pool branch input case; D2 cites
the new rule RC3' of `PROOF-E2-E2E.md`; no digit moves. The second part has not been checked by anyone. External
review round 12 kept the conditional GO for the main theorem and gave the quantitative recovery
result "GO after the specified proof corrections": the per-call masses had been computed in the pool run as if the
unheld slots stayed independent of the adversary after an issuance, which fails on a pool collision. **Revision 11**
(this file; section 24, script `proof_e2_e2e7.py`) changes section 9.7 only: Lemma H is projected on Gamma = Good' and
not B_salt and not B_treeown+, the masses and the Spoof term are bounded through an unhalted issued-only reference run
Ref with two branch tables, the tree exception is charged once outside the hybrid, the extraction is amended for a leaf
call at an uncreated candidate of another label, and the budget premise TB becomes a cap on the experiment; no digit
moves. A ninth internal check (`PROOF-E2-CHECK9.md`) then examined revision 11 with `PROOF-E2.md` revision 13 and
`PROOF-E2-E2E.md` revision 7: no break, no wrong figure, the projected mass argument of 9.7 correct and complete up to
its findings. **A second part of revision 11** (section 25, script `proof_e2_r13b.py`) answers the points that concern
9.7: the budget cap TB exists only in the capped analysis experiment, so its firing is charged (eps_TB, at most
2^(-1242.8 N_A) at budget I and 2^(-1138.8 N_A) at budget II); N_X is a rule of every run, the reference run
included; an unheld slot is uniform for V in Good'; Coinc' lies in B_treeown+ or not Good'. No digit moves. The
second part has not been checked by anyone. External review round 13 examined revision 11 (both
parts) with `PROOF-E2.md` revision 13 and `PROOF-E2-E2E.md` revision 7: main theorem **conditional GO** under
pre-opening transcript determination of body* (premise TV as quantified does not give it; `PROOF-E2.md` owns that
item), Theorem F **GO**, recovery **GO for RC(i)** and **quantitative GO for RC(ii) and the recovery part of Lemma BB
with local edits**, end to end **NO-GO**. **Revision 12** (this file; section 26, script `proof_e2_e2e8.py`; revision 11
kept as `PROOF-E2-QROM-r11.md`) makes the edits that concern 9.7: the masses keep the salt restriction in every term
that uses m, with the measured query-domain weights stated, so that the maximum over domains is justified for
adaptive quantum queries; Lemma DP's post-issuance rule names unheld slots of other labels; the TB charge rests on a
prefix event (K = 14 N_A evaluations; a repeated public seed in the prefix is the capped experiment's failure of
premise R; fresh-salt coupling until a repeat), and revision 11's exponent 2^(-1242.8 N_A) is replaced by a sharper
bound proved in `PROOF-E2-E2E.md` 5.6, eps_TB <= 2^(-1243.252 N_A) (I) and 2^(-1139.252 N_A) (II). No digit moves.
Revision 12 has not been checked by anyone. A tenth internal check (`PROOF-E2-CHECK10.md`) then examined revision 12
with `PROOF-E2.md` revision 14 and `PROOF-E2-E2E.md` revision 8: no break, no wrong figure; for this file, the theorem
statements and status rows omitted the condition on premise TD that `PROOF-E2.md` revision 14 placed on Theorems 1-Q
and 1-Q', and section 26 misdescribed the revision (an error), and the weighting display of 9.7 is not literal (a
nit). **A second part of revision 12** (section 27, script `proof_e2_r14b.py`) makes both theorems and their status
rows conditional on premise TD, or on TV with CB, of `PROOF-E2.md` 2.2 (its second part of revision 14 shows that
either premise fixes the creation bodies from the transcript), adds the pointer to 5.3 step 6 and 9.4, corrects
section 26, and writes the mixed weights of 9.7 out. No digit moves. The second part has not been checked by anyone.
External review round 14 examined revision 12 (both parts) with `PROOF-E2.md` revision 14 and
`PROOF-E2-E2E.md` revision 8: main theorem **conditional GO** "with the release-frozen P predicate carried through the
hybrids", noting that 5.2 (c) used the transcript target while 5.1, 5.3 and 9.5 still used the semantic Fork in the
masked terminal event, where validators receive masked answers and a real-ledger premise does not identify the two
bodies; Theorem F **GO**; recovery **GO for RC(i) and the quantitative RC(ii) bound**; end to end **NO-GO**.
**Revision 13** (this file; section 28, script `proof_e2_r15.py`; revision 12 kept as `PROOF-E2-QROM-r12.md`) carries
the internal event **Fork_P** of `PROOF-E2.md` 2.2 (revision 15: the final chain against the release-frozen P views)
and the frozen targets **T_P(X)** (truncated to 6,553 ordinals per height on every transcript) through Lemma A, the
hybrid and the masked case analysis (5.1, 5.2 (c), 5.3, 9.4, 9.5) and 9.7's display; re-runs the extraction (A2, B1,
B2) for it; and states Theorems 1-Q and 1-Q' as **Pr[BAD and not Fork_P] <= B(Q)** with no ledger premise, hence
**Pr[BAD and not Fork and LP] <= B(Q)** on real traces by Lemma FP of `PROOF-E2.md` 2.2. No digit moves. Revision 13 has
not been checked by anyone. Round 14's recovery edits for 9.7 (the mixed-weights paragraph, among others) were not made
by revision 13 as first written; the `PROOF-E2-E2E.md` revision-9 pass then made them in 9.7 (the common-weight text)
without a revision note in this file, which its second part now records (section 29). Revision 13, in the form with
that 9.7 edit, was checked once internally (`PROOF-E2-CHECK11.md`: no break).

**A second part of revision 13** (section 29, script `proof_e2_r15b.py`, output `proof_e2_r15b.out`; made with the
second parts of `PROOF-E2.md` revision 15 and `PROOF-E2-E2E.md` revision 9) answers check 11's points on this file.
5.2 (c) still said that the item "and Theorems 1-Q and 1-Q'" are conditional on TD, which contradicts section 0 (an
error): the sentence is now marked as revision 12's and withdrawn as a statement about the theorems. The header and
section 28 said the 9.7 edits were not made while 9.7 had them (an error of status): corrected here and in section 28.
The two theorem status rows now say that the TD condition was revision 12's. The creation body is read strictly before
tau_g (5.2 (c)), as `PROOF-E2.md` 2.2 now states. The revision number stays 13, with a second part (the convention
of revisions 12 and 14 of these notes) in place of the "13b" the check proposed. Revision 13 as check 11 read it (with
the 9.7 edit) is kept as `PROOF-E2-QROM-r13.md`; a copy of revision 13 as it stood before the 9.7 edit was not saved
and cannot be recovered byte for byte (revision 12 is `PROOF-E2-QROM-r12.md`, and `PROOF-E2-E2E.md` section 22
describes the edit). No digit moves. **The second part has not been checked by anyone, and no human has reviewed any
revision.**
End-to-end questions (wallet key derivation, fallback leaves, inner
commitments, recovery, ledger) are in `PROOF-E2-E2E.md` (revision 10).

**Revision 14** (this file; section 30, script `proof_e2_r16.py`, output `proof_e2_r16.out`; revision 13 with its
second part kept as `PROOF-E2-QROM-r13b.md`; made with `PROOF-E2.md` revision 16 and `PROOF-E2-E2E.md` revision 10)
answers the items of external review round 15 that concern this file. Round 15 examined revision 13 (both parts) with
`PROOF-E2.md` revision 15 and `PROOF-E2-E2E.md` revision 9: main theorem **GO** under its model for
the internal not Fork_P bound and the semantic joint bound with LP0; Theorem F **GO**; recovery **GO** for RC
provenance and its quantitative Spoof bound; end to end **NO-GO** for an unconditional claim; no further blocking
mathematical step in the hash bounds under their stated premises. Revision 14 makes three expository edits.
(1) 5.2 (c): the sentence that called the validators' verdicts before t(X) rho-measurable is narrowed; before X
opens another input Y may be open, so an earlier verdict can depend on F(Y); S4' needs the verdict in the recorded
history and the target fixed before F(X) is used, which the construction satisfies. (2) 5.2 (c) and 9.4 say that the
total 64 N_e = 60,392,448 uses one owner identity per field (on Good or Good'), while truncation alone gives N_e per
identity on every transcript. (3) 9.7's common-weight argument uses the actual j = j(sigma) in both normalization
factors, and the population bound J only for the birthday estimate. **No digit moves.** Revision 14 has not been
checked by anyone, and no human has reviewed any revision.

The file uses `PROOF-E2.md` (revision 11; revision 15 for the release-frozen procedure, Fork_P, T_P(X) and Lemma FP of
its 2.2) for the specification (section 1), the wallet rules W0 to W10 (1.6), the
ledger and the event Fork (2.2, revision 9: blocks are (header, body) pairs and the signer's view holds each checked
header with its creation body; revision 11: the first valid block with that header published before the release), the bad event BAD (2.4), Lemmas K(a), T, C (revision 9: targets T*) and Ret, and Lemmas H and S with the
review's hypotheses H1 to H3 and S1 to S5 (5.2, 5.3). Round-7 items 4 to 8 concern `PROOF-E2.md` and are answered
there (its sections 14.2 and 14.3). **Notation:** this file writes V for the owner-value table and View(tau) for the
chain the signer has checked at time tau, which `PROOF-E2.md` writes V(tau).

Two population models (section 2). **SP (static population):** every address is fixed before the adversary's first
call. **AC (adaptive creation):** the salt-bearing part of every address (t_alpha, B_alpha, Lambda_alpha) is fixed at
setup, as a deterministic wallet does, and e_0, P and the tier are chosen when the address is created, at any time.

| Claim | Status |
|---|---|
| Claim Q2.1 of `PROOF-E2-r2.md` | **withdrawn** (false: round-6 counterexample) |
| Lemma L of revision 2 (owner values hidden at a call are independent and uniform given the transcript, on every branch) | **withdrawn** (false: round-7 item 1, section 1.3; toy X1) |
| Lemma L' of revision 2 (the same under AC) | **withdrawn** (false: round-7 item 2, section 1.3; toy X2) |
| Lemma A: Aux coupled to the real experiment on the event Good (SP) | proved |
| Lemma H, Good-projected form | proved (from `PROOF-E2.md` 5.2 plus a weighted Minkowski step) |
| Lemma L (revision 3): conditional exchangeability on Good, SP; revision 5 states it for the public transcript and the adversary-accessible registers only (round-8 item 2) | proved; exhaustive toys X1, X3; Z2 shows why private registers must be traced out |
| Corollary P (revision 3): Good-projected per-call mass <= 64 m 2^-n | proved |
| Lemma S' with withdrawal at or before opening (w <= t) | proved from Zhandry's bound (cited, not re-derived) |
| **Theorem 1-Q** (SP, section 0) | **proved** in this draft (revision 12, second part: conditional on premise TD, or on TV with CB, of `PROOF-E2.md` 2.2, check 10 finding 2; no longer conditional since revision 13); checked once by an AI agent (`PROOF-E2-CHECK4.md`), not by a human; **revision 13 (round 14): stated as Pr[BAD and not Fork_P] <= B(Q) with no ledger premise, hence Pr[BAD and not Fork and LP] <= B(Q)** (Lemma FP of `PROOF-E2.md` 2.2); proved in draft, checked once internally (`PROOF-E2-CHECK11.md`, no break), by no human |
| Lemma A', Lemma L' (revision 3), Corollary P' under AC, with every candidate output in the injective table; revision 5 adds the key-point case f hidden, g exposed (round-8 item 1), eps_S' unchanged | proved; exhaustive toys X2, Z1 |
| Lemma D (revision 3): chosen leaf value drawn at setup, under conditions D1 to D5, on Good' | proved; toy X5 |
| **Theorem 1-Q'** (AC, section 9) | **proved** in this draft (revision 12, second part: conditional on premise TD, or on TV with CB, of `PROOF-E2.md` 2.2, check 10 finding 2; no longer conditional since revision 13); checked once by an AI agent, not by a human; Lambda chosen at creation not covered (without birth binding); **revision 13 (round 14): the same internal form**; proved in draft, checked once internally (`PROOF-E2-CHECK11.md`, no break), by no human |
| Birth binding under AC (section 9.7): Theorem 1-Q' applies as printed through the coupling Lemma BCP of `PROOF-E2.md` 3 (Lambda and variant fixed per index), N_A = creation slots, every figure unchanged; design B of `PROOF-E2-E2E.md` revision 5 (salt per index) with one birth per label, Lambda and the variant fixed per label and no restore likewise, with c births m -> m c; with a restore scan plus Pr[Spoof] | proved in draft (revision 9); exact toy `proof_e2_r11.out` B2, figures B5 and B8; unchecked |
| Design B with Lambda and the variant inside the birth (RC0 as written), and design B with restores | through the coupling **not established** with Lambda inside the birth (9.6); **pre-sampled re-count proved in draft** for every case (9.7; `PROOF-E2-E2E.md` 5.6's Lemma BB): Pr[(BAD_rest or Spoof) and not Fork] 2^-24.527598 / 2^-16.530308 at Q = 2^128, met; the restore scan's tree values handled by **Lemma DP** (revision 10, pool coupling, after round 11 found revision 9's Lemma D per label insufficient), B_treeown+ over N_T' + 2 N_A N_beta (2^-204.08 / 2^-188.08), no digit moves (`proof_e2_e2e6.out` G3, G5); without Lemma DP budget II fails (-122.54); revision 10 unchecked |
| Birth binding with Lambda or the variant chosen at creation | proved in draft as a corollary: N_A, N_T', J times sh (2 or 4); corrected figures in 9.7, criterion met (B6); unchecked |
| Intent-collision term 632 (q + 1)^3 / N (revision 5; was 216 (q + 2)^3 / N) | **kept as a conservative bound** from the general-domain argument of arXiv 1312.1027v3 (24 C' = 64 pi^2 = 631.65...), with C' from ECCC TR12-140, Corollary 7.5 (read in the ECCC PDF). Revision 7 corrects the explanation (round 9): the published 2015 version (Theorem 7, section 3.2, the reviewer's reading; paywalled, not read by us) keeps 27 (q + 2)^3 / N for general domains, and 632 (q + 1)^3 exceeds it; section 5.2. Every verdict holds for any constant up to 2^60 |
| Record-search targets T*(X) from the creation bodies of the view's headers (revision 7, round 9) | proved in draft (5.2 (c), 9.4); same count 64 N_e; checked once by an AI agent (check 6), whose one gap (a privately kept body is not a function of the transcript) revision 8 closes by taking creation bodies to be published ones; revision 9: the first **valid** published body (round 10), Fork redefined and the theorem proved directly for it; revision 9 unchecked; revision 13 (round 14): the search uses the release-frozen T_P(X) of `PROOF-E2.md` 2.2, a function of rho and the transcript before t(X) on every run, with no premise; count 64 N_e on Good on every transcript by truncation; unchecked |
| Premise DESC (revision 9 wording: no derivation label is reassigned to a different address or creation descriptor) | assumption (section 2; `PROOF-E2.md` 3); revision 4's recovery scan does not discharge it (round 10); `PROOF-E2-E2E.md` revision 5's Theorem RC discharges it in draft under birth binding (RC0), RC1, RC3, RC4 and A_dev, except on the event Spoof; revision 6 of that note (round 11) charges Spoof's exceptional events: about 2^-161 / 2^-137 at Q = 1, ≈ 2^-30 / 2^-22 at Q = 2^128, met; unchecked, by no human |
| 128 bits for this theorem's terms, D40 (b = 320), n_v = 40, SP, AC two chains, AC one chain | **met** (per-query criterion, exact by log-convexity, section 6), conditional on this draft and the classical machinery it uses; end to end **not established** |
| 128 bits, formats O and D32 (b = 256), or n_v = 32 | **not met** |
| Optional variant: whole-B salt and explicit epoch index in key and member tweaks (section 7.2) | **sketch**; not the main construction; revision 5 keeps a candidate-leaf prefix-collision event (round-8 item 10) |

**How to read every figure.** "Crossover 2^x" is the number of oracle calls Q at which the **displayed upper bound**
reaches one. It is not the cost of a known attack: the record term counts 64 N_e targets per call and the tree term
counts N_T' targets (discarded generation candidates included), and neither union is a target set an attacker can
realise. "Met" (section 6) means: B(Q) <= Q 2^-128 for every 1 <= Q <= 2^128, where B is the whole bound. At
Q = 2^128 the D40 bound is still 2^-16.5 to 2^-25.0, so "met" does not mean "negligible at 2^128 calls".

Check scripts (`python3 -I`, standard library): `proof_e2_qrom3.py` (26 of 26; output `proof_e2_qrom3.out`),
`proof_e2_r6.py` (new for revision 4 and `PROOF-E2.md` revision 6, 18 of 18), `proof_e2_r7.py` (new for revision 5
and `PROOF-E2.md` revision 7; output `proof_e2_r7.out`), the checker's `proof_e2_check4.py` (22 of 22), and every
other `proof_e2_*.py` (section 11).

## 0. Result

**Theorem 1-Q.** Status: proved under SP in this draft (revision 3 replaces the proof of revision 2's Lemma L, which was
false as stated). **Revision 13 (external review round 14):** the theorem bounds the internal event of `PROOF-E2.md`
2.2 (revision 15), BAD and not **Fork_P** (the final chain against the release-frozen P views), with **no ledger
premise**, and so, by Lemma FP there, **BAD and not Fork and LP** on real traces, where LP (round 14's L, renamed because L = 1,023 is the chain length here) is TD's condition or TV with
local CB at every height of every release, with AV. (Revision 12 stated it conditional on premise TD, or TV with CB, on
every execution; that is the case where LP always holds.) For every
quantum adversary of `PROOF-E2.md` 2.3 and an owner following Pi (W0 to W10), in format O,
D32 or D40, either value profile and either chain variant, under assumption SP (section 2):

    Pr[BAD and not Fork_P] <= ( sqrt(eps_G) + 2 Q sqrt(eps_S) )^2 + Adv_fb^Q + Pr[B_salt] + Pr[not Good] + Pr[B_treeown],

and Pr[BAD and not Fork and LP] is at most the same right-hand side (Lemma FP: on LP, not Fork and not Fork_P coincide),

    eps_S = 64 m 2^-n,
    eps_G = 64 m Q 2^-n                       (a) a classical call inside the hidden set
          + 8 (Q + 1)^2 m 2^-n               (b) chain second preimage
          + 8 (Q + 1)^2 64 N_e 2^-320        (c) record search
          + 8 (Q + 1)^2 N_T' 2^-b            (d) tree search (inherited from the output type)
          + 632 (Q + N_I + 1)^3 2^-512       (e) intent collision (revision 5; section 5.2)
    Pr[B_salt] <= N_A^3 2^-257,   Pr[not Good] < Z^2 2^-(n+1) with Z = N_A K,   Pr[B_treeown] <= N_T'^2 2^-(b+1),

with n = 8 n_v, N = 2^n, m = 2 (addresses per salt outside B_salt), K = 2L + Lambda L + 3 <= 3,072,
N_e <= 943,632 < 2^19.85, b the tree width (256 in formats O and D32, 320 in D40), N_A the owner addresses, N_T' the
owner tree-hash evaluations (discarded candidates included), N_I the owner intents, and Q every oracle call made by
anyone other than the owner (the adversary's quantum calls, relays' and validators' classical calls, and one call per
chain value the adversary outputs, `PROOF-E2.md` 2.1). The record term (c) counts the targets T_P(X), at most 64 N_e
on Good on every transcript (revision 13). Good is the event that the owner-value table is injective
(section 2); in revision 2 its complement was called B_coll and had the same bound. Adv_fb^Q is the forgery advantage
of a Q-call quantum adversary against the post-quantum leaves under B. Excluded, as in the classical theorem: Fork_P
(revision 13; it suffices to exclude Fork_P,alpha, the releases at the spent coin's address; on real traces in LP it is
Fork, which, as revisions 9 to 12 described it, includes a final-chain body that differs
from the creation body of a checked header and a checked header with no valid body published before the release;
revision 9 takes the creation body to be the first **valid** published one, which redefines Fork; revisions 9 to 12
proved the theorem directly for that event, revision 13 proves it for Fork_P and reaches Fork through Lemma FP; only under the ledger premises AV and CB of `PROOF-E2.md` 2.2 is Fork a header
divergence), seed guessing (W6; the end-to-end condition is W6' of `PROOF-E2.md` 1.6), a derivation label reassigned
to a different address or creation descriptor (premise DESC, section 2), trees with a classical leaf (W7), wallets whose choices read hidden values (W10). The bound on
Pr[B_salt] needs accepted salts to be uniform and independent; that is what the salt-generation policy W9 of
`PROOF-E2.md` gives (its 4.2 item 1: the conditional law of the next accepted salt given the owner-side history),
under premise R there (pairwise distinct candidate root inputs, chosen on the owner side; its failure is equal
post-quantum leaf data, which W6's entropy minimum alone does not exclude). Revision 7 (round 9) uses that law only
for the concrete fallback leaf F3, B = Leaf40(0xC8, P || R_fb): conditioned on the Der outputs and the WOTS
computations (domains separate from SE2D/leaf), the candidate root inputs are fixed, pairwise distinct under R, so
their Leaf40 values are independent uniform, and duplicate rejection is sampling without replacement; the general
sentence about arbitrary subtrees is not claimed. R is assumed here; for seed-derived wallets its discharge is proved
in draft in `PROOF-E2-E2E.md` 3.4. Here every B_alpha is fixed at setup, so N_A is the number of addresses fixed then,
the sum of the setup caps that `PROOF-E2.md` 4.2 item 1 needs. A wallet that does not follow W9 gets only
N_T'^3 2^-257, which fails the criterion of section 6 (section 10).

**Theorem 1-Q'.** Status: proved under AC in this draft (section 9; revision 3 repairs Lemma L' and Lemma D).
Revision 13: stated, as Theorem 1-Q, for BAD and not Fork_P with no ledger premise, and so for BAD and not Fork and LP
(revision 12: conditional on premise TD, or TV with CB, through 9.4's event (c)). For the
same adversaries, owner, formats and variants, under assumption AC:

    Pr[BAD and not Fork_P] <= ( sqrt(eps_G') + 2 Q sqrt(eps_S') )^2 + Adv_fb^Q + Pr[B_salt] + Pr[not Good'],

and Pr[BAD and not Fork and LP] is at most the same,

    eps_S' = max( 64 m L 2^-n , N_A 2^-2n )   (two chains);    max( 64 m L 2^-n , N_A 2^-n )   (one chain),
    eps_G' = Q eps_S' + (b) + (c) + (d) + (e) + N_T'^2 2^-(b+1),
    Pr[not Good'] < J^2 2^-(n+1),   J <= N_A 2^24 L + N_A K,

with (b) to (e) as above and L = 1,023. Good' is the event that the owner-value table **including every candidate key
output** is injective (section 9.2): J counts every candidate identity (alpha, e', i), e' < 2^24, i < L. At n_v = 40,
Pr[not Good'] < 2^-189 (budget I) and < 2^-173 (budget II), the reviewer's figures.

**Where the displayed bound reaches one** (`proof_e2_qrom3.out` X7; crossovers of the displayed upper bound):

| | n_v = 32 (n = 256) | n_v = 40 (n = 320) |
|---|---|---|
| hiding term 2 Q sqrt(eps_S) alone, SP | 2^123.50 | 2^155.50 |
| E2's own terms, SP | 2^123.27 | 2^145.57; bound at 2^128: 2^-35.15 |
| E2's own terms, AC, two chains | 2^118.49 | 2^145.53; 2^-35.06 |
| E2's own terms, AC, one chain, budget I / II | 2^111.00 / 2^107.00 | 2^142.78 / 2^138.985; 2^-29.55 / 2^-21.97 |
| with the tree term, b = 256 (formats O, D32), budget I / II | SP 2^108.50 / 2^104.50; AC two chains 2^108.50 / 2^104.50; AC one chain 2^108.27 / 2^104.27 | 2^108.50 / 2^104.50 in every model |
| with the tree term, D40 (b = 320), SP, budget I / II | 2^123.27 | **2^140.4993 / 2^136.5000**; 2^-24.9986 / 2^-17.0000 |
| D40, AC, two chains, budget I / II | 2^118.49 | **2^140.4980 / 2^136.4999**; 2^-24.9959 / 2^-16.9998 |
| **D40, AC, one chain (the low-cost row), budget I / II** | 2^111.00 / 2^107.00 | **2^140.2646 / 2^136.2652**; 2^-24.5292 / 2^-16.5303 |

The n_v = 40 D40 rows equal the reviewer's round-7 recomputation to four decimals (X7 (a)). Revision 3 changes no
figure that shows: the only numeric change is the AC constant Pr[not Good'] (now J^2 2^-(n+1) instead of
(N_A K)^2 2^-(n+1)), far below every other term at n_v = 40. At n_v = 32 it is 2^-125 (budget I) and 2^-109
(budget II), above 2^-128: one more reason n_v = 32 fails. (Revision 2 printed 2^110.94 for the AC one-chain n_v = 32
budget-I row; its own script gives 2^111.00, corrected here.)

Budgets are those of `PROOF-E2.md` 4.3: budget I is N_A = 2^32, N_T' = 2^36, N_I = 2^40; budget II is N_A = 2^40,
N_T' = 2^44, N_I = 2^44. Constants: B_salt 2^-161 (I), 2^-137 (II); not Good (SP) 2^-233.8 / 2^-217.8 at n_v = 40;
not Good' (AC) 2^-189.0 / 2^-173.0 at n_v = 40; B_treeown 2^-249 / 2^-233 (b = 320). At budget II the salt constant
2^-137 is the largest term at small Q.

**Low-cost headline.** The single-chain D40 deployment that `PROOF-E2.md` prices at 190.82 vB (1 input, 2 D40 outputs)
uses the AC one-chain row: crossovers of the displayed upper bound 2^140.2646 (budget I) and 2^136.2652 (budget II),
not the two-chain figures 2^140.50 / 2^136.50 that revision 2 let it inherit. Accurate caption (the reviewer's): a
modeled weight comparison for 1 input, 2 D40 outputs, batch-100 registration, no fee ladder, a 407 vB carrier, and the
delayed path without retries or fallback; not a fee-percentage guarantee and not yet a "full 128-bit option".

## 1. What was wrong, and the route chosen

### 1.1 Round 6: the joint mask (`REVIEW-R6.md` item 2)

Revision 2 of `PROOF-E2.md` answered every record-hash input with an independent function R while one of its member
fields held a still-hidden owner key. Take hidden keys a and b and non-owner inputs (x, y, t) with x in a's member
field and y in b's. Before a is exposed, (x, y, t) gets R if x = a or y = b; after a is exposed and while b is hidden,
only if y = b. Comparing the answers at (a, y, t) before and after identifies b (the column that does not change). The
attack costs about 2^(2n+1) calls, so it is not an efficient attack on E2; it refuted Claim Q2.1. Root cause: a mask
joint over all owner keys of one input.

### 1.2 The route: a per-key counter (unchanged since revision 1)

Each record-hash input x carries a counter s_tau(x), the number of owner keys in x already exposed; the masked oracle
answers a fresh value per counter value, and the true oracle once every key in x is exposed (section 3). Exposing a
moves every input containing a to a fresh answer, so the set of changed answers is a function of a alone. Two other
routes were weighed in revision 1 (a compressed-oracle argument, one key per record input) and not taken; the reasons
are in `PROOF-E2-QROM-r2.md` 1.2.

### 1.3 Round 7: the independence lemmas were false as stated (`REVIEW-R7.md` items 1 and 2)

The counter mask survives round 7: the reviewer found no collision-free counterexample. But revision 2 stated Lemma L
and Lemma L' **unconditionally** ("the hidden values are independent and uniform given the transcript, on every
branch"), and both statements fail on branches where two owner values are equal.

**Item 1 (SP), the reviewer's example.** Two addresses A and B with the same salt sigma (allowed: m = 2) and the same
chain position L - 1. f^A_{L-1} = x is exposed and f^B_{L-1} = z is hidden. Revision 2's masked oracle answers the
point (x, sigma, L-1) with A's next value F_A if z != x, and with R(x) if z = x (the point is then also B's unexposed
owner point). An answer different from F_A therefore reveals z = x (toy X1: posterior exactly 1). This branch lies
inside revision 2's B_coll, so no probability was missing from the final bound, but the lemma as stated is false.

**Item 2 (AC), the reviewer's counterexample.** One address alpha, a single chain, Lambda = 1, so q(i, 0) = i + 1 and
the candidate key of identity (alpha, e', i) is U(alpha, e', i) at the point (sigma || le24(e') || g_{i+1}). Take an
origin e_0 >= 1, index i = L - 2, and e' = e_0 + L - 2, so that both (alpha, e', L - 2) and (alpha, e', L - 1) are
candidate identities.

1. a = U(alpha, e', L - 2) is the chosen key of epoch e'. b = U(alpha, e', L - 1) is an unchosen candidate, masked
   from setup.
2. While a is hidden, the owner publishes c = H_c(X_a) for a record whose member field is (a, sigma, e', op).
3. The owner releases index L - 2 at level 0, giving g_{L-1}. Every identity with index <= L - 2 is now exposed,
   a included. b's key point needs g_L, which stays hidden.
4. The adversary computes a, rebuilds X_a and queries the masked record oracle.
   - If b != a, X_a contains one identity, s = r = 1, and the answer is H(X_a) = c.
   - If b = a, the field (a, sigma, e') also contains (alpha, e', L - 1), so r = 2 > s = 1, and the answer is
     W(X_a, 1), independent of c.
5. So G_c(X_a) != c implies b = a. On the colliding branch this happens with probability 1 - 2^-320, on the others
   never: the posterior of b given a mismatch is concentrated at a (toy X2: exactly 1).

Revision 2's AC collision event (section 9.2) covered t_alpha and the chain values only, not equalities between
candidate outputs U(alpha, e', i), so this branch was **not** excluded there. The probability of b = a is about
2^-n per pair, so the final inequality has room (the 64 m L 2^-n term is much larger), but Lemma L' was false. The
reviewer notes a two-chain version after a suitable earlier release.

**Why the earlier toys missed both.** T2 (`proof_e2_qrom.py`) and C4 (`proof_e2_check3.py`) skipped equal keys in a slot,
and R4 (`proof_e2_r4.py`) enumerated permutations: all three tested the injective branch only. Rerun over all
assignments, R4's toy leaks (X2: 4 groups).

**Repair (revision 3).** Keep the simulator, define it on every branch, and change the lemma: on the event Good (the
owner-value table is injective, and under AC it includes every candidate output), the hidden values are uniform
**without replacement** given the transcript, and the view does not distinguish among consistent assignments
(Lemma L, section 3). Lemma H is then applied to the Good-projected experiment, and the per-call mass keeps its
revision-2 value, because p_Good / (N - Z + 1) <= 1 / N (Corollary P).

## 2. Model, scope and the assumptions SP and AC

Oracles, counts and the convention on output chain values are those of `PROOF-E2.md` 2.1, with quantum calls: the
adversary queries any oracle in superposition (the oracles are domain-separated parts of one oracle); blocks, records,
witnesses and releases are classical; validators' and relays' calls are classical, written as unitaries that copy their
inputs into environment registers (deferred measurement). The owner's own evaluations are classical and are not
counted in Q. Ledger, Fork, BAD and tx_o(I, j) are as in `PROOF-E2.md` 2.2, 2.4 and 1.4.

**Well-formed record-hash inputs.** The record commitment is `SH("SE2/rec", byte(n) || members || I, 40)`. An Hc input
x is **well-formed** if its length is exactly 1 + n (n_v + 16 + 3 + 36) + 64 bytes with n = its first byte and
1 <= n <= 64; it then has n **member fields** (kappa', sigma', e', op') and an intent. The 64 lengths are distinct
(`proof_e2_r4.out` R1). Every other Hc input has no member fields, is answered by H, is never in the hidden set and is
outside the record search. Validators (V7) and the owner evaluate only well-formed inputs.

**Owner objects and exposure.** For each owner address alpha: t_alpha, the chain values f_0 .. f_L and g_0 .. g_N, and
the keys kappa_{alpha,i} (i < L). At time tau an object is **exposed** if it is F = f_L or G = g_0 (public), a chain
value computable at tau (Lemma K(a)), or the key of a pair (alpha, i) computable at tau; otherwise it is **hidden**.
t_alpha is never exposed. Exposure grows only at releases (and, under AC, creations), which are classical events, and
which objects are exposed is decided by the release record alone, not by any value. **Owner points:** the top inputs
(t_alpha || sigma) under the two Hs oracles, the chain points (f_i, sigma, i) under Step_f and (g_q, sigma, q) under
Step_g, and the key points (sigma || le24(e_0 + i) || f_i || g_{q(i,0)}) under Hk. Each owner point is the point **of**
the coordinate in its value field (t_alpha, f_i, g_q, or for a key point the key it computes). An owner point is
**unexposed** while its coordinate's input value is hidden (for a key point: while its key is hidden), and a top point
always. A member field (kappa', sigma', e') of a well-formed Hc input **contains** the owner key kappa_{alpha,e} if
kappa' = kappa_{alpha,e}, sigma' = sigma_alpha and e' = e. The **hidden set** S(tau) is the set of unexposed owner
points together with every well-formed Hc input that contains an owner key hidden at tau.

**The owner-value table and the event Good (revision 3).** The table V lists Z coordinates, all n-bit strings: under
SP, for every address t_alpha, f_0 .. f_L, g_0 .. g_N and the L keys, so Z = N_A K. Under AC it also lists every
candidate output (section 9.2), Z = J. **Good** is the event that V is injective: its Z coordinates are pairwise
distinct. With N = 2^n,

    p_Good = Pr[Good] = (N)_Z / N^Z = prod_{j < Z} (1 - j / N) <= (N - Z + 1) / N,
    Pr[not Good] <= Z (Z - 1) / (2N) < Z^2 2^-(n+1).

The first inequality keeps only the last factor of the product; X6 checks it, and its two-coordinate form
p_Good <= (N - Z + 1)(N - Z + 2) / N^2, exactly for every N <= 12.

**Assumption SP (static population).** Before the adversary's first call, the owner fixes every address: t_alpha, the
subtree B_alpha (hence sigma_alpha), e_0 and pcode, and so every leaf script and every owner tree node. The adversary
may be given every public part (programs, F, G, B) at time 0. Records, intents, outpoints and release times stay
adaptive. Sections 3 to 5 assume SP.

**Assumption AC (adaptive creation), used in section 9.** Before the adversary's first call, the owner fixes, for each
of its N_A address indices, t_alpha, B_alpha (hence sigma_alpha) and Lambda_alpha. At a later classical time of its
choice, the **creation** of alpha, it chooses e_0 and the rest of pcode (P and the tier) and publishes the program. The
owner's creation times and choices depend on the transcript and its own random bits, never on the bits of hidden
values.
Records of alpha come after its creation. The adversary is given every B_alpha at time 0, and F_alpha, G_alpha from
alpha's creation.

**Assumption on secrets** (`PROOF-E2.md` 3): the t_alpha are independent uniform n-bit strings; the wallet seed's own
guessing advantage is excluded (W6). End to end, `PROOF-E2-E2E.md` (Lemma W, under W6') replaces this assumption by
derivation from 320-bit roots at a stated cost. **Premise DESC (revision 7, round 9; reworded in revision 9, round 10;
`PROOF-E2.md` 3):** no derivation label is reassigned to a different address or creation descriptor. Recomputing a
label's values, as a restore does, is allowed; pairing them with a second birth epoch or pcode (rebasing) is not.
Revision 7 wrote "no derivation label is reused across a recovery", which forbade the recomputation every restore
performs. Under SP and AC this is the statement that each index's (t_alpha, B_alpha) is created at most once. Without
it the round-9 reviewer's attack applies (an old release exposes g_1, so a rebased single-chain address's first key
SH("SE2/key", sigma || le24(e_0') || g_1, n_v) is public), and so does the round-10 reviewer's (a restored device adopts
an attacker-funded program built from the public B and G with an earlier birth epoch; its releases expose a later key of
the original address). Round 10 showed that the recovery scan of `PROOF-E2-E2E.md` revision 4 does not discharge
DESC; its discharge is for that note's recovery theorem (Theorem RC of its revision 5, unchecked, not used here). **Birth binding** (the birth descriptor inside the secret
derivation label) is worked out in section 9.7 (revision 9): SP is unchanged, and AC is reached through a coupling, so
Lemmas L', D and the candidate counting of section 9 hold as written.

**Setup events.** B_salt: three owner addresses share a salt, at most N_A^3 2^-257 **under the generation policy W9 of
`PROOF-E2.md` and its premise R**, with N_A the sum of the setup caps (for the F3 leaf, given the Der outputs and the
WOTS computations, each accepted salt is uniform on the values its wallet has not used, by the independence of the
Leaf40 values at distinct candidate inputs and sampling without replacement; `PROOF-E2.md` 4.2 item 1, revision 9). The proof halts at setup if B_salt occurs; outside it
a tweak (sigma, pos) or (sigma, e) names at most m = 2 addresses. B_treeown: two distinct owner tree-hash inputs with
equal outputs, at most N_T'^2 2^-(b+1); under SP a setup event, under AC bounded inside the masked run (section 9.4).

## 3. The auxiliary experiment and the masked run (SP)

### Lemma A (unconditioned coupling). Status: proved.

**Aux.** At setup, sample a table V of owner values, every entry independent and uniform. Sample H uniform. Let H* be H
reprogrammed at the owner points: the top points to f_0 and g_N, (f_i, sigma, i) to f_{i+1}, (g_q, sigma, q) to
g_{q-1}, and the key points to the keys. **Off Good** two coordinates can share an owner point; H* then takes the value
of the coordinate that comes first in a fixed public order of coordinate names (address index, oracle, position). The
record, intent and tree oracles are not reprogrammed. Everyone (owner, adversary, validators) uses H*.

**Claim.** The real experiment and Aux give the same probability to every event X and Good:
Pr_real[X and Good] = Pr_Aux[X and Good], hence Pr_real[X] <= Pr_Aux[X and Good] + Pr[not Good].

*Proof.* Fix the setup data of SP. In the real experiment the owner's values are oracle outputs at the owner points,
computed along the chains from t_alpha. If a candidate table v is injective, the owner points it determines are
pairwise distinct (points of one oracle and one tweak differ in a value field; other points differ in tweak or domain).
So Pr_real[V = v] = N^-Z = Pr_Aux[V = v], and given V = v both oracles are uniform among the functions taking the values
v at those points. Summing over injective v gives the claim, and Pr[not Good] is the same in both experiments. Under SP
all of this is fixed before the first call. QED.

### The masked run (G-run), defined on every branch

Fix independent uniform tables R (one value per point of the top, chain and key oracles) and W(x, s) (one value per
well-formed Hc input x and each s in {0, ..., r_max - 1}), sampled at setup, independent of V and H. For a well-formed
Hc input x, r(x) is the number of distinct owner keys contained in x and s_tau(x) the number of them exposed at tau;
for any other Hc input r(x) = s_tau(x) = 0. **Counter range (review item 3):** outside B_salt, a member field contains
at most m keys (those of the at most m addresses with its salt, at its epoch), so r(x) <= r_max = 64 m = 128 on every
branch; on Good each field contains at most one key and r(x) <= 64 (X4). The masked oracle at time tau is:

- **top, chain and key oracles:** R(x) if x is the owner point of **at least one** coordinate whose point is unexposed at
  tau; otherwise H*(x) (the owner's value at an exposed owner point, H(x) at a non-owner point);
- **record oracle Hc:** W(x, s_tau(x)) if s_tau(x) < r(x); H(x) if s_tau(x) = r(x), which includes every input with no
  owner key and every input that is not well-formed;
- **intent and tree oracles:** H.

The **G-run** is Aux with every non-owner call answered by the masked oracle at the time of the call. The owner's own
evaluations use H*; each owner commitment is c = H(X_o). The rule is defined on every branch, Good or not; nothing
below claims anything about its behaviour off Good beyond the fact that the experiment is well defined (Lemma H needs
the same controlled circuits on every branch). Outside S(tau) the masked oracle equals H* (an input outside S(tau) is
not an owner point of an unexposed coordinate, or is an Hc input with s = r), the hypothesis of Lemma H.

### Lemma H (adaptive hybrid, Good-projected form). Status: proved.

Let omega be all the classical randomness of Aux and the masked run (setup data, V, H, R, W, the owner's random bits);
the adversary's random bits and measurements are purified, so for each fixed omega both runs are pure states. H1 to H3 of
`PROOF-E2.md` 5.2 hold with S_k = S(t_k) and G_k = the masked oracle at t_k: S_k is a function of V, the setup data and
the exposure record, which no call writes (H1); the projector Pi_k reads only call k's input register and those
registers (H2); the release steps and the masked oracle's controlled circuits are the same in every hybrid, R and W are
sampled at setup in every hybrid (H3). So for each omega,
|sqrt(p_H(omega)) - sqrt(p_G(omega))| <= 2 sum_k ||Pi_k phi_k(omega)||. Good is a function of V, part of omega.
Multiply by 1_Good(omega), take the L2 norm over omega, and apply Minkowski's inequality:

    sqrt(Pr_Aux[E and Good]) <= sqrt(Pr_G[E and Good]) + 2 sum_k sqrt( mu_k^Good ),
    mu_k^Good = E_omega[ 1_Good ||Pi_k phi_k(omega)||^2 ] = Pr_G[ Good and call k's measured input is in S(t_k) ].

QED. (T3 of `proof_e2_qrom.py` checks the unprojected form exactly on a toy; the projection is a reweighting of the
same per-omega inequality.)

### Lemma L (revision 3: conditional exchangeability on Good). Status: proved.

*Withdrawn statement (revision 2).* "Given the transcript, the owner values hidden at t_k are independent, uniform, and
independent of every register outside the owner's secret registers." False on non-injective branches (section 1.3,
item 1; X1).

*Revision 4's statement was too broad (round-8 item 2).* Clause (i) of revision 3 and 4 spoke of "the state of every
register outside the owner's secret registers". That includes private registers of the experiment: the oracle tables
H, R, W, the owner's private memory and the simulator's randomness. Those can be correlated with hidden values even on
Good. The reviewer's example: the owner publishes c = H_c(X_K) with K hidden, so the full table H_c, held in a private
register, determines K as the input whose value is c (when c occurs once), while nothing the adversary can read does.
`proof_e2_r7.out` Z2 checks this on an exact toy: the law of (c, every answer) is the same for every K, the law of
(c, H) is not, and given (c, H) the posterior of K is a point mass. The lemma is therefore stated for the adversary's
view, with every private register traced out; that is all Corollary P uses.

*Registers.* The **public classical transcript** tau up to call k: the chain, every release and exposed value, every
published commitment, every classical answer (validators' and relays' calls, recorded in environment registers by
deferred measurement), the exposure record. The **adversary-accessible registers** A: the adversary's work and coin
registers (purified) and its query input and output registers, including call k's input register. Every other
register (V, H, R, W, the intent and tree tables, the owner's private memory and random bits, the simulator's own
randomness) is **private** and is traced out. rho_A(tau, v) denotes the reduced state of A, given tau and V = v, after
tracing out every private register.

*Statement.* Fix a call k and a public transcript tau up to it. Let E(tau) be the coordinates exposed at t_k, v_E their
values, and A(tau) the set of injective tables v with v restricted to E(tau) equal to v_E. Then in the G-run:

- (i) for all v, v' in A(tau), Pr[tau | V = v] = Pr[tau | V = v'] and rho_A(tau, v) = rho_A(tau, v'): the public
  transcript and the adversary-accessible registers have the same joint law for every consistent injective table.
  Nothing is claimed about private registers;
- (ii) hence, given Good and tau, V is uniform on A(tau): the hidden coordinates are a uniform sample **without
  replacement** from the N - |E(tau)| values not exposed, independent of the adversary-accessible state. The
  factorisation that Corollary P needs is, for the Good part of the joint state of (tau, V, A),

      sum_tau p(tau) |tau><tau| (x) Unif(A(tau)) (x) rho_A(tau),

  with rho_A(tau) not depending on the hidden values; in particular the outcome x of measuring call k's input register
  has a law p_k(x | tau) independent of V given tau and Good;
- (iii) in particular a hidden coordinate is uniform on at least N - Z + 1 values, and two hidden coordinates are
  jointly uniform on at least (N - Z + 2)(N - Z + 1) ordered pairs of distinct values.

*Proof.* Fix an injective table v and consider the G-run with V = v. Five facts, one per step of the induction the
reviewer outlined.

1. **Distinct values.** Each point of the top, chain or key oracle is the owner point of at most one coordinate: owner
   points of one oracle and one tweak differ in their value field, and on Good the coordinates at one tweak have
   distinct values. Each member field contains at most one owner key, since keys are distinct. So r(x) <= 64.
2. **Mask slots independent of the hidden assignment.** Define merged tables: W_pt(x) = R(x) if x is an owner point
   and H(x) otherwise; W_c(x, s) = W(x, s) for s < r(x), H(x) for s = r(x), and an extra fresh value for s > r(x).
   For every fixed v these merged tables are uniform and independent (R, W and H are), so their law does not depend
   on v and they can be sampled independently of V. In these terms:
   - a top, chain or key call at x is answered by the owner's value there if x is the owner point of an **exposed**
     coordinate, and by W_pt(x) otherwise. By fact 1, "x is the owner point of an exposed coordinate" depends only on
     exposed values: it is not also the point of a hidden coordinate. (This is exactly where Good is used. Off Good, x
     can be the point of an exposed and of a hidden coordinate, and the answer then depends on the hidden one: item 1.)
     The owner's value at an exposed owner point is itself exposed, since f is upward closed, g downward closed, and a
     key is exposed exactly when its key point is;
   - an Hc call at x reads the slot (x, s_tau(x)), and s_tau(x) counts exposed keys only, so the slot read is a
     function of x and of exposed values;
   - intent and tree calls read tables that are independent of V.
3. **The owner's terminal slot is unread until exposure.** The owner publishes c = H(X_o) = W_c(X_o, r(X_o)). By
   fact 1, r(X_o) is the number of distinct members' keys of X_o, a function of the owner's choice of members, not of
   hidden bits. At the record's creation every key of X_o is hidden (W1 and Lemma K(a)). A call reads the slot
   (X_o, r(X_o)) only once s_tau(X_o) = r(X_o), that is once every key of X_o is exposed. (Off Good this fails: under AC
   the slot index r(X_a) depends on whether b = a, which is item 2.)
4. **Repeated owner inputs are memoized.** If the owner creates two records with identical inputs X_o, both commitments
   are the value of one slot (the owner caches; H is a function). Distinct owner inputs are distinct slots. A repeat is
   one slot, never two fresh values; an accidental equality between distinct owner inputs is impossible, since the
   inputs are distinct strings.
5. **Owner and validator choices read no hidden bits.** The owner's release times, records (members, intents, outpoints)
   and, under AC, creation choices depend on the transcript, the stored commitments, its schedule and its random bits. Its
   other evaluations (chain walks, keys) reach the transcript only through releases, which expose, and commitments
   (fact 3). Validators call the masked oracle.

**The lazy run.** Sample the merged tables, the intent and tree tables and all random bits at setup. Keep a partial table of
drawn coordinates, initially the public ones. At each exposure, draw each newly exposed coordinate uniformly among the
values not yet drawn. At each record creation, draw c uniformly and publish it; when the last key of X_o is exposed,
write c into the slot (X_o, r(X_o)) (for a repeated X_o, the same c). At the end, draw the coordinates never exposed the
same way. Answer every call by the formulas of fact 2.

For each injective v, the G-run given V = v and the lazy run given that its draws produce v have the same joint law
of the public transcript and the adversary-accessible registers (revision 6; revision 5 still said "of transcript and
state" here, check-5 finding 2). By fact 2 the answers are the same functions of the merged tables and of exposed values; by
fact 3, replacing the value of a slot that is unread at publication by an independent fresh value, written into the
slot before its first read, preserves the law; facts 4 and 5 make the owner's and validators' behaviour the same
functions in both runs. Induction over the steps of the run (calls, releases, record creations, block events) carries
the equality of the joint laws. The lazy run's draws are a uniform sample without replacement in some order, so the
table they produce is uniform on injective tables: the lazy run is the G-run conditioned on Good.

In the lazy run, the public transcript and the adversary-accessible registers up to call k are produced by a fixed
process (the adversary's unitaries and the masked-oracle answers of fact 2) from the merged tables, the random bits, the
published c values and the coordinates drawn so far, which are exactly the exposed ones. The coordinates not yet drawn
are, by construction, a uniform sample without replacement from the values not drawn, independent of all of that,
hence of tau and of rho_A. This is (ii), and (i) follows by Bayes' rule, since the prior on Good is uniform on injective
tables. The private registers of the G-run are not covered: in the lazy run the slot (X_o, r(X_o)) receives c only when
the record's last key is exposed, while in the G-run the table H holds c at X_o from the start, so H itself, a private
register, is correlated with the hidden keys (the reviewer's example). The induction compares the laws of (tau, A)
only. (iii) counts: |E(tau)| <= Z - 1 when at least one coordinate is hidden, and <= Z - 2 when two are. QED.

Exhaustive checks (X1, X3, every assignment in a 5- or 6-value domain, adversary reading every point in every phase):
on Good no group of assignments with equal exposed values gives two different view patterns; over all assignments the
item-1 branch and key-alias branches do. Equal patterns mean equal laws of the whole oracle sequence, so the check holds
for every quantum adversary on those toys, not only for the classical reader.

### Corollary P (revision 3: Good-projected per-call mass). Status: proved.

For every call k, mu_k^Good <= eps_S = 64 m 2^-n.

*Proof.* By Lemma L (ii), given Good and tau, the measured input x of call k has the law p_k(x | tau), computed from the
adversary-accessible state rho_A(tau), and is independent of the hidden values; S(t_k) is a function of V and of the
exposure record in tau. So mu_k^Good = sum_tau Pr[tau and Good] sum_x p_k(x | tau) Pr[x in S(t_k) | tau, Good]. Fix x. It is in S only if one of
its value fields equals a hidden coordinate it can match:

- top point (t' || sigma): the t_alpha of at most m addresses;
- chain point (y, sigma, pos): the hidden value at that tweak of at most m addresses;
- key point (sigma, e, f, g): under SP the index i = e - e_0 is fixed by the point, so at most m addresses, each with
  one key point; x is in S only if (f, g) equals that point and at least one of f_i, g_{q(i,0)} is hidden, so the hidden
  component (or both) must match;
- well-formed Hc input: at most 64 member fields, each matching one of at most m hidden keys at its (sigma, e).

So at most 64 m hidden coordinates, each uniform on at least N - Z + 1 values (Lemma L(iii)):
Pr[x in S | tau, Good] <= 64 m / (N - Z + 1). Summing, mu_k^Good <= p_Good 64 m / (N - Z + 1) <= 64 m / N, because
p_Good <= (N - Z + 1) / N. QED. (X3 checks Pr[Good and x in S] <= (matchable hidden coordinates) / N for every point and
phase of its toy, exactly; the largest ratio is 5/324.)

With Lemma H: sqrt(Pr_Aux[E and Good]) <= sqrt(Pr_G[E and Good]) + 2 Q sqrt(eps_S).

### The round-6 counterexample against the masked run

Before a is exposed, the call at (a, y, t) is answered W((a, y, t), 0) for every y. After a is exposed, s rises to 1 at
every (a, y, t), so every column changes, each to a value independent of everything seen: W((a, b, t), 1) when y = b,
H((a, y, t)) otherwise, a slot no earlier call read. No column is distinguished. T1 of `proof_e2_qrom.py` gives the
exact figures (revision 2's joint mask: hit probability 7/12, 37/48, 175/256 against the bound 1/3 or 1/4; the counter
mask: exactly the bound).

## 4. Lemma S' (staged marked search, with segments and withdrawals). Status: proved from Zhandry's bound.

`PROOF-E2.md` 5.3 with two extensions: several "segments" of independent answers before a point opens, and owner inputs
**withdrawn** at or before their opening.

*Setting.* A quantum experiment with Q oracle calls (some classical), randomness rho, and a uniform F: D -> {0,1}^l
independent of rho. Hypotheses:

- **S1' (revision 3, review item 9).** D is fixed by rho. Each x in D has an opening time t(x) and possibly a
  withdrawal time w(x) <= t(x), both classical stopping times decided by rho and the transcript. **If w(x) = t(x), the
  withdrawal is processed first**, so a withdrawn point is never open and not withdrawn. (Revision 2 required
  w(x) < t(x); under AC the chosen leaf is withdrawn at creation, which is also its opening, section 9.4.)
- **S2'.** No advice depends on F.
- **S3'.** Before t(x), and from w(x) on, every answer at x and every other use of x is computed from rho (any number of
  segment values). From t(x) on, if x is not withdrawn, calls at x are answered by F(x), and F(x) is used nowhere else.
- **S4'.** T(x) has |T(x)| <= lambda 2^l (an integer), is computed at t(x) from the transcript and rho, and never
  changes.
- **S5'.** The experiment is unitaries and computational-basis steps, runnable coherently from rho with oracle access to
  F at open points.

*Claim.* The probability that some classical call at an open, non-withdrawn x returns F(x) in T(x) is at most
8 (Q + 1)^2 lambda.

*Proof.* Reduce to distinguishing b: D -> {0,1} with independent Bernoulli(lambda) values from b = 0, which has
advantage at most 8 lambda q^2 with q calls (Zhandry, "Secure identity-based encryption in the quantum random oracle
model", CRYPTO 2012, restated as Theorem 7.2 of Zhandry, "How to Construct Quantum Random Functions", ECCC TR12-140,
in the form 2 lambda d^2 with d = 2q; the marked-search form used by Hulsing, Rijneveld and Song, PKC 2016). The distinguisher samples rho and
r1(x) uniform in [0, lambda 2^l), r2(x), r3(x). When x opens **and is not withdrawn**, it sets u_1(x) = element r2(x)
of T(x) if r1(x) < |T(x)|, else element r3(x) of the complement, and u_0(x) = element r3(x) of the complement; it
answers F_b(x) = u_{b(x)}(x). Each value has probability 2^-l given T(x), independently for each x, and T(x) is fixed
before F_b(x) is used (S4'), so by induction over openings the run with F_b has the law of the run with F when b is
Bernoulli(lambda). Unopened and withdrawn points, including points withdrawn at their opening time, never touch b
(S3' and the ordering in S1'). With b = 0, u_0(x) is outside T(x), so the event never happens. The distinguisher
outputs 1 when a classical call at an open, non-withdrawn x has b(x) = 1, which every success implies.

**One call to b per call to F.** For a superposition call: (1) y ^= u_0(x); (2) a Hadamard transform on the l-bit
response register turns XOR by b(x) d(x), d(x) = u_0(x) ^ u_1(x), into the phase (-1)^(b(x) (k . d(x))); (3) one
standard call to b on an ancilla prepared in |+> or |-> according to k . d(x) produces that phase (phase kickback),
then the ancilla returns to |0>; (4) undo the Hadamard transform. For unopened or withdrawn x, d(x) = 0. T4 of
`proof_e2_qrom.py` verifies this on every basis input. The review accepted the construction. QED.

## 5. Proof of Theorem 1-Q

### 5.1 From the real run to the masked run

Split BAD into BAD_fb (a spend through a leaf under the owner's B without a valid owner signature) and BAD_rest. In the
real experiment Pr[BAD_fb] <= Adv_fb^Q (the forger samples E2's values itself; the fallback leaves' oracles are
separate). Halt at setup on B_salt. By Lemma A,

    Pr_real[BAD_rest and not Fork_P] <= Pr[not Good] + Pr[B_salt] + Pr[B_treeown] + Pr_Aux[E'' and Good],
    E'' = BAD_rest and not Fork_P and not B_treeown,

and E'' is decided by a final measurement of classical registers: BAD_rest by the final chain and the owner's records
and releases, Fork_P by the final chain, the signer's header views and the publications and verdicts of the
transcript (`PROOF-E2.md` 2.2, revision 15). **Why Fork_P (revision 13, external review round 14).** Revisions 9 to 12
put the semantic Fork in E''. Its creation bodies are the first **valid** published ones, and validity is computed by
honest validators from oracle answers; in Aux and in the G-run those answers are reprogrammed or masked, so the same
classical record can carry a different semantic Fork in each run, and a premise on the real ledger (TD, or TV with CB)
says nothing about the masked run. Fork_P is a fixed function of the classical transcript in every run, each run's
own verdicts included, so Lemma A and Lemma H transfer it unchanged. Only at the end is it compared with Fork, on real
traces, by Lemma FP. By Lemma H and Corollary P,

    Pr_Aux[E'' and Good] <= ( sqrt(Pr_G[E'' and Good]) + 2 Q sqrt(eps_S) )^2.

It remains to show Pr_G[E'' and Good] <= eps_G.

### 5.2 Five events in the G-run on Good, and their bounds

Each bound below is for the event and Good. Lemma S' is applied to the G-run conditioned on Good: rho then carries V
drawn uniformly from injective tables, and F = H on D is still uniform and independent of rho, since H is independent
of V. A bound on the conditioned probability is also a bound on Pr[event and Good].

- **(a) A classical call inside the hidden set.** Some classical call (a validator's, a relay's, or the call that the
  convention attaches to each chain value the adversary outputs) has its input in S at its time. Its input is a
  function of the transcript and of the state, independent of the hidden values given Good and the transcript
  (Lemma L), so by Corollary P's computation **Pr <= Q eps_S = 64 m Q 2^-n**.
- **(b) Chain second preimage.** A classical call at a non-owner chain point x = (y, sigma, pos) returns an owner chain
  value at the next position for an address with salt sigma. Lemma S' with D = every non-owner point of Step_f and
  Step_g (fixed by V under SP), t(x) = 0, no withdrawals, T(x) = the at most m owner values at the next position
  (fixed from V, independent of H on D). Non-owner points are never in S, so the masked oracle is H there (S3').
  **Pr <= 8 (Q + 1)^2 m 2^-n.** A real attack has the same shape (up to the constant 8): after a release, a Grover search for another preimage of the
  released g at the next position (`PROOF-E2.md` 5.4).
- **(c) Record search.** A classical call at a non-owner well-formed Hc input X, every owner key of which is exposed,
  returns an element of T_P(X) (revision 13: the release-frozen targets of `PROOF-E2.md` 2.2, revision 15, the union
  over X's owner-key fields of the commitments below ordinal 6,553 in the bodies P_{rho_g}(h), each stored at tau_g;
  |T_P(X)| <= 64 N_e on Good on every transcript, by truncation; revisions 7 to 12 used T*(X) of Lemma C). (Revision
  14, round 15: truncation gives at most 6,553 ordinals per height, hence at most N_e = 943,632 per owner identity a
  field equals, on every transcript; the total 64 N_e = 60,392,448 also uses **one owner identity per field**, which
  holds on Good here and on Good' in 9.4, and outside B_coll in the classical proof; `PROOF-E2.md` 2.2.)
  **Revision 13:** S4' holds for T(x) = T_P(X) on every run with no premise: P_{rho_g} reads the signer's header view at
  tau_g and the publications and verdicts strictly before tau_g <= t(X), so T_P(X) is a function of rho and of the
  classical transcript before t(X), in which F(X) has not been used. **Revision 14 (external review round 15)
  narrows the next sentence**, which revision 13 wrote as "validators' verdicts before t(X) at points of D are answered
  W(x, s), part of rho, so they are rho-measurable as well": before X opens, **another input Y of D may already be
  open**, and a validator's call at Y is then answered F(Y), so an earlier verdict can depend on F(Y) and need not be
  rho-measurable. What S4' needs, and what the construction gives, is narrower: (i) **the verdict is in the recorded
  classical history** before t(X) (honest verdicts are classical outputs of the transcript; P_{rho_g} reads only those
  given strictly before tau_g <= t(X)); and (ii) **the target is fixed before F(X) is used**: a validator's call at X
  before t(X) is answered W(X, s), part of rho (S3'), and from t(X) on T_P(X) no longer changes. T_P(X) is therefore a
  function of rho and of the transcript before t(X), which may itself depend on F(Y) for inputs Y opened earlier;
  the distinguisher of Lemma S' allows exactly this, since it fixes T(x) at t(x) and samples F_b(x) after it, by
  induction over openings. The text below, written for T*(X), is kept;
  it is what T_P(X) equals on real traces in LP0 (Lemma FP). Lemma S' with D = every well-formed Hc input
  containing at least one owner key (fixed by V); rho = V, W(x, s) for s < r(x), and everything else; t(x) = the
  exposure of the last owner key in x; each owner record input X_o withdrawn at the record's creation, before it opens
  (W1 makes its keys hidden then), with c drawn from rho (fact 3 of Lemma L gives this the G-run's law on Good). S3':
  before t(x) the G-run answers W(x, s), part of rho, afterwards H(x) = F(x). S4': T*(X) is the union over X's owner
  keys a of the commitments with ordinal below 6,553 in the **creation bodies** of the headers that View(tau_g(a))
  holds at heights of a's epoch (revision 7, round 9: the actual bodies of the authenticated headers, fixed before
  tau_g(a) whether or not anyone checked them, not record contents the signer is assumed to know). A creation body is
  the body of the first **valid** block with that header **published** strictly before tau_g(a) (strictly: second part of
  revision 13, as `PROOF-E2.md` 2.2 now states), that is, delivered to an
  honest party (revision 8; "valid" since revision 9, round 10; `PROOF-E2.md` revision 11, 2.2), so it is part of the
  public classical transcript before tau_g(a) <= t(X), in which F(X) has not been used; computing T*(X) touches no
  adversary register. The validity verdicts are classical outputs of honest validators; a validator's call at a point
  of D before its opening is answered W(x, s), part of rho (S3'), so the verdicts, and T*(X), are functions of rho
  and the transcript before t(X), as S4' needs. (Revision 7 said "blocks are classical objects", which let
  a body held only in the adversary's registers, possibly never measured, count; that body is not a function of the
  transcript, and S4' needs one. Under revision 8 such a body gives a placeholder, which is Fork if the final chain has
  a block there; check 6, finding 11.) Which published block is the creation body is fixed by the transcript before
  t(X) only under premise TD of `PROOF-E2.md` 2.2 (revision 14, after external review round 13: TV and AVT do not
  suffice when an earlier candidate's verdict is pending), so T*(X) is a function of that transcript only under TD, or TV with CB. Revision 12's sentence, kept for the
  record: "so this item, and Theorems 1-Q and 1-Q', are conditional on TD". It is withdrawn as a statement about this
  item and the theorems (second part of revision 13, internal check 11 finding 3): since revision 13 the item reads
  T_P(X), which needs no premise, and section 0 states both theorems for Fork_P with no ledger premise; TD, or TV with
  CB, enters only through LP0 in Lemma FP. For T*(X), TV with CB serves equally (`PROOF-E2.md` 2.2, second part of revision 14): T(X) is then read from the
  transcript-only procedure P there (the earliest candidate with a public positive verdict on the established prefix),
  which is a function of the transcript and rho before t(X) on every run and equals T*(X) under either premise. |T*(X)|
  <= 64 N_e, the count of revision 6. **Pr <= 8 (Q + 1)^2 64 N_e 2^-320.**
- **(d) Tree search (under SP).** A classical call at a non-owner tree-hash input returns an owner tree node value.
  Lemma S' with D = every tree-hash input except the owner's (fixed at setup), t(x) = 0, T = the at most N_T' owner node
  values (computed at setup from H at the owner's own inputs, outside D). **Pr <= 8 (Q + 1)^2 N_T' 2^-b.**
- **(e) Intent collision.** Two distinct templates evaluated **classically** under HI (by the owner, a validator or a
  relay) have equal intents. The G-run conditioned on Good, with HI as its only external oracle (everything else,
  including V uniform on injective tables, simulated inefficiently), is a quantum algorithm making at most q = Q + N_I
  calls to HI; when the event happens it outputs the two recorded templates. **Pr <= 632 (Q + N_I + 1)^3 2^-512**
  (revision 5; revision 4 had 216 (Q + N_I + 2)^3 2^-512, see below).

**The constant (revision 5: derived from the published statements; round-8 item 8).** Revision 4 cited the constant
216 "through the reviewer" and gave the wrong title for Theorem 7.3. The sources, which we read (ECCC TR12-140 in its
original version; arXiv 1312.1027v3, the preprint of the QIC paper; theorem numbers may differ in other versions):

1. Zhandry, "How to Construct Quantum Random Functions" (FOCS 2012; ECCC TR12-140, also ePrint 2012/182), section 7.
   Theorem 7.3: if every 2q-point marginal of a family E_r is a polynomial of degree at most d in 1/r, a q-query
   algorithm distinguishes E_r from E_infinity with advantage at most pi^2 d^3 / (3r). Corollary 7.5 applies it to
   small-range distributions SR_r with d = 2q: advantage at most l(q) / r with l(q) = pi^2 (2q)^3 / 3 = (8 pi^2 / 3) q^3
   = 26.32 q^3 < 27 q^3. (Theorem 7.2 of the same section, the polynomial-degree bound 2 lambda d^2 recalled from
   Zhandry, "Secure identity-based encryption in the quantum random oracle model", CRYPTO 2012, is the source of the
   Bernoulli bound 8 lambda q^2 of Lemma S'. Revision 4 gave this CRYPTO 2012 title to Theorem 7.3; that was wrong.)
2. Zhandry, "A note on the quantum collision and set equality problems" (Quantum Information and Computation 15(7&8),
   pages 557-567, 2015; preprint arXiv 1312.1027, versions v1 to v3 of 4, 8 and 11 December 2013). **What we read is
   the arXiv v3 preprint**, whose Theorem 3.1 says: a q-query algorithm finds a collision in a random function
   [M] -> [N] with probability at most C (q + 1)^3 / N. Its proof, with C' = 8 pi^2 / 3 the constant of step 1 (its
   Lemmas 3.2 and 3.3):
   - M = N (its 3.1): finding a collision distinguishes a random function from a random permutation, and **two
     verification queries** check the output, so Pr <= C' (q + 2)^3 / N < 27 (q + 2)^3 / N; M = 2N (its 3.2) gives the
     same. This is the round-8 reviewer's 27 (q + 2)^3 / N. With (q + 2)^3 <= 8 (q + 1)^3 for q >= 0 (because
     q + 2 <= 2 (q + 1)) it gives 216 (q + 1)^3 / N, the round-6 form.
   - M = 2^l N (its 3.3, the case of the intent oracle, whose domain, templates of any length, is far larger than
     its 2^512 outputs): a hybrid over l small-range steps, each simulated with two queries per query (2q + 2 with the
     check), gives Pr < 8 C' (q + 1)^3 / N + 16 C' (q + 1)^3 / N = 24 C' (q + 1)^3 / N = 64 pi^2 (q + 1)^3 / N
     < 632 (q + 1)^3 / N; a general M is rounded up to a power of two times N (its 3.4).
   - **The published version (revision 7, round 9).** By the round-9 reviewer's reading, the 2015 journal version
     states the result as Theorem 7 and treats a general domain in its section 3.2 differently: enlarge the range to
     K N, simulate the projection from [K N] to [N] with one query and a uniform ancilla, and let K cancel. That keeps
     C' (q + 2)^3 / N < 27 (q + 2)^3 / N **for every domain**. We could not read the journal version: the publisher's
     page (Rinton Press, DOI 10.26421/QIC15.7-8-2) serves the full text to subscribers only, and we did not try to get
     around that. So this paragraph rests on the reviewer's reading, and its theorem and section numbers are theirs.

So for HI, with q = Q + N_I calls, **Pr <= 632 (Q + N_I + 1)^3 2^-512**, kept as a conservative bound. **Decision and
correction (revision 7).** Revisions 5 and 6 said that 27 (q + 2)^3 / N is what "the published proof" gives "for
M <= 2N, not for HI's domain". That is wrong for the published version, which keeps 27 (q + 2)^3 / N for general
domains by the range enlargement above (round 9); it describes only the arXiv v3 argument, and even there it is a
limit of that argument, not of the result. 632 (q + 1)^3 / N is nevertheless valid by the arXiv v3 argument, which we
read, and it is implied by the published theorem as well, since 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3 for every
q >= 0. So 632 stays, as the conservative choice that holds under either reading; adopting 27 (q + 2)^3 would move no
displayed figure (`proof_e2_r9.out` N6). Revision 4's 216 (q + 2)^3 / N is also implied by the published theorem
(27 (q + 2)^3 <= 216 (q + 2)^3), but it was not derived from a source we read, so it is not reinstated. Nothing else
changes: recomputed with 632 (Q + N_I + 1)^3, every
displayed D40 row is the same to four decimals (`proof_e2_r7.out` Z6, which also prints the rows with 216 (q + 2)^3 and
27 (q + 2)^3), and the intent term alone reaches one only at Q = 2^167.57. With any C <= 2^60 every verdict is still
unchanged (X8).

**Revision 6: both sources read for these steps.** The fifth AI check (`PROOF-E2-CHECK5.md`, finding 8) extracted
arXiv 1312.1027 independently and found its section 3.3 ending with "epsilon < 24 C'(q + 1)^3 / N", as used above,
but could not open the ECCC report. For revision 6 we read the PDF served at the ECCC report page (TR12-140, page 11):
Theorem 7.3 gives "pi^2 d^3 / 3r-close" and Corollary 7.5 "l(q)/r-close, where l(q) = pi^2 (2q)^3 / 3 < 27 q^3", so
C' = l(q) / q^3 = 8 pi^2 / 3 = 26.32 as used (`proof_e2_r8.out` R8). The proofs themselves were not re-checked line by
line.

The sum is eps_G.

### 5.3 Case analysis in the G-run

Assume, in the G-run, BAD_rest, not Fork_P (revision 13; computed from the G-run's own transcript), Good, not
B_treeown, and none of (a) to (e). Take the BAD spend tx in `C_inf`
at height s, spending owner coin op at address alpha, in a block created at tau_b. Its validators make classical calls
at times tau_v > tau_b, and the adversary first output its witness at tau_w < tau_b.

1. **Tree.** Walk the validator's tree evaluations down from the program. At each node the output equals an owner node
   value. If the input differs from the owner's input at that node, it is either another owner input with that output
   (B_treeown) or a non-owner input returning an owner value (d). So the opening is the owner's own: a leaf under B
   (then the spend is BAD_fb) or the hash-path leaf with S_alpha and B_alpha. In format O the literal S equals S_alpha;
   in formats D32 and D40 the reconstructed S' does. The salt and the anchors F, G are alpha's.
2. **Chains.** Let y be the validator's f-walk from the witness value at position i up to F. If y_i != f_i, let j* be
   the last position with y_{j*} != f_{j*}. The call at (y_{j*}, sigma, j*) returned f_{j*+1}. That point is a
   non-owner point (event (b)); an exposed owner point of another address with this salt (two equal owner values at one
   tweak: excluded by Good); or an unexposed owner point (a classical call in S: event (a)). So the f value is f_i, and
   likewise the g value is g_{q(i,j)}.
3. **Exposure.** By the convention, the adversary called Step at (f_i, sigma, i) and (g_{q(i,j)}, sigma, q(i,j)) at
   tau_w. Outside (a) both points were exposed then, so (alpha, i, j) was computable at tau_w.
4. **Key.** The validator's Hk call is at alpha's key point, exposed, so it returns kappa_{alpha,e}. The record input X
   it computes (V7) contains (kappa_{alpha,e}, sigma_alpha, e, op) and I(tx). If some owner key in X is hidden at
   tau_v, the validator's Hc call is in S: event (a). Otherwise the answer is H(X), or c if X is an owner input.
5. **Case A: X is an owner record input X_o** with intent I_o. Then I(tx) = I_o.
   - A1: (alpha, e) was released at a level >= j. Then (I_o, j) is authorised, and tx = tx_o(I_o, j) unless the
     validator's template differs from the owner's stored one with the same intent: event (e). Not BAD.
   - A2: otherwise. As in `PROOF-E2.md` 4.3 step 5, a release rho_2 of an epoch e_2 > e precedes tau_w, the spend's
     height satisfies floor(s / P) = e + 1 <= e_2 in a block created after tau_2, and Lemma T(ii) gives a height
     <= (e_2 + 1) P - 1 at which that block, created after tau_2, is neither a placeholder nor a candidate published
     strictly before tau_2, so it differs from the P_{rho_2} view: Fork_P(rho_2) (revision 13; revisions 7 to 12 used
     F1 and Fork(rho_2)).
6. **Case B: X is not an owner input.** Every owner key in X is exposed at tau_v and X contains alpha's key, so X is in
   D_c, open and not withdrawn, and the answer is H(X). rho_g(alpha, e) exists by step 3 and Lemma K(a).
   - B1: `C_inf` and the P_{rho_g} view agree at h_r, that is, `C_inf`'s block at h_r is the checked header with the
     body P_{rho_g}(h_r) (revision 13; revisions 9 to 12: View(tau_g) with its creation body). Then H(X), the
     commitment that tx's pointer names, sits in that body at an ordinal below 6,553 (the record-size rule, which reads
     no oracle, holds for the blocks of `C_inf` in the G-run), so it is in T_P(X), and the validator's classical call is
     event (c), whose target set is fixed before the opening on every run (5.2 (c)).
   - B2: they differ at h_r (another header, the same header with another body, or a placeholder). That is
     Fork_P(rho_g), by definition.

Every case contradicts the assumption. So Pr_G[E'' and Good] <= eps_G, and the theorem follows from 5.1, in the form
Pr_real[BAD and not Fork_P] <= B(Q). On real traces in LP, not Fork and not Fork_P coincide (Lemma FP of `PROOF-E2.md`
2.2), so Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q); the oracle is never conditioned on a ledger
premise. The only releases used are rho_2 (A2) and rho_g (B2), both at alpha, so Fork_P may be replaced by Fork_P,alpha
for coins of alpha.
The case analysis is classical and the same as in `PROOF-E2.md` 4.3. Nothing rewinds the adversary, measures its state
or extracts from it. As there (revision 9), no step uses the signer's inclusion proof: a false claimed owner inclusion
leaves this bound unchanged and only makes the owner's own pointer fail (a freeze that burns the epoch and can force
the fallback); Fork is not narrowed.

## 6. The 128-bit target

**Per-query criterion (revision 3, review item 10).** At a stated population budget, with B(Q) the whole bound of
Theorem 1-Q or 1-Q' (constants included, Adv_fb^Q excluded as a parameter), "128 bits met" means

    B(Q) / Q <= 2^-128   for every Q with 1 <= Q <= 2^128.

At Q = 1 this requires every constant to be at most about 2^-128; at Q = 2^128 it requires B(2^128) <= 1.

**The maximum is at an endpoint, exactly (revision 4; argument from `PROOF-E2-CHECK4.md` finding 7).** Write
Q = 2^t. A function g(t) > 0 is log-convex if log g is convex. Every e^{ct} is log-convex; sums and products of
log-convex functions are log-convex; so are positive powers (sqrt, squaring scale log g); constants are log-convex.
eps_G(Q) and eps_G'(Q) are polynomials in Q with nonnegative coefficients ((Q + 1)^2 and (Q + N_I + 1)^3 expand with
nonnegative coefficients), hence sums of terms c Q^k = c e^{k t ln 2}: log-convex. Then sqrt(eps_G), 2 Q sqrt(eps_S),
their sum, its square, the added constants, and the product with 1 / Q = e^{-t ln 2} are log-convex. So log2(B(Q) / Q)
is convex in t on [0, 128], and a convex function on an interval takes its maximum at an endpoint: the criterion is
exactly B(1) <= 2^-128 and B(2^128) <= 1. X7's grid (step 1/64) agrees on every row: the maximum is at Q = 1 when a
constant dominates (e.g. B_salt = 2^-137 at budget II) and at Q = 2^128 otherwise; `proof_e2_r6.out` Y4 checks
convexity numerically on every row. The bound limits success probability for a given number of oracle calls; it is
not a lower bound on the cost of every attack.

| Deployment (all n_v = 40 unless stated) | crossover of the displayed bound, budget I / II | bound at Q = 2^128 | max log2(B(Q)/Q), I / II | verdict |
|---|---|---|---|---|
| E2's own terms, SP | 2^145.57 / 2^145.57 | 2^-35.15 | -161.0 / -137.0 | met |
| E2's own terms, AC, two chains | 2^145.53 / 2^145.53 | 2^-35.06 | -161.0 / -137.0 | met |
| E2's own terms, AC, one chain | 2^142.78 / 2^138.985 | 2^-29.55 / 2^-21.97 | -157.6 / -137.0 | met |
| D40 (b = 320), SP | 2^140.4993 / 2^136.5000 | 2^-24.9986 / 2^-17.0000 | -153.0 / -137.0 | met for this theorem's terms |
| D40, AC, two chains | 2^140.4980 / 2^136.4999 | 2^-24.9959 / 2^-16.9998 | -153.0 / -137.0 | met for this theorem's terms |
| **D40, AC, one chain (low-cost row)** | **2^140.2646 / 2^136.2652** | **2^-24.5292 / 2^-16.5303** | -152.5 / -137.0 | met for this theorem's terms |
| Formats O, D32 (b = 256), any model | 2^108.50 / 2^104.50 | above 1 | -89.0 / -81.0 | not met |
| n_v = 32, any model or format | at most 2^123.27 | above 1 | -118.5 or above | not met |

- **n_v = 32: not met.** E2's own terms reach one at 2^123.27 (SP), 2^118.49 (AC, two chains), 2^111.00 / 2^107.00
  (AC, one chain), set by the hiding and chain terms; under AC the constant Pr[not Good'] is also above 2^-128
  (2^-125 / 2^-109). No bound of this shape reaches 2^128 with 256-bit hidden values.
- **n_v = 40, E2's own terms: met** under SP and AC. The record term sets the two-chain crossover; the candidate-leaf
  mass N_A 2^-n sets the one-chain one.
- **The tree term:** formats O and D32 (b = 256) fail at 2^108.50 / 2^104.50, inherited from the output type. The
  vulnerability is real: a generic multi-target quantum search against the owner nodes an attacker can target costs
  about sqrt(2^b / N_T) queries for N_T such nodes (`PROOF-E2.md` 5.5), about 2^110 at 2^36 nodes for b = 256. It does
  not match the displayed crossover exactly (revision 5, round-8 item 9; revision 4 said "matches"): the term counts
  N_T' tree-hash evaluations, discarded generation candidates included, which are not targets, and its constant 8
  alone puts the crossover 1.5 bits below the attack estimate (`proof_e2_r7.out` Z8). Format D40 (b = 320) meets the criterion for every term of
  this theorem, under SP and under AC, with one or two chains.
- **End to end: not established.** Adv_fb^Q is a parameter here; `PROOF-E2-E2E.md` specifies a hash-based fallback
  (F3) whose security is a sketch; the wallet seed's multi-target search (about 2^112 at 2^32 untweaked wallets with
  256-bit seeds) is excluded here (W6) and treated there (W6', Lemma W, proved in draft); Fork is excluded and not
  bounded; format D needs a new witness version; the B_salt figure rests on the wallet's salt-generation policy W9,
  premise R (distinct candidate root inputs, chosen on the owner side) and the choice rule W10 (`PROOF-E2.md` 1.6,
  4.2 item 1); revision 3 was checked by an AI agent, revision 4 by the round-8 external reviewer, revision 5 by
  another AI agent (`PROOF-E2-CHECK5.md`), revision 6 by no one, and no human has reviewed any of it.
- **Lemma S' simulated naively** (two calls to b per call): E2's own terms (SP, n_v = 40) reach one at 2^144.58
  instead of 2^145.57, still above 2^128 (`proof_e2_qrom.out` B).

## 7. Optional design changes (not adopted)

### 7.1 The whole of B as the salt

If sigma is the whole of B (32 bytes in formats O and D32, 40 in D40) instead of its first 16 bytes: two addresses
with the same salt have the same B, which is B_treeown, so m = 1 and B_salt disappears (with it the salt-generation
assumption of review item 8). E2's own terms at Q = 2^64 become 2^-163.2 at both budgets (`proof_e2_qrom.out` B).
Nothing changes on chain; at n_v = 40 with a 40-byte salt the chain step absorbs 90 bytes and the key 131 bytes, both
below SHAKE256's 136-byte rate. At n_v = 32 it does not fit one SHA-256 compression.

### 7.2 Whole-B salt plus an explicit epoch index (the reviewer's suggestion). Status: sketch.

**The change.** Use the whole-B salt and add the relative index i = e - e_0 (2 bytes, i < 1,024) to the key input and
to every record member field:

    kappa_{alpha,i} = SH("SE2/key", B || le24(e_0 + i) || le16(i) || f_i || g_{q(i,0)}, n_v)
    member field    = kappa || B || le24(e) || le16(e - e_0) || op

No witness bytes: validators know e (from the height) and e_0 (from S), so they compute i. At D40 with two chains the key
input is 1 + 7 + 40 + 3 + 2 + 40 + 40 = 133 bytes, still one Keccak-f call; a member field is 121 bytes instead of 95.

**What it removes, if proved.**
- **Most of the injectivity event, not all of it (revision 5, round-8 item 10).** Outside B-root collisions every
  owner tweak of the chain, key and record oracles names one coordinate: a chain tweak (B, pos) one chain value, a key
  point (B, e', i, f, g) one candidate identity, a member field (kappa, B, e', i) at most one identity, whatever the
  values. Equal values at different tweaks of those oracles can no longer alias, and Lemma A would hold given distinct
  B roots. **The candidate leaf inputs are not tweaked by B:** a hash-path leaf input is (0xC6, F || G || e_0 || pcode),
  so two addresses with (F_a, G_a) = (F_b, G_b) (two chains), or G_a = G_b (one chain), have overlapping candidate leaf
  sets C_a, C_b. Under AC, with a created and b not, a tree call at a candidate leaf of a is then also masked for b,
  and its answer depends on b's hidden prefix: the item-1 pattern again (`proof_e2_r7.out` Z7: an answer other than
  l_a implies G_b = G_a, posterior 1). Revision 4 said the unconditional Lemma L and L' arguments "would become valid
  on every branch"; that overstated it. The variant must keep a **prefix-collision event** B_pref (two addresses with
  equal candidate-leaf prefixes): Pr[B_pref] <= N_A^2 2^-(2n+1) with two chains and N_A^2 2^-(n+1) with one (at
  n_v = 40: 2^-561 and 2^-241 at budget II), or put B into the leaf hash (a further change, not analysed). With B_pref
  kept, the Lemma L and L' arguments would be needed on the complement of B_pref only. X9 checks the chain, key and
  record part on both toys: over **all** assignments the reviewer's AC counterexample and the SP toy with one address
  per tweak leak in no group, and r <= 1 per field; X9 has no leaf component, Z7 does.
- **The factor L** in eps_S' (a field contains at most one identity) and the factor m (one address per salt):
  eps_S' = max(64 2^-n, N_A 2^-2n) with two chains, max(64 2^-n, N_A 2^-n) with one.
- **The constants** Pr[not Good'] (J^2 2^-(n+1)) and Pr[B_salt], replaced by the much smaller Pr[B_pref].

**What it does not change.** The headline figures. D40 two chains stays at 2^140.50 / 2^136.50 (the tree term
dominates) and D40 one chain at 2^140.26 / 2^136.27, because the one-chain loss comes from the candidate-leaf mass
N_A 2^-n, not from L. n_v = 32 stays below 2^128 (2^123.77 with two chains). X7 (d) prints every row. Its value is a
simpler and more robust proof, not a better number. (Putting B into the leaf hash of format D would remove the factor
N_A from the leaf mass; that is a further change, not analysed.)

**What would need proving before adoption.**
1. The specification: key input, member-field layout, the new well-formed record lengths (member n_v + 40 + 3 + 2 + 36
   bytes), V7 computing i, and the hash-block budgets for every format.
2. Lemma A without Good, given distinct B roots (a tree event, already inside B_treeown).
3. Lemma L and L' on every branch, Corollaries P and P' with m = 1 and no L.
4. Lemma D and the masked run on leaves still need disjoint candidate-leaf sets, i.e. distinct (F, G) or G prefixes:
   the event B_pref above, N_A^2 2^-(2n+1) or N_A^2 2^-(n+1), unless the leaf hash also takes B.
5. The classical theorem's counterpart in `PROOF-E2.md`.

Until then the main construction and every statement above stay as in sections 0 to 6.

## 8. Relation to the classical proof

This file does not use the classical experiments of `PROOF-E2.md` 4.1 (revision 4's lazy experiment G' and its Fact
G, withdrawn; revision 5's stopped experiment G_det and its Fact D), nor its event B_pre. Its own coupling is Lemma A on
the event Good. (Revision 2's sentence "B_pre is paid once and runs after it are discarded" described G' loosely; it was
deleted in revision 3. `PROOF-E2.md` revision 5 still cited it; revision 6 corrects that.) The two proofs share the
specification, the ledger, BAD, Fork, the wallet rules and Lemmas K(a), T, C and Ret. A classical adversary is a special
case of the quantum one, so Theorem 1-Q also bounds classical attacks, in its quadratic form and independently of the
classical proof.

## 9. Theorem 1-Q': addresses created adaptively (assumption AC)

Status: proved in this draft (revision 3 repairs Lemma L' and Lemma D); checked once by an AI agent
(`PROOF-E2-CHECK4.md`), not by a human. The owner follows Pi (W0 to W10); AC's rule that creation choices read no
hidden bits is W10 of `PROOF-E2.md`, and B_salt rests on W9.

### 9.1 What changes

Under AC the chain tops and chain values depend only on (t_alpha, sigma_alpha, Lambda_alpha), fixed at setup, so they
are programmed at setup as in Lemma A. Three owner objects are fixed only at creation: the epoch keys (the key point
holds le24(e_0 + i)), the leaf script S_alpha (it holds e_0 and pcode), and the root. Programming any of them at
creation would not be sound: an earlier superposition call may already have touched the point that the owner then
chooses. The proof programs nothing after setup: it masks, from setup, every point the owner might later choose.

### 9.2 Candidates and the event Good'

- **Candidate keys.** For an address alpha, an absolute epoch e' < 2^24 and an index i < L with i <= e', the
  **candidate key point** is (sigma_alpha || le24(e') || f_i || g_{q(i,0)}) (one chain: without f_i), and
  (alpha, e', i) is a **candidate identity**, with output U(alpha, e', i). After creation the key of (alpha, e) is the
  output of the identity (alpha, e, e - e_0); the other identities are never used by the owner.
- **The table and Good' (revision 3, review item 2).** V lists t_alpha, the chain values and **every candidate output**
  U(alpha, e', i): J coordinates, J <= N_A 2^24 L + N_A K. Good' is the event that V is injective. Revision 2 required
  distinct chain values only, and the reviewer's counterexample (section 1.3) lives exactly on the branch it left out:
  b = U(alpha, e', L - 1) equal to the chosen a = U(alpha, e', L - 2). Bound: Pr[not Good'] < J^2 2^-(n+1); at
  n_v = 40, J < 2^66.0 (budget I) and < 2^74.0 (budget II), so Pr[not Good'] < 2^-189 and < 2^-173 (X6, the reviewer's
  figures). At n_v = 32 it is 2^-125 and 2^-109.
- **Aux' and Lemma A' (status: proved).** As Aux, with H* reprogrammed at every candidate key point to its output (off
  Good', ties by the fixed order of section 3). The real experiment and Aux' give the same probability to every event and
  Good': on an injective table the programmed points are pairwise distinct (they differ in e', or in i and hence in f_i
  or g_{q(i,0)}), every programmed point is fixed at setup by (t_alpha, sigma_alpha, Lambda_alpha), and both experiments
  are uniform among the functions with those values at those points.
- **Exposure of an identity.** (alpha, e', i) is exposed when its key point is, that is when f_i and g_{q(i,0)} are
  computable (one chain: g_{q(i,0)}); otherwise hidden. A member field (kappa', sigma', e') **contains** (alpha, e', i)
  if kappa' = U(alpha, e', i) and sigma' = sigma_alpha. r(x) counts the identities contained in x, s_tau(x) those exposed.
- **Counter range (review item 3).** Off Good' a field can contain up to m L identities (all those of the at most m
  addresses with its salt at its epoch, one per index), so r(x) <= r_max = 64 m L = 130,944 on every branch outside
  B_salt, and W(x, s) is sampled for s < r_max. On Good' a field contains at most one identity and r(x) <= 64. X4 shows
  both on the toy (r = 2 off Good', 1 on it).
- **Candidate leaf inputs.** Those of alpha, C_alpha, are the leaf inputs with leaf version 0xC6 and a script of
  2 n_v + 4 bytes beginning with F_alpha || G_alpha (one chain: n_v + 4 bytes beginning with G_alpha). The chosen one is
  c*_alpha = (0xC6, S_alpha). F_alpha and G_alpha are exposed at alpha's creation.

### 9.3 The masked run under AC

The hidden set S'(tau): the unexposed top and chain points; every unexposed candidate key point; every well-formed Hc
input that contains a hidden identity; every candidate leaf input of an address not yet created. The masked oracle
answers R at a point that belongs to the first, second or fourth kind for **at least one** coordinate or address (the
rule on every branch); W(x, s_tau(x)) or H(x) on Hc as in section 3, with the counter over identities; and H* elsewhere
(on the tree oracle that is H, including the candidate leaf inputs of created addresses that are not candidates of an
uncreated one). Outside S'(tau) it equals H*; S'(tau) is a function of V, the setup, the creation record and the
exposure record, so H1 to H3 hold, and Lemma H holds in its Good'-projected form.

**Lemma L' (revision 3: conditional exchangeability on Good'). Status: proved.** The statement of Lemma L holds with
Good' in place of Good, "owner values" meaning t_alpha, the chain values and every U(alpha, e', i), and Z = J.

*Withdrawn statement (revision 2):* the same without Good'. False (section 1.3, item 2; X2).

*Proof.* That of Lemma L, with these additions to its five facts.
- **Fact 1 on Good'.** Each key point is the candidate point of at most one identity (distinct chain values), and each
  member field contains at most one identity (distinct outputs U). The candidate leaf sets C_alpha are pairwise
  disjoint (their prefixes F_alpha || G_alpha, or G_alpha, are distinct).
- **Fact 2.** The merged tables also hold R at candidate key points and at candidate leaf inputs of uncreated
  addresses. Membership in C_alpha depends on F_alpha and G_alpha, hidden before creation, but for every fixed table the
  merged tree table is uniform. A tree call at x is answered from the tree table if x is in C_alpha of a created address
  (a test on exposed values; on Good' x is then in no other C_beta), and from the merged table otherwise. A release
  changes exactly the answers of inputs that contain an identity it exposes; a creation changes exactly the answers on
  C_alpha. Both are functions of values exposed at that moment.
- **Fact 3 on Good'.** X_o's fields contain exactly its chosen identities, so r(X_o) is a function of the owner's
  choices, and its terminal slot is unread until every chosen identity of X_o is exposed. This is the step that fails
  in the reviewer's counterexample off Good': there r(X_a) is 2 or 1 according to whether b = a.
- **Fact 5.** The owner's creation choices read no hidden bits (AC).

The lazy run draws, at each release, every newly exposed identity output and chain value without replacement, and at
each creation F_alpha and G_alpha. QED. X2 checks the reviewer's counterexample exhaustively: over all assignments
every phase-1 group leaks (1,296 of 1,296) and a mismatch at X_a implies b = a with posterior exactly 1; on Good' no
group leaks (0 of 360).

**Corollary P' (Good'-projected per-call mass). Status: proved.** For every call, mu_k^Good' <= eps_S'.
Each hidden coordinate is uniform on at least N - J + 1 values given the transcript and Good' (Lemma L'(iii)), and
p_Good' <= (N - J + 1) / N, so a point that can match c hidden coordinates has projected mass at most c / N:
- top point: m / N; chain point: m / N (one f chain and one g chain per address, Lambda fixed at setup);
- key point (sigma, e', f, g), two chains (revision 5: all three cases; round-8 item 1). Fix an address alpha with salt
  sigma. The point is an unexposed candidate key point of alpha iff (f, g) = (f_i, g_{q(i,0)}) for some index i at which
  at least one of the two is hidden. Whether f or g equals an exposed coordinate is decided by tau, and on Good' each
  value equals at most one coordinate, so exactly one of three cases holds:
  - **f equals an exposed f_i.** The index is fixed; the point is in S' only if g_{q(i,0)} is hidden and equals g:
    projected mass at most 1 / N.
  - **f hidden, g exposed (the case revision 4 omitted).** g equals an exposed g_q, which fixes the index i with
    q(i, 0) = q (none if q is not of that form). After a release at index i_0, every i < i_0 is of this kind: f_i is
    hidden (f is computable only from i_0 up) while g_{q(i,0)} is exposed (q(i, 0) < q(i_0, 0)). The point is in S'
    only if the hidden f_i equals f: projected mass at most 1 / N, by the same argument with the components swapped.
  - **neither equals an exposed coordinate.** Both components must equal hidden coordinates f_i and g_{q(i,0)} of one
    index, at most L pairs, each of projected mass at most 1 / N^2 (Lemma L'(iii)): at most L / N^2.
  So at most (1 + L / N) / N per address and **m (1 + L / N) / N** per point, the figure revision 4 stated, now with
  every case. The coarse alternative the reviewer gave also suffices: for each index at least one hidden component must
  match, at most 1 / N per index, so **m L / N** per point. Both are below the record-input mass 64 m L / N, so
  **eps_S' is unchanged** (`proof_e2_r7.out` Z1: exact projected masses on a toy with a release at i_0 = 1 and with no
  release; the omitted case has mass exactly 1 / N there, and every point is within both bounds). One chain: at most
  m L / N (one hidden g_{i+1} per index; an exposed g fixes nothing hidden);
- well-formed Hc input: at most 64 fields, each matching at most m L hidden identities: 64 m L / N;
- tree input: in S' only if it is in C_alpha of an uncreated alpha. Two chains: its prefix must equal two hidden
  coordinates (F_alpha, G_alpha), jointly uniform on at least (N - J + 2)(N - J + 1) pairs, and
  p_Good' <= (N - J + 1)(N - J + 2) / N^2, so 1 / N^2 per address and N_A / N^2 in all. One chain: N_A / N.

So eps_S' = max(64 m L 2^-n, N_A 2^-2n) with two chains and max(64 m L 2^-n, N_A 2^-n) with one, as in revision 2.

### 9.4 Events and the tree step

Events (a), (b), (c) and (e) are those of 5.2 on Good', with three changes: (a) is Q eps_S'; in (b), D is still fixed by
V at setup; in (c), D is the well-formed Hc inputs containing at least one identity, the opening time of x is the
exposure of the last identity in x (some never open), owner record inputs are withdrawn at the record's creation, and
T*(X) is the union, over the fields of X that contain a **chosen** identity, of the commitments with ordinal below 6,553
in the creation bodies of the headers of View(tau_g) at heights of that epoch (|T*(X)| <= 64 N_e; revision 7, as in 5.2
(c)); as there, T*(X) is fixed by the transcript before the opening only under premise TD, or TV with CB, of
`PROOF-E2.md` 2.2. **Revision 13:** the search uses T_P(X) instead, the union over the fields that contain a chosen
identity of the commitments below ordinal 6,553 in the release-frozen bodies P_{rho_g}(h) at heights of that epoch;
it is fixed before the opening on every run with no premise, and |T_P(X)| <= 64 N_e on Good' on every transcript
(one owner identity per field on Good'; truncation alone gives N_e per identity; revision 14, round 15).

**Lemma D (revision 3: the chosen leaf value can be drawn at setup; collision-aware). Status: proved on Good', under
D1 to D5.** The reviewer accepted Lemma D under explicit disjointness conditions and asked for a collision-aware
statement. The conditions:

- **D1 (disjoint candidate sets).** On Good' the sets C_alpha are pairwise disjoint (distinct prefixes). Off Good' they
  can overlap, and the lemma is not claimed there (Pr[not Good'] is paid once).
- **D2 (no owner read before creation).** Before alpha's creation the owner's tree evaluations are the generation of
  the subtrees B (post-quantum leaf versions 0xC8 and 0xC4, and branches) and the leaves and roots of addresses already
  created. By D1 and D5 none of them is in C_alpha. X5 shows why D1 is needed: with equal prefixes, the root computation
  of the first address created reads the second address's candidate slot.
- **D3 (creation choices read no hidden value).** Assumption AC.
- **D4 (slots masked until creation).** Every call before alpha's creation is answered R on C_alpha.
- **D5 (domain separation).** Leaf and branch inputs are different domains (TapLeaf and TapBranch tags in formats O and
  D32; Leaf40 and Branch40 in D40), and leaf version 0xC6 differs from the post-quantum leaf versions. So no branch input
  and no leaf under any B is in any C_alpha.

*Statement.* In the AC masked run on Good', at alpha's creation the tree values on C_alpha are uniform and independent
of everything before: the public transcript, the adversary-accessible registers (Lemma L's restriction, revision 5),
V, the rest of the tree table and the leaf values of addresses
created earlier. Hence the run has the same law, on Good', as the run in which every l_alpha is drawn uniformly and
independently at setup and the tree oracle answers l_alpha at c*_alpha from alpha's creation on.

*Proof.* By D4 and D2 no call and no owner evaluation reads the tree table on C_alpha before alpha's creation; by D1 no
earlier creation unmasks a point of C_alpha; by D3 the owner's choice of c*_alpha in C_alpha reads no hidden value. So
the table on C_alpha is a set of unread uniform slots, independent of everything read before, and deferred decisions
(as in Lemma L) allow drawing l_alpha at setup. QED. (R5 of `proof_e2_r4.py` and X5 of `proof_e2_qrom3.py`.)

*Collisions.* Lemma D does not exclude equalities between owner tree values. In the run of Lemma D every owner tree value
is either the oracle at a distinct owner input fixed at setup (subtree nodes, generated adaptively with discarded
candidates counted, and roots over (l_alpha, B_alpha)) or a setup-drawn l_alpha; the chosen leaf inputs are distinct
from each other (D1) and from every other owner input (D5). The event (f) B_treeown, two distinct owner tree inputs with
equal outputs, is therefore a birthday event over at most N_T' uniform values: **Pr <= N_T'^2 2^-(b+1)**, part of eps_G'.

- **(d) Tree search under AC.** Lemma S' in the run of Lemma D, with D = every tree input except the owner's setup inputs
  (the subtrees B and the roots), F = H on D. A candidate leaf input of alpha opens at alpha's creation; c*_alpha is
  withdrawn at that same moment, withdrawal first (S1' with w = t, review item 9), and answers l_alpha, part of rho,
  from then on. Every other point of D opens at time 0. T = the owner tree values, all fixed at setup, at most N_T' of
  them. **Pr <= 8 (Q + 1)^2 N_T' 2^-b**, the same term as under SP.

### 9.5 Proof of Theorem 1-Q'

As 5.1 with Aux' and Lemma A': Pr_real[BAD_rest and not Fork_P] <= Pr[not Good'] + Pr[B_salt] + Pr_Aux'[E'' and Good'],
E'' = BAD_rest and not Fork_P (revision 13: the internal event, computed from each run's own transcript; 5.1). Lemma H (Good'-projected) with Corollary P' gives
Pr_Aux'[E'' and Good'] <= ( sqrt(Pr_G[E'' and Good']) + 2 Q sqrt(eps_S') )^2, and Pr_G[E'' and Good'] <= eps_G' by the
case analysis of 5.3 with these changes:
- Step 1 (tree), in the run of Lemma D: the validator's leaf evaluation, if not at (0xC6, S_alpha), is at a candidate
  leaf input of an uncreated address (a call in S', event (a)), at another open point of D returning an owner value
  (event (d)), or at another owner input with an equal value (event (f)). Branch evaluations are as in 5.3.
- Step 2 (chains): "excluded by Good" becomes "excluded by Good'".
- Step 4 (key): the validator's Hk call is at the chosen candidate key point of (alpha, e), exposed, and returns alpha's
  key; if X contains a hidden identity at tau_v, the validator's Hc call is in S' (event (a)).
- Steps 3, 5 and 6 are unchanged (in their revision-13 form: A2, B1 and B2 for Fork_P and T_P(X)).

So Pr[BAD and not Fork_P] <= ( sqrt(eps_G') + 2 Q sqrt(eps_S') )^2 + Adv_fb^Q + Pr[B_salt] + Pr[not Good'], and by
Lemma FP of `PROOF-E2.md` 2.2 Pr[BAD and not Fork and LP] is at most the same. QED.

### 9.6 Not covered by AC

- **Lambda chosen at creation.** The two possible g chains share their top value, so the unused chain can never be
  handed out and both must stay masked. We expect a factor at most 2 on the g-point and key-point masses; not written.
  Under birth binding the two choices have independent values, and section 9.7 covers this case with corrected
  counts.
- **Address secrets or subtrees chosen after the first call** (a wallet that is not deterministic): not covered, except
  under birth binding, where they are fixed at creation and section 9.7 couples them to setup values.

### 9.7 Birth binding (revision 9, round 10; revision 10, round 11; revision 11, round 12; revision 12, round 13). Status: proved in draft through a coupling and, for RC0, as a pre-sampled re-count with the pool coupling Lemma DP (revision 10) and the masses projected on Gamma through a reference run (revision 11); revision 9's draft checked once by an AI agent (check 7B), revision 10 once internally (check 8), revision 11 once internally (check 9) and by external review round 13 (quantitative GO with local edits, made in revision 12); revision 12 unchecked.

**The designs.** **Birth binding** derives secret values under a label that includes the birth descriptor
d = (e_0, pcode, chain variant). In **design A**, t_alpha and the leaf data of B_alpha (hence sigma_alpha, F_alpha,
G_alpha and every chain value) are birth-bound. In **design B**, the one `PROOF-E2-E2E.md` revision 5 adopts (rule
RC0), only t_alpha is; the fallback subtree and the salt stay per index, and a birth space of N_beta <= 2^25.46 births
per label is fixed at setup. The items below are for design A; design B follows them. Then t_alpha and B_alpha exist only once d is chosen, at creation, while AC
fixes them at setup (section 2). `PROOF-E2.md` section 3 states three conditions, BB1 (values under distinct labels
independent and uniform, independent of the oracle; end to end, Lemma W), BB2 (a slot's creation and descriptor are
decided without reading any value derived under that slot's labels; a restore scan that only compares derived programs
with programs on chain meets it outside the event Spoof of `PROOF-E2-E2E.md` revision 5, which is charged there) and
BB-W9 (W9 without its duplicate-salt rejection across slots),
counts N_A as the sum of setup caps on **creation slots** (a rebase is a new slot), and proves **Lemma BCP**: with Lambda
and the variant fixed per index at setup, the birth-bound experiment has the same joint law as the AC experiment in
which each slot's candidate values are drawn at setup and given at creation to the chosen descriptor.

**What this does to section 9, item by item.**
- **Candidate set (9.2).** In the coupled experiment t_alpha, B_alpha and Lambda_alpha are the setup values of the
  slot and e_0 is chosen at creation, exactly as AC has it, so the candidate identities (alpha, e', i), every
  e' < 2^24 and i < L with i <= e', and the candidate leaf inputs C_alpha are the same. Nothing new must be masked.
- **The factor L.** A member field (kappa', sigma', e') can still contain one identity per index i of each of the at
  most m addresses with salt sigma', because e_0 is unknown before creation in the coupled experiment: r_max = 64 m L
  and eps_S' = max(64 m L 2^-n, N_A 2^-2n) (two chains) or max(64 m L 2^-n, N_A 2^-n) (one chain), unchanged.
- **Good' and J (9.2).** J <= N_A 2^24 L + N_A K with N_A the number of slots: unchanged in form; Pr[not Good'] <
  2^-189 (budget I) and < 2^-173 (budget II) at n_v = 40 when the slot count is the budget's N_A.
- **Lemma D (9.4).** D1 (disjoint candidate sets on Good') and D5 (domain separation) are statements about the coupled
  experiment's setup values: unchanged. D2 (no owner read of C_alpha before creation): the owner's tree evaluations
  before creation are subtree generation in the post-quantum leaf domains and the leaves and roots of created slots,
  as before. D3 (creation choices read no hidden value) is W10 together with BB2. D4 is the masked run's rule:
  unchanged. So Lemma D holds as stated.
- **Counts.** N_T' counts the owner's tree evaluations, discarded candidates included; with BB-W9 each slot runs one
  candidate loop, the same evaluations in both experiments. N_I is unchanged. B_salt: N_A^3 2^-257 with N_A the
  number of slots, by `PROOF-E2.md` 4.2 item 1 (independent salts without the rejection give C(N_A, 3) 2^-256, below
  it; `proof_e2_r11.out` B4).
- **Information.** The AC adversary receives every B_alpha at time 0; under birth binding sigma_alpha is not public
  before creation. A birth-bound adversary is an AC adversary that ignores the early B_alpha, so the bound holds for it.

So **Theorem 1-Q' holds as printed for birth-bound wallets of design A with Lambda and the variant fixed per index**,
every displayed figure unchanged (`proof_e2_r11.out` B5:
2^140.4980 / 2^136.4999 two chains, 2^140.2646 / 2^136.2652 one chain, -24.529242 / -16.530315 at Q = 2^128). Theorem 1-Q
(SP) is unchanged as well: every slot is fixed before the first call.

**Lambda or the variant chosen at creation (corrected counts).** Draw at setup one candidate tuple per slot and per
shape, sh = 2 (Lambda) or 4 (Lambda and variant), and give the chosen shape's tuple at creation; the proof of Lemma BCP
is unchanged. The coupled experiment is AC with sh N_A potential addresses, at most one of each group created:
N_A -> sh N_A, N_T' -> sh N_T', J -> sh J, with the one-chain eps_S' for a mixed population. The obstacle of 9.6 (two
Lambda choices sharing one g-chain top) does not arise, because the shapes' tuples are independent. Status: proved in
draft as a corollary; unchecked. D40, n_v = 40 (`proof_e2_r11.out` B6, sh written s; crossover of the displayed bound;
bound at Q = 2^128; max over 1 <= Q <= 2^128 of log2 B(Q)/Q):

| AC row | sh = 2, budget I | sh = 2, budget II | sh = 4, budget I | sh = 4, budget II |
|---|---|---|---|---|
| two chains | 2^139.9987; 2^-23.9974; -151.997 | 2^135.9999; 2^-15.9999; -134.000 | 2^139.4991; 2^-22.9983; -150.998 | 2^135.5000; 2^-14.9999; -131.000 |
| one chain | 2^139.7649; 2^-23.5298; -151.530 | 2^135.7652; 2^-15.5303; -134.000 | 2^139.2650; 2^-22.5300; -150.530 | 2^135.2652; 2^-14.5303; -131.000 |

Met in every cell, also after composition with Lemma W (B6). The budget-II salt constant (sh N_A)^3 2^-257 is 2^-134
(sh = 2) and 2^-131 (sh = 4), the largest term at small Q, below 2^-128 with less margin than 2^-137.

**Design B (RC0).** B_alpha and sigma_alpha are setup values of the index, as in AC, and W9 is unchanged.

*Lambda and the variant fixed per label at setup, no restore scan* (the label's birth space varies e_0, P and the
tier). Lemma BCP applies to t_alpha alone. With c the largest number of births created under one index (fixed at
setup), the c slots of an index share its salt and subtree: m -> m c in eps_S', r_max and term (b); J -> c J;
N_T' -> N_T' + 2 (c - 1) N_A (each extra birth adds a leaf and a root); B_salt stays over indices. The candidate set,
the factor L and Lemma D are as in section 9 (D1 holds on Good' because the slots of an index have distinct F and G).
**With c = 1 nothing moves** (`proof_e2_r11.out` B8: -24.529242 / -16.530315 at Q = 2^128, AC one chain). For c = 2 and
4, which RC1 of `PROOF-E2-E2E.md` forbids, -24.218501 / -16.219409 and -23.779484 / -15.780190 (AC one chain), met.

*The same with a restore scan.* The scan reads values of births never created; until the event Spoof of
`PROOF-E2-E2E.md` Theorem RC its output is the set of issued programs, which a run without the scan can supply, so the
coupling gives the printed bound **plus Pr[Spoof]** (identical until Spoof): 2^-24.497071 / 2^-16.498120 at Q = 2^128,
composed with Lemma W 2^-23.947031 / 2^-15.947898, met (B8; revision 9's figures, with revision 5's Spoof bound of
that note; revision 6 of that note charges Spoof's exceptional events, and this route, which is not used, has not been
recomputed). Charging Spoof inside
eps_G' with the coupling, as this section first said, is withdrawn: before a label's creation a leaf input naming a
birth can match the slot's anchor or the separately drawn anchor of that birth, a leaf mass of 2 N_A 2^-n (that note's
author's correction).

*Lambda and the variant inside the birth (RC0 as written: 22 pcodes, 2 variants, N_PV = 44 shapes).* Then Lambda and
the variant are chosen at creation. The slot coupling gives one value U per label, fixed at setup, but the chain values
that section 9.1 programs at setup are functions of (t_alpha, sigma_alpha, Lambda_alpha), and with Lambda chosen later
both g chains would hang on U: the uncovered case of 9.6. So the coupling does not reach AC's setup here.

**The pre-sampled re-count covers every case** and is what `PROOF-E2-E2E.md` 5.6 adopts as its **Lemma BB**. Under
BB1 the values t(lambda, beta) for the N_beta <= 2^20 x 44 = 2^25.46 births beta of a label's setup birth space are
i.i.d. uniform, so drawing all of them at setup is exact (no coupling is needed), and each pair (label, beta) is an AC
address whose t, salt, subtree and Lambda are fixed at setup and whose e_0 is fixed too; creating a label's address is
choosing one of its pairs, at most one per label (RC1), a choice that reads no hidden value (W10, BB2). Section 9 item
by item (revision 10 rebuilds the tree item after external review round 11; see section 22):
- **Candidate identities (9.2).** (lambda, beta, i) with e' = e_0(beta) + i, i < L: per label N_beta L key candidates
  and N_beta K other owner values, so **J <= N_A N_beta (L + K)**, **Pr[not Good'] < J^2 2^-(n+1) = 2^-182.08 (I) and
  2^-166.08 (II)** at n_v = 40 (exactly 2^-182.081841 and 2^-166.081841; revision 9 printed 2^-182.1 and 2^-166.1,
  which are below the bound; `proof_e2_e2e6.out` G6).
- **Member fields and the factor L.** A field (kappa', sigma', e') can contain, for each of the at most m labels with
  salt sigma', one identity per index i < L and per shape (pcode, variant), since e_0 = e' - i is then fixed:
  r_max = 64 m L N_PV, mass 64 m L N_PV 2^-n = 2^-297.5.
- **Top and chain points.** The chain tweak (salt, position) does not hold e_0, so all pre-sampled chains of a label
  share it: m N_beta hidden coordinates per tweak, mass m N_beta 2^-n = 2^-293.5, and **term (b) becomes
  8 (Q + 1)^2 m N_beta 2^-n**. Key points: at most m N_PV L / N, below the field mass.
- **Tree inputs.** A candidate leaf input names e_0 and pcode in its script, so it can match the hidden G (and F) of at
  most one pair per label: N_A 2^-n (one chain), N_A 2^-2n (two chains), as printed. For the restore scan
  (`PROOF-E2-E2E.md` Theorem RC) the hidden set also holds the **pool branch inputs** of Lemma DP below: at time t, the
  sorted pair of B_lambda and a slot value that no pair created by t holds, so the slots of pairs not created by time t. A sorted input can hold the public B_lambda
  in **either word**, so an input matches at most 2 m N_beta (label, slot) pairs (m labels per B value outside
  B_salt), mass 2 m N_beta 2^-n = 2^-292.5. A pair leaves the hidden set at its creation, as in D4, so the set is a
  function of the registers at each call, as H1 needs. These masses are the Gamma-projected masses of Lemma H, bounded
  through the reference run Ref below (revision 11): the branch part on Good' and not B_salt, the other parts by
  Corollary P' on Good'. So **eps_S' = max(64 m L N_PV, N_A, m N_beta, 2 m N_beta) 2^-n
  = N_A 2^-n**, unchanged (`proof_e2_e2e6.out` G2; `proof_e2_e2e7.out` H1 (e)).
- **Lemma D (9.4)** for the creation step: D1 on Good' (distinct F, G across pairs), D2 and D4 as before; D3 is W10 with
  BB2 (the pair is chosen without reading its values). For the restore scan's reads it is replaced by Lemma DP.
- **Counts.** B_salt over labels (one salt per label, W9 at setup in fixed index order): N_A^3 2^-257. A restore scan
  evaluates the leaf and branch values of pairs never created, 2 N_A N_beta of them (2^58.46 at budget I, 2^66.46 at
  II), and these must be placed in Lemma S'. **Revision 9's "Lemma D per label" is withdrawn (external review round
  11):** it drew one leaf value at setup and handed it to the chosen point, and declared the never-chosen leaf and branch
  inputs owner setup inputs outside the domain D of term (d); but which inputs those are depends on the later choice
  beta*, so D was not fixed at setup (S1'), and before issuance the masked answers at sort(v, B_lambda) depend on the
  candidate leaf values, so the joint independence of the search oracle and rho was not shown. `proof_e2_e2e6.out` G3
  shows on an exact toy that that construction does not have the law of the masked run.

**Lemma DP (pool coupling; revision 10). Status: proved in draft; checked once internally (check 8, no break); second
part of revision 10 unchecked.** *The pool run.* At setup, for every
label lambda below the caps (issued later or not), draw N_beta slot values s_1, ..., s_N_beta, i.i.d. uniform b-bit
strings; slot 1 is the **distinguished slot**. The pool fixes every sorted branch input sort(s_j, B_lambda) at setup.
No birth holds a slot before the label's issuance. At the issuance of (lambda, beta*), an assignment pi_lambda gives
beta* the distinguished slot and the other births the other slots by a **uniform bijection** (randomness that may be
read from a setup tape). A label never issued receives a uniform bijection with no distinguished birth when a scan
first reads it; its distinguished slot is never unmasked. The leaf value of (lambda, beta) is the slot value at
pi_lambda(beta). A tree input is hidden at t if it is the candidate leaf input of a pair not created by t, or the branch
input over a slot that no pair created by t holds ("at least one slot"). In the **masked run M with real leaf values**
(second part of revision 10, check 8 finding 1), where "slot" has no meaning, a tree input is hidden at t if it is the
candidate leaf input c(lambda, beta) of a pair not created by t, or the branch input sort(H(c(lambda, beta)), B_lambda)
of at least one such pair: the same function of the leaf-value vector and the issuance record.

*Statement.* On Good', under RC1, RC3, RC3', A_dev clause 1 (of `PROOF-E2-E2E.md`) and W10, the pool run and M give
the same joint law to the public transcript, the adversary-accessible registers, V, the issuance record, the vector of
leaf values and the tree table at every input other than the candidate leaf inputs, both halted at the first Spoof;
hence also to the hidden set at every call and to every event that is a function of these.

*Order of the hybrids (second part of revision 10, check 8 finding 1).* Lemma H is a per-omega hybrid between the real
oracle and the masked one on the same randomness; the pool run has no unmasked counterpart (in the real run a
superposition query before issuance can read H at c(lambda, beta), so drawing pi_lambda at issuance is a lazy
sampling only in the masked run). So Lemma H is applied **between Aux' and the masked run M with real leaf values**.
There the hidden set is a function of V, of H at the candidate leaf inputs (part of omega, fixed before the first call,
written by no call), of the setup data and of the creation and exposure records, so H1 to H3 hold. Lemma DP is used
only on the right-hand side, and since revision 11 only for term (d): its event in M, a validator's call in D
returning a subtree value, an issued leaf value or an issued root, is a function of the quantities above, so on Good'
its probability in M equals that in the pool run, where it is contained in Lemma S''s event with the target set T
(below). `proof_e2_r12b.out` P4 checks on an exact toy that the hidden set at every call has the same joint law with
the transcript in both runs; external review round 12 found the order of the hybrids and the permutation argument
correct.

*Projection on Gamma and the reference run (revision 11; external review round 12).* Revision 10 computed the per-call
masses "with i.i.d. pool values" in the pool run. After an issuance that is false on a collision: issued slot s_1,
unheld slot s_2 = s_1, z = sort(s_1, B), issued program p = H(z); the "at least one slot" rule keeps z masked, a query
at z returns R(z), and an answer other than p reveals s_2 = s_1 (also across labels, through a sorted alias). Good'
allows it, and putting not B_treeown+ in the terminal event does not put it in the masses. The correction, as round 12
specified it (written out in `PROOF-E2-E2E.md` 5.5 step 2 and step 4):
- **Projection.** Lemma H is projected on **Gamma = Good' and not B_salt and not B_treeown+**, an event of omega fixed
  before the first call, for every call's mass, the classical hidden-call event (a) included; Pr[not Good'],
  Pr[B_salt] and Pr[B_treeown+] are charged outside.
- **The reference run Ref.** M, not halted at Spoof, with the restored wallets reading the issued-only scan Scan_I, and
  with the Branch40 oracle given by **two independent uniform tables C and D**: an input not yet open is answered
  from C; at the issuance of a pair its pool branch input z opens, the owner publishes D(z) as the program, and later
  calls at z read D(z).
- **Coupling.** **C = R and D = H** on the pool branch inputs P (fixed at setup by V, H on the Leaf40 domain and the
  F3 subtrees, so independent of H and R on Branch40, D5), **C = H and D = R** elsewhere. For each P this is a
  bijection of table pairs: the swap preserves the joint law, the F3 subtree pool partition included. D5 is the
  premise that carries the law; a law test alone does not detect every wrong swap ("swap nowhere" and "swap
  everywhere" preserve the law and fail only the agreement test; check 9's K2 and K3, nit 6).
- **Agreement.** On Gamma no two pairs share a pool branch input, the "at least one slot" rule reduces to "masked while
  its pair is uncreated", and M and Ref give the same answers, issued programs, transcript and hidden sets up to the
  first Spoof, which occurs in M exactly when it occurs in Ref. In Ref every unopened Branch40 input is answered from C,
  whichever inputs are in P, so an unheld slot never determines an answer or a scan output, and given Ref's state the
  slot value of an uncreated pair is uniform **for V in Good'** (if two pairs had the same candidate leaf input, possible
  only off Good', the "unheld" slot would be a created pair's slot, which the owner has read; second part of revision
  11, check 9 nit 4). This is used given Good' alone, **without conditioning on not B_salt or not B_treeown+** (after
  conditioning on Gamma it fails: an unheld slot then avoids the issued value).
- **Masses.** mu_k^Gamma <= E[1_Gamma ||Pi phi_k^Ref||^2]: the surviving good mass is bounded by the reference mass.
  **Revision 12 (external review round 13): the good-salt restriction is kept in every term that uses m.** Gamma is
  relaxed to Good' and not B_salt for every domain (revision 11 relaxed the leaf, top, chain and key terms to Good'
  alone and then used m = 2 for the chain and record counts, which holds only outside B_salt; salt-halted runs with
  dummy queries would be an equivalent route, not used). The salts are setup data fixed before the first call, so the
  mass is a sum over **admissible salt setups** sigma (outside B_salt) of Pr[sigma] Pr[Good' | sigma] times
  E[||Pi phi_k^Ref||^2 | Good', sigma]. For a fixed admissible sigma, measure call k's input register in Ref (for the
  calculation only) and weight each domain bound by its **measured query-domain probability under the reference
  distribution given Good'**, omega_D(sigma) = Pr[w in D | Good', sigma] (the weights sum to one over the domains):
  E[||Pi phi_k^Ref||^2 | Good', sigma] = sum_D omega_D(sigma) Pr[w in S_k | w in D, Good', sigma]. Each domain's bound
  holds for every measured input w of D given Ref's state, Good' and sigma. **Common weights (`PROOF-E2-E2E.md`
  revision 9, external review round 14).** The same Good'-conditioned weights omega_D(sigma) serve every domain, and
  the Good' normalization is applied domain by domain. Let **j = j(sigma)** be the actual number of coordinates of V
  for the setup sigma (j <= J; revision 14, external review round 15: the population bound J is used only for the
  birthday estimate of Pr[not Good'], or the table can be padded explicitly to J coordinates; revision 13 wrote J in
  both factors below, and with j < J the bound (N - J + 1) / N on Pr[Good' | sigma] need not hold). For a non-branch domain, Corollary
  P''s argument in Ref gives, for every measured input w of D, Pr[w in S_k | w, Ref's state, Good', sigma] <=
  c_D / (N - j + 1) (each hidden coordinate the point must match is uniform on at least N - j + 1 values given the
  transcript and Good', Lemma L'(iii)), and Pr[Good' | sigma] <= (N - j + 1) / N, with the same j, so the product is
  at most c_D / N; for the branch domain the
  slot-uniformity bound gives c_D / N given Good' directly, and Pr[Good' | sigma] <= 1. Hence Pr[Good' | sigma]
  E[||Pi phi_k^Ref||^2 | Good', sigma] <= sum_D omega_D(sigma) c_D / N <= max_D c_D / N, because the omega_D(sigma)
  sum to one, and the sum over admissible sigma gives mu_k^Gamma <= max_D c_D / N = N_A 2^-n (N_A is the largest
  constant at both budgets, `proof_e2_r14b.out` E4): the maximum over domains is justified for adaptive quantum
  queries, whose choices only set the weights. Revision 12's parenthesis on a literal form with mixed weights
  (unconditioned weights for the non-branch domains) is deleted: replacing the weights by Pr[w in D | sigma] is not
  justified for adaptive queries (round 14), and the common-weight argument does not need it (`proof_e2_e2e9.out` Y1
  checks the argument on an exact one-call toy). The domain bounds:
  Branch40 inputs <= 2 m N_beta 2^-n (an unheld slot is uniform given Ref's state and V in
  Good'; at most m = 2 labels per salt because sigma is admissible); candidate leaf inputs N_A 2^-n (no m); top and
  chain m N_beta 2^-n and record fields 64 m L N_PV 2^-n, by Corollary P' with its Good' normalization (Lemma L' holds in
  Ref, whose two branch tables are independent of V), with m = 2 because sigma is admissible. So
  **mu_k^Gamma <= eps_S' = N_A 2^-n**, as printed. Written out in `PROOF-E2-E2E.md` 5.5 step 2.
- **Spoof.** Pr_M[Spoof and Gamma] = Pr_Ref[Spoof and Gamma] <= Pr_Ref[Spoof and not Coinc'] <= N_X N_A N_beta 2^-n
  (N_X is a rule of every run, a restriction on the adversary and the ledger that holds whatever the oracle answers,
  so it holds in the unhalted Ref; second part of revision 11, check 9 finding 3; Gamma lies in not Coinc' because
  Coinc' is contained in B_treeown+ or not Good', nit 5):
  off Coinc' an uncreated pair's pool input never opens, so D there is read by nothing in Ref and can be sampled after
  every program of every view is fixed.
`proof_e2_e2e7.out` H1 checks the swap, the pointwise agreement on Gamma, the disagreement off Gamma only on Coinc',
the independence from unheld slots in Ref, the projected masses and the Spoof step on two exact toys (one label with
two births; two labels, one never issued).

*Proof.* Fix lambda. (a) **Permutation invariance before issuance.** Before lambda's issuance, non-owner calls at its
candidate leaf inputs are answered from R (D4), the owner evaluates none of them (D2; every scan of lambda's root runs
after that root's last creation, by RC3 and RC3' of `PROOF-E2-E2E.md` 5.4: a device that has scanned never creates
again under that root), the hidden branch set depends on lambda's leaf values only as a set, and the choice of
beta* reads no hidden value (W10, BB2). So the transcript up to the issuance, the adversary-accessible registers and
beta* are invariant under every permutation of the leaf values among the births. (b) **Exchangeability.** On Good' the
leaf values are i.i.d. uniform (D1), hence equal in law to s composed with pi for s i.i.d. and pi an independent
uniform bijection; by (a), pi(beta*) is uniform and independent of everything before the issuance, and exchanging slot
1 with slot pi(beta*) yields an i.i.d. pool with the same set of values (the transcript does not change) and the
assignment of the pool run. (c) After issuance both runs unmask the chosen leaf input and the branch input over slot 1,
except that the latter stays masked if any unheld slot has that sorted branch input, **including a slot of another
label** (an unheld slot of lambda with the value of slot 1, or an unheld slot s' of a label lambda' with
sort(s', B_lambda') = sort(s_1, B_lambda); the "at least one slot" rule, which the formal masking rule already states;
revision 12 names the other labels, external review round 13; only on Coinc', inside B_treeown+ on Good'; both runs
apply the same rule, check 8 finding 2), keep the other slots hidden (RC1), and the scan reads the leaf values through the assignment; a never-issued
label needs no exchange. (d) Labels are independent on Good' (disjoint inputs, independent pools): induct over
issuances. (e) Up to the first Spoof the restored wallet reads only the issued-only scan's output (`PROOF-E2-E2E.md`
5.5 step 3), so W10 holds until the halt. QED. G3 checks the statement exactly on a toy: 81 issuance policies, equal
laws for every one; revision 9's construction differs for every one.

*Term (d), computed in the pool run and transferred to M by Lemma DP.* Lemma S' with **D = every tree input except the owner inputs fixed at setup** (the subtree
inputs of every label below the caps, the N_A N_beta candidate leaf inputs, fixed by V, and the N_A N_beta pool branch
inputs, fixed by the pool): D is a function of rho, as S1' requires, and F = H on D is independent of rho. Every point
of D opens at time 0 and is never withdrawn, and the masked oracle answers F there at every time (every hidden tree
input is an owner input). **T = for every label below the caps, issued or not, its subtree node values, the
distinguished slot value and the root over it and B_lambda**, in rho at time 0 (S4'); |T| <= N_T' under the budget
cap TB of `PROOF-E2-E2E.md` 5.6 item 4, which revision 11 makes **a cap on the experiment** (round 12): N_T' = 16 N_A,
at most 14 N_A candidate subtree evaluations in total over every label below the caps (enforced at setup, where W9
runs; a loop that would exceed it stops and later labels are never created), plus two reserved values per label, s_1
and its root; so |T| <= 14 N_A + 2 N_A = N_T' (`proof_e2_e2e7.out` H5). **TB exists only in this capped analysis
experiment E_ideal^TB** (second part of revision 11, check 9 finding 1): real wallets have no population-wide cap, and
Lemma W relates them to the uncapped E_ideal. **Revision 12 (external review round 13): the prefix event.** With
K = 14 N_A, stop the uncapped setup at its completion or at the K-th candidate evaluation; TB_fire (evaluation K + 1 is
needed) is decided by that prefix, which E_ideal^TB runs exactly, so the two experiments are the same run unless
TB_fire. A repeated public candidate seed in the prefix, Rep_K, has probability at most C(K, 2) 2^-256 <= N_T'^2 2^-257
= delta_R and is the capped experiment's failure of premise R, charged by the salt term (revision 11 applied this
bounded-count allowance to premise R over the uncapped run, which can repeat a seed after the cap fired; removed).
Until a repeat the candidates couple to fresh salts. So the bound for the uncapped E_ideal adds **eps_TB = Pr[TB_fire
and not Rep_K]** <= Pr_fresh[at least 13 N_A discards among the first K] <= p^(13A) [x^(13A)] (1 + x/2)^(A/2)
(1 + x)^(27A/2) (A = N_A, p = N_A 2^-128 (1 + 2^-63); in the first A/2 evaluations at most A/2 - 1 salts are accepted,
so the conditional discard probability is at most p/2 there and p after; successive conditioning and a union over the
positions), which at x = 13 gives **eps_TB <= 2^(-1243.252 N_A) (I) and 2^(-1139.252 N_A) (II)**. Revision 11's
exponent was derived from C(14 N_A, 13 N_A) p^(13 N_A), whose exponent is -1242.8027 per N_A at budget I; its printed
2^(-1242.8 N_A) / 2^(-1138.8 N_A) remain true upper bounds, and the sharper ones are proved in `PROOF-E2-E2E.md` 5.6
item 4 (`proof_e2_e2e8.out` X1, X2; X4: no digit moves). **Step 1 of 9.5, aliases included:** the validator's
branch input is either in D (event (d), P* is in T), **a hidden pool branch input** (over an unheld slot of lambda or
of another label: answered from R in the masked run, so a classical call in S', event (a), charged through
Q eps_S'; second part of revision 10, check 8 finding 2), another, unmasked owner input (event (f), excluded on
Gamma), or the issued one, and then
{v', B'} = {s_1, B_lambda} in either order; the opened leaf value is s_1 or B_lambda, both in T, so its leaf input is in
D (event (d)), the genuine one, the candidate leaf input of another birth of lambda or of **an uncreated pair of
another label** (answered from R in the masked run: a call in S', event (a); revision 11 amends revision 10, which
counted the second case as an owner collision, round 12), the candidate leaf input of a created pair of another label
or a subtree leaf input (an owner collision, event (f), excluded on Gamma), or a leaf under B_lambda (BAD_fb).
**B_treeown+**, the birthday event over N_T' + 2 N_A N_beta owner tree values (subtree values, pool values, pool
roots), is at most **2^-204.08 (I) and 2^-188.08 (II)** (exactly 2^-204.081136 and 2^-188.081136; revision 9 printed
2^-204.1 and 2^-188.1, below the bound; G6). Revision 11 charges it **once, outside the hybrid** (it is excluded by
Gamma) and keeps it printed inside eps_G', which is a conservative upper bound (the display below). It contains two
equal slots of one label (the leaf half of round 11's same-label collision 2/N - 1/N^2), every sorted alias across
labels (G1, G2), and so every pool coincidence Coinc' at distinct candidate leaf inputs; a coincidence at the same
candidate leaf input (equal anchors) is a failure of Good', so Coinc' is contained in B_treeown+ or not Good' (second
part of revision 11, check 9 nit 5; `proof_e2_r13b.out` T3). Lemma L' extends to the pool run with one more merged table: the tree table at hidden
branch inputs is answered from R, so for every fixed pool the merged table is uniform, and a creation unmasks exactly
the chosen candidate leaf input and the branch input over slot 1, whose value is then exposed: a creation unmasks
exactly the values it exposes.

*If Lemma DP failed.* Every potential leaf value and root is an owner value fixed at setup by V and the tree table at
the candidate leaf inputs, so S' holds with N_T' + 2 N_A N_beta targets without any coupling: max log2 B(Q)/Q -130.54
(I, met) and **-122.54 (II, not met)**. Budget II's verdict rests on Lemma DP. Revision 9's cross-check counting the
scan's evaluations as honest calls does not establish S1' and S4' and is withdrawn (round 11).

Term (b) still counts every pre-sampled chain (m N_beta per tweak): chain values are functions of a different t per
birth, all in V, and a single chain slot per label would need the coupling, which does not apply with Lambda in the
birth (above); that count is conservative and costs 0.0016 bit. Spoof: N_X N_A N_beta 2^-n inside eps_G', N_X <= 2^40
programs over every chain view a scan reads.

**The display (revision 10; round 11; revision 11, round 12; revision 12, round 13).** In the capped experiment
E_ideal^TB, with every run halted at the first Spoof,

    Pr_{E_ideal^TB}[(BAD_rest or Spoof) and not Fork_P] <= ( sqrt(eps_G'^BB) + 2 Q sqrt(eps_S') )^2 + Pr[not Good'] + Pr[B_salt],

and Pr[(BAD or Spoof) and not Fork_P] is at most the same plus Adv_fb^Q (revision 13, external review round 14: the
pool, reference and masked runs of this section are masked games, so the terminal event carries Fork_P, as in 5.1;
E_ideal^TB and E_ideal are real traces in the sense of Lemma FP, since only the Der values change there, so with LP the
same bound holds for (BAD or Spoof) and not Fork and LP; revisions 9 to 12 printed not Fork); in the uncapped E_ideal, the experiment Lemma W
uses, both bounds hold with eps_TB added (revision 12: written out; eps_TB <= 2^(-1243.252 N_A) (I) and
2^(-1139.252 N_A) (II), below 2^-1000, no digit moves). (Revision 9 stated the second event without the
fallback term.) The proof of revision 11 gives Pr[not Good'] + Pr[B_salt] + r + (sqrt(a) + h)^2 with
r = (N_T' + 2 N_A N_beta)^2 2^-(b+1), a = eps_G'^BB - r and h = 2 Q sqrt(eps_S'); since
**r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2**, the printed display is a conservative upper bound on it (the two agree
to 9 decimals, `proof_e2_e2e7.out` H2). Pr[B_salt] <= N_A^3 2^-257 is the charge for B_salt or the prefix repeat
Rep_K and absorbs delta_R (`PROOF-E2-E2E.md` 5.5, premises of (ii); the left side is less than 0.33333340 times the
right, 0.333333392705147 at budget I; `proof_e2_e2e8.out` X5). Figures (`proof_e2_e2e7.out` H4, equal to `proof_e2_e2e6.out` G5 and to external review round 12's
recomputation): **2^-24.527598014 (I) / 2^-16.530308199 (II)** at Q = 2^128, 2^-160.999999350 / 2^-136.999999997 at
Q = 1, max log2 B(Q)/Q -152.527598 (at Q = 2^128) / -136.999999997 (at Q = 1): **met**; with Adv_fb^Q = B_F(Q + V_F)
the same digits at Q = 2^128; composed with Lemma W (v1, s = k_in = 320, delta_R) and Theorem F 2^-23.972236621 /
2^-15.974472112 at Q = 2^128 (2^-160.999999178 / 2^-136.999999997 at Q = 1), max -151.972237 / -136.999999997, and
log2 B/Q = -143.974472 at Q = 2^128 for budget II, reproducing that note's 5.6. These are revision 9's digits; the
repairs change the argument, not the counts; `proof_e2_e2e8.out` X4 recomputes them with eps_TB explicit, and none
moves. Status: proved in draft as a re-count with Lemma DP and the projected mass argument; revision 12 unchecked. It is the figure to quote for RC0, 0.0016 bit (I) above the printed one.

**Not used: pre-sampling every descriptor.** One setup tuple per full descriptor (2^29.459 per index) would make the
salt constant 2^-72.6 (budget I) and 2^-48.6 (budget II), failing at Q = 1 (B7). The coupling gives values only to the
descriptor actually chosen.

**What remains open.** Lemma BCP and its corollary are unchecked; Lemma DP (revision 10) was checked once internally
(check 8: no break) and its permutation argument was found correct by external review round 12; the projected mass
argument of revision 11, on which budget II's mass and Spoof steps now rest, has been checked once internally (check 9:
correct and complete up to the points answered in section 25) and by external review round 13 (quantitative GO with
local edits, made in revision 12), by no human; revision 12's edits (salt restriction and domain weights, the prefix
event and the sharper eps_TB) are unchecked; the routes
through Lemma BCP are not established for RC0 (Lambda in the birth). `PROOF-E2-E2E.md` revision 8 keeps Lambda and the variant inside the birth (RC0); the pre-sampled figure
covers that case. BB2 is a wallet rule there (W10 with RC3's scan); design B needs no BB-W9 (W9 runs in fixed index
order over the setup labels). That note's recovery theorem, Theorem RC (revision 7: the exceptional events charged,
Lemma H projected on Gamma through the reference run, 2^-160.999999350 / 2^-136.999999997 at Q = 1 and ≈ 2^-30 /
≈ 2^-22 at Q = 2^128), discharges DESC in draft, off Spoof; it is not this file's to check.

## 10. What is not covered

- **Fork_P** is excluded (revision 13), and Fork on real traces in LP, as in `PROOF-E2.md`; the probability of Fork,
  and of not LP, is not bounded. Neither is the price of an eclipse.
- **Adv_fb^Q** is a parameter. For format D40, `PROOF-E2-E2E.md` 4.4 specifies a WOTS+ leaf with 40-byte values (F3);
  its security there is a sketch.
- **Seed guessing** (W6) is excluded; with an untweaked derivation it is about 2^112 at 2^32 wallets with 256-bit
  seeds. `PROOF-E2-E2E.md` treats it under W6' (320-bit roots; Lemma W, proved in draft), with the fallback leaves,
  inner commitments and ledger assumptions.
- **Salt generation** (review item 8): the bound N_A^3 2^-257 on B_salt holds under the policy W9 of `PROOF-E2.md` (1.6,
  4.2 item 1), with its premise R that candidate root inputs are pairwise distinct and chosen on the owner side
  (otherwise equal post-quantum leaf data, which W6 alone does not exclude; discharged for seed-derived wallets in
  `PROOF-E2-E2E.md` 3.4). Revision 7: the conditional law is claimed only for the F3 leaf B = Leaf40(0xC8, P || R_fb),
  from the independence of the root domain SE2D/leaf given the Der outputs and the WOTS computations; N_A is the sum
  of the setup caps. Any other post-quantum leaf under B needs the same three facts (`PROOF-E2.md` 4.2 item 1).
- **Recovery** (round 9; round 10): premise DESC (section 2) is assumed, not enforced here; a rebased address is
  outside both theorems. Round 10 showed that the wallet procedure of `PROOF-E2-E2E.md` revision 4 does not discharge
  DESC; that note's recovery theorem must. Under birth binding a rebase is a new creation slot (section 9.7).
- **Record inclusion** (round 9): the theorems do not use the signer's inclusion proof (a false one only makes the
  owner's pointer fail); Fork keeps every body divergence under a checked header. A wallet outside W9 gets only the candidate count N_T'^3 2^-257, 2^-125 at N_T' = 2^44, which fails the
  per-query criterion at Q = 1. Section 7.1 removes the event.
- **Cited, not re-derived here:** Zhandry's Bernoulli bound 8 lambda q^2 (CRYPTO 2012; restated as Theorem 7.2 of ECCC
  TR12-140); Theorem 7.3 and Corollary 7.5 of ECCC TR12-140 and Theorem 3.1 of the arXiv v3 preprint of Zhandry 2015,
  whose statements and proof steps we read and whose constants we recomputed (section 5.2), but whose proofs we did not
  re-check line by line; the journal version of Zhandry 2015 (Theorem 7, section 3.2), not read by us (paywalled), in
  the round-9 reviewer's reading; Lemma H's per-omega core, from `PROOF-E2.md` 5.2.
- **Other review items.** Items 4 to 8 of round 7 (classical Fact G, coupling of repeated owner evaluations in the
  classical experiment, liveness L5, the broadcast tip, salt distribution) concern `PROOF-E2.md` and are answered there.
- **Checking.** Revision 1 (SP) was checked by one AI agent (`PROOF-E2-CHECK3.md`); revision 2 by the external reviewer
  of round 7; revision 3 by a second AI agent (`PROOF-E2-CHECK4.md`, no break); revision 4 by the external reviewer of
  round 8 ("GO after local corrections"); revision 5's edits by a fifth AI agent (`PROOF-E2-CHECK5.md`); revision 6 by
  the external reviewer of round 9 ("GO" for the theorem's own terms, "NO-GO" end to end); revision 7 by a sixth AI
  agent (`PROOF-E2-CHECK6.md`, no break); revision 8 by the external reviewer of round 10 (conditional GO retained for
  the theorem's own terms). Revision 9's edits (section 20) are unchecked. No human has checked any of it.

## 11. Checks run

**Revision 13.** `proof_e2_r15.py` is new (`python3 -I -B`, standard library only; output `proof_e2_r15.out`,
byte-identical on a second run; F1 to F7, shared with `PROOF-E2.md` revision 15). For this file: F1 why the procedure
must be frozen per release; F2 Fork_P = Fork on the LP0 runs of an exact toy ledger (Lemma FP); F3 the two events off
LP0; F4 the extraction A2, B1, B2 for Fork_P and the truncation of T_P on a toy whose verdicts may be wrong, as in a
masked run; F6 N_e, 64 N_e and the record term (c), 2^-35.15 at Q = 2^128; F7 the text. Reruns of every earlier
`proof_e2_*.py`: section 28.

**Revision 12, second part.** `proof_e2_r14b.py` is new (`python3 -I -B`, standard library only; output
`proof_e2_r14b.out`, byte-identical on a second run; 6 of 6 checks). For this file: E1 the transcript-only procedure
behind S4' under TD and under TV with CB (toys); E4 the domain constants of 9.7's mass bound; E5 the figures; E6
the text (the TD condition in both theorem statements and status rows, section 26 corrected). Reruns of every
`proof_e2_*.py`: `PROOF-E2-E2E.md` section 21.

**Revision 12.** `proof_e2_e2e8.py` is new (`python3 -I -B`, standard library only; output `proof_e2_e2e8.out`,
byte-identical on a second run; 7 of 7 checks). For this file: X1 the TB prefix event (exact toys: the repeat bound,
the fresh-salt coupling until a repeat, and why the bounded-count allowance does not bound the uncapped run); X2 the
sharper discard bound and the per-A exponents -1243.252979590 (I) / -1139.252979590 (II) to 100 digits; X4 the
figures with eps_TB explicit, digits unchanged; X5 the absorption ratio; X7 the text. Reruns of every `proof_e2_*.py`:
`PROOF-E2-E2E.md` section 20.

**Revision 11, second part.** `proof_e2_r13b.py` is new (`python3 -I -B`, standard library only; output
`proof_e2_r13b.out`, byte-identical on a second run; 6 of 6 checks). For this file: T1 the TB charge eps_TB (the
counting bound against the exact probability on six small populations); T2 the figures with eps_TB added, digits
unchanged; T3 Coinc' inside B_treeown+ or not Good' (exact toy); T4 an unheld slot uniform for V in Good' only; T5 the
N_X rule; T6 the text. Reruns of every `proof_e2_*.py`: `PROOF-E2-E2E.md` section 19.

**Revision 11.** `proof_e2_e2e7.py` is new (`python3 -I`, standard library only; output `proof_e2_e2e7.out`,
byte-identical on a second run; 6 of 6 checks). For this file: H1 the reference run Ref coupled to the masked run on
two exact toys (the swap preserves the joint law for every pool partition; pointwise agreement on Gamma; differences
only on Coinc'; no unheld slot determines an answer in Ref; the projected masses and the Spoof step); H2 the tree
exception charged once outside; H3 delta_R absorbed in the salt term; H4 the figures, equal to external review round
12's digits at 9 decimals; H5 the TB cap; H6 the text.

**Revision 10, second part.** `proof_e2_r12b.py` is new (`python3 -I -B`, standard library only; output
`proof_e2_r12b.out`, byte-identical on a second run). For this file: P1 the exact values behind the rounded exponents;
P2 the routes through Lemma BCP with the charged Spoof bound (not established for RC0); P4 the order of the hybrids
and the kept-masked case on an exact toy; P5 the text. Reruns of every `proof_e2_*.py`: `PROOF-E2-E2E.md` section 16.

**Revision 10.** `proof_e2_e2e6.py` is new (`python3 -I`, standard library only; output `proof_e2_e2e6.out`,
byte-identical on a second run). For this file: G1 the same-label collision 2/N - 1/N^2 and its split; G2 sorted
branch inputs and aliases; G3 Lemma DP on an exact toy (the pool run equals the masked run for all 81 policies;
revision 9's per-label construction differs for all 81); G5 the display and its figures, the honest fallback
(-130.54 / -122.54) and the withdrawn honest-call route; G6 the rounding of the two birthday exponents; G7 the text.

**Revision 9, final pass.** Every `proof_e2_*.py` rerun with `python3 -I -B`, before and after the edits;
`proof_e2_r11b.py` is new (output `proof_e2_r11b.out`; C1 and C2 concern this file: the restore scan's tree values
under Lemma D per label, with B_treeown enlarged, against the two other accountings, and Lemma D's step on an exact
toy; superseded by revision 10's G3 and G5). Details, and the saved outputs that differ for stated reasons, in `PROOF-E2.md` 11 and 14.9.

**Revision 9.** Every `proof_e2_*.py` rerun with `python3 -I`, before and after the edits; `proof_e2_r11.py` is new
(output `proof_e2_r11.out`; B1 to B7 the birth-binding counts, the coupling on an exact toy with its controls, and the
figures of 9.7; F1 the Fork definitions on an exhaustive toy ledger; T1 the text of both notes). Details, and the two
saved outputs that differ for stated reasons, in `PROOF-E2.md` 11 (revision 11).

**Revision 7.** Every script rerun with `python3 -I`, before and after the edits; every saved output is byte-identical
except `proof_e2_r6.out` (Y5's line counts, as before); `proof_e2_r9.py` is new (14 of 14, output `proof_e2_r9.out`;
N1, N2, N5 and N6 concern this file: the T* count, the case split of 5.3 step 6 on a toy ledger, the round-9 figures,
the two constants). Details in `PROOF-E2.md` 11 (revision 9).

**Revision 6.** Every script rerun with `python3 -I`; every saved output is byte-identical except `proof_e2_r6.out`
(Y5's line counts, as before); `proof_e2_r8.py` is new (17 of 17, output `proof_e2_r8.out`; R1 and R8 concern this
file, R9 checks its text). Details in `PROOF-E2.md` 11 (revision 8).

**Revision 5.** All rerun for revision 5 with `python3 -I`, standard library only. Before the edits every saved output reproduced byte
for byte; after them every one still does, except two, for stated reasons (`PROOF-E2.md` 11): `proof_e2_sim.py` gained
S13 (34 of 34, new output saved; revision 6's kept as `proof_e2_sim_r6.out`), and `proof_e2_r6.py` prints the notes'
line counts, which grew (one line; `proof_e2_r6.out` kept as revision 4's record).

| Script | Result |
|---|---|
| `proof_e2_r7.py` (new, shared with `PROOF-E2.md` revision 7) | 27 of 27; output `proof_e2_r7.out`; Z1, Z2, Z6, Z7, Z8 and Z10 concern this file |
| `proof_e2_r6.py` (shared with `PROOF-E2.md` revision 6) | 18 of 18; identical to `proof_e2_r6.out` except Y5's line-count line; Y4 and Y5 concern this file |
| `proof_e2_check4.py` (the third checker's) | 22 of 22; output byte-identical to `proof_e2_check4.out` |
| `proof_e2_r5.py` | 21 of 21; output byte-identical to `proof_e2_r5.out` |
| `proof_e2_qrom3.py` | 26 of 26; output byte-identical to `proof_e2_qrom3.out`; about 18 s |
| `proof_e2_qrom.py` | 13 of 13; output byte-identical to `proof_e2_qrom.out` |
| `proof_e2_r4.py` | 14 of 14; output byte-identical to `proof_e2_r4.out` |
| `proof_e2_r3.py` | all checks pass; output byte-identical to `proof_e2_r3.out` |
| `proof_e2_check3.py` | 12 of 12; output byte-identical to `proof_e2_check3.out` |
| `proof_e2_check.py` | 5 of 5; output byte-identical to `proof_e2_check.out` |
| `proof_e2_bounds.py` | all conditions hold; output byte-identical to `proof_e2_bounds.out` |
| `proof_e2_sim.py` | 34 of 34 with S13 (revision 7 of `PROOF-E2.md`); new output saved in `proof_e2_sim.out` |
| `proof_e2_lemmas.py` | 11 of 11 (no saved output) |

`proof_e2_qrom3.py`:

- **X1** (item 1). Shared salt and chain position, 5-value domain, every assignment. All assignments: 125 of 125 groups
  leak, and an answer different from F_A implies z = x (posterior 1). Good: 0 of 60.
- **X2** (item 2). The reviewer's AC counterexample (single chain, Lambda = 1, L = 2, e_0 = 1), 6-value domain, every
  assignment of (g_0, g_1, g_2, U(0,0), U(1,0), U(1,1)), chain, key and record points, the owner commitment, two phases.
  All assignments: phase 1 leaks in 1,296 of 1,296 groups, and G_c(X_a) != c implies b = a (posterior 1). Good': 0 of
  360. Revision 2's R4 toy: 0 leaking groups over permutations (what it tested), 4 over all assignments.
- **X3** (Lemma L, SP, m = 2). Two addresses sharing a salt, keys in one (sigma, e) slot, a two-key owner commitment,
  three phases. All assignments: 1,296 of 1,296 groups leak in phase 1. Good: 0 in every phase. Good-projected mass of
  every point at most (matchable hidden coordinates) / N, exactly.
- **X4** (item 3). Largest r(x): 2 off Good', 1 on it, in the X2 toy; deployment ranges 128 (SP) and 130,944 (AC).
- **X5** (Lemma D). Two addresses created in turn: on Good' alpha's candidate slots are unread before its creation; off
  Good' the first address's root computation reads them.
- **X6.** p_Good / (N - Z + 1) <= 1 / N and the two-coordinate form, exactly for N <= 12; Z, J and Pr[not Good] at both
  budgets and value profiles.
- **X7.** (a) The reviewer's round-7 table reproduced to four decimals. (b, c) Every revision-3 row, crossovers and the
  per-query criterion. (d) The optional variant's figures, if proved.
- **X8.** pi^2 (2q)^3 / 3 < 27 q^3; every D40 crossover moves by < 0.01 with C = 2^60 in place of 216. (Revision 5's
  constant 632 (q + 1)^3 is checked in `proof_e2_r7.out` Z6.)
- **X9.** The optional variant on the X2 and X3 toys: no leak over all assignments.

The toys are exact for their sizes (no sampling), and equal patterns imply equal laws of the whole oracle sequence, so
they cover every adversary on those toys. They do not prove Lemmas L, L', D, H or S' in general; the proofs are the
prose above.

## 12. Prior work and credit

- **The external reviewer.** Round 6 (`REVIEW-R6.md`): the counterexample to Claim Q2.1, the hypotheses H1 to H3 and S1
  to S5, the unconditioned coupling, the explicit constant 216, the one-call construction's existence. Round 7
  (`REVIEW-R7.md`): the counterexample to revision 2's Lemma L (item 1), the counterexample to Lemma L' (item 2), the
  counter-range point (item 3), the S1' equality case (item 9), the disjointness conditions D1 to D5 for Lemma D, the
  derivation path of 216, the corrected low-cost row and the per-query criterion (item 10), the Good-projected hybrid
  with p_Good = (N)_Z / N^Z and the bound J, and the whole-B salt with explicit index (section 7.2). The repair in this
  revision follows the reviewer's outline; the write-up and the toys are ours. Round 8 (`REVIEW-R8.md`): the omitted
  key-point case under AC and the coarse alternative (item 1), the counterexample showing that private registers
  correlate with hidden keys (c = H_c(X_K), item 2), the corrected source of Theorem 7.3 and the two-verification-query
  step (item 8), the removal of the exact-match claim (item 9), and the candidate-leaf prefix collision in the optional
  variant (item 10). On item 8 we read the arXiv v3 proof (not the journal version) and adopted a larger constant than the reviewer's
  27 (q + 2)^3 / N. Round 9 (`REVIEW-R9.md`): our reason was wrong; the published 2015 version keeps 27 (q + 2)^3 / N for
  general domains by a range enlargement (the reviewer's reading of its Theorem 7 and section 3.2; we kept 632 as
  conservative, section 5.2); also the route that defines the record targets from the actual block bodies of the
  authenticated headers (5.2 (c)), the precise root-domain independence for the F3 leaf (section 0, 2), and the
  recovery rebasing attack behind premise DESC (section 2).
- **Hybrid and one-way to hiding:** Bennett, Bernstein, Brassard and Vazirani (1997); Unruh (2014, J. ACM 2015);
  Ambainis, Hamburg and Unruh (CRYPTO 2019).
- **Marked search, small-range distributions and collisions:** Zhandry, "Secure identity-based encryption in the
  quantum random oracle model" (CRYPTO 2012), the polynomial-degree bound behind 8 lambda q^2; Zhandry, "How to
  Construct Quantum Random Functions" (FOCS 2012; ECCC TR12-140; ePrint 2012/182), Theorem 7.2 (that bound restated),
  Theorem 7.3 and Corollary 7.5 (small-range distributions, l(q) = pi^2 (2q)^3 / 3 < 27 q^3); Hulsing, Rijneveld and
  Song (PKC 2016); Zhandry, "A note on the quantum collision and set equality problems" (Quantum Information and
  Computation 15, 2015; arXiv 1312.1027), Theorem 3.1 and its sections 3.1 to 3.4. Revision 4 attached the title of the
  CRYPTO 2012 paper to Theorem 7.3; corrected.
- **The alternative route, not used:** Zhandry (CRYPTO 2019), the compressed oracle; Chung, Fehr, Huang and Liao (2021).
- **Phase kickback:** Cleve, Ekert, Macchiavello and Mosca (1998).
- **Game playing, lazy sampling, deferred decisions, sampling without replacement:** Bellare and Rogaway (EUROCRYPT
  2006); the principle of deferred decisions (for example Motwani and Raghavan, Randomized Algorithms, 1995).
- **The per-key counter mask** is a direct use of lazy sampling; we have not traced a published source for this exact
  form and claim nothing for it beyond its use here.
- **Project sources:** `PROOF-E2.md` (revision 11); `PROOF-E2-E2E.md` (revision 4) and its revision 5 (RC0, Theorem RC, Lemma BB); `REVIEW-R9.md` (round 9); `REVIEW-R10.md` (round 10); `PROOF-E2-QROM-r2.md`, `PROOF-E2-QROM-r3.md` and
  `PROOF-E2-QROM-r4.md` (revisions 2, 3 and 4 of this file); `PROOF-E2-CHECK.md`, `PROOF-E2-CHECK3.md` and `PROOF-E2-CHECK4.md` (AI checkers). The exact
  log-convexity argument of section 6 is the third checker's.

## 13. Revision 2: the check-3 findings that concern this file (kept)

| Check-3 finding | What was done |
|---|---|
| 2 (error): record inputs can have 255 member fields | Fixed: member fields only for well-formed inputs (sections 2, 3, Corollary P, 5.2 (c)). |
| 3 (gap): the theorem needs SP | Fixed: SP named everywhere; Theorem 1-Q' under AC in section 9 (repaired again in revision 3). |
| 5 (unclear): one wrong sentence in section 3 | Fixed. |
| 6 (unclear): intent event and the constant 216 | Event over classically evaluated templates; constant now derived as far as section 5.2 says (revision 3). |
| 9 (unclear): what "met" means | Fixed; replaced in revision 3 by the per-query criterion over 1 <= Q <= 2^128. |
| 10 (c): "A1" used for two things | Fixed: SP. |

## 14. Revision 3: the round-7 review (`REVIEW-R7.md`), quantum items

| Review item | What was done | Status |
|---|---|---|
| 1 (blocking): SP Lemma L claims unconditional independence | Statement withdrawn, kept and marked false. Event Good = injective owner-value table defined (section 2). Masked run defined on every branch, with a tie rule for shared owner points (section 3). New Lemma L: conditional exchangeability on Good, proved by the reviewer's induction (distinct values, mask slots independent of the hidden assignment, terminal slot unread until exposure, memoized owner inputs, owner choices reading no hidden bits) and a lazy run sampling without replacement. Lemma H applied to the Good-projected experiment; Corollary P gives mu_k^Good <= p_Good 64 m / (N - Z + 1) <= 64 m / N. Example reproduced (X1). | proved (unchecked) |
| 2 (blocking): AC Lemma L' counterexample | Counterexample written out (section 1.3) and reproduced exhaustively (X2, posterior exactly 1). Every candidate output put in the injective table (Good', section 9.2); J <= N_A 2^24 L + N_A K; Pr[not Good'] < 2^-189 (budget I), < 2^-173 (budget II) at n_v = 40, 2^-125 / 2^-109 at n_v = 32. Lemma L' and Corollary P' re-proved on Good'; on Good' no group of the toy leaks. Explained why R4, T2 and C4 missed it (injective assignments only). | proved (unchecked) |
| 3: counters can exceed 64 under AC | Both: the range is defined on every branch (r_max = 64 m under SP, 64 m L = 130,944 under AC, W sampled for every s < r_max), and on Good / Good' r <= 64 (X4). | done |
| 9: S1' requires w < t | S1' now allows w <= t with the withdrawal processed first at equality; the distinguisher assigns u(x) only to opened, non-withdrawn points (section 4). Used by (d) under AC. | done |
| Lemma D: explicit disjointness, collision-aware | Conditions D1 to D5 stated and used; statement restricted to Good'; tree-value collisions left to event (f) and bounded in the run of Lemma D; X5 shows the failure when prefixes collide. | proved on Good' (unchecked) |
| Constant 216 | Derivation added (Zhandry 2012 Thm 7.3: pi^2 (2q)^3 / 3 < 27 q^3; Zhandry 2015 reduction with two verification queries: (q + 2)^3), with references; the step from 27 to 216 is cited through the reviewer, not re-derived; robustness to C <= 2^60 checked (X8). | cited |
| 10: low-cost headline inherits two-chain numbers | Headline now uses the AC single-chain row: 2^140.2646 / 2^136.2652, bound at 2^128 2^-24.5292 / 2^-16.5303. The reviewer's whole table is reproduced to four decimals by script (X7 (a)). Every figure labelled "crossover of the displayed upper bound". Per-query criterion defined over 1 <= Q <= 2^128 with B(Q) / Q and evaluated per row (section 6). | done |
| Suggested simplification (whole-B salt, explicit index) | Written as an optional variant (section 7.2): it removes the injectivity event, the factor L, the factor m and two constants, but not the single-chain leaf mass, so no headline figure improves; toys X9 support it; five items listed that need proving. Not the main construction. | sketch |
| 4 to 8 (classical Fact G, coupling, liveness, broadcast tip, salt distribution) | Not in this file (`PROOF-E2.md`). Section 8 deletes revision 2's loose sentence about B_pre; section 10 states the salt assumption this file depends on. | not here |

Small corrections: revision 2's AC one-chain n_v = 32 budget-I figure 2^110.94 is 2^111.00 (its own script); its
note that the AC n_v = 40 rows were "constants <= 2^-137" now names the AC constant Pr[not Good'] separately.
Nothing in the round-7 review was disputed.

## 15. Revision 4: the third AI check (`PROOF-E2-CHECK4.md`), findings that concern this file

The checker (an AI agent) found no error in revision 3 and no break of Lemmas L, L', D or S'; its exhaustive quantum toy
(K6: a two-member group record disclosed in two stages across two addresses sharing a salt) leaks on no group on Good
and leaks off Good. Revision 4 changes no lemma, no proof step and no figure. Nothing was disputed.

| Finding (severity) | What was done |
|---|---|
| 7 (ok, optional): the endpoint maximum of B(Q)/Q holds exactly by log-convexity | Argument written in section 6; Y4 of `proof_e2_r6.py` checks convexity on every row. |
| 14 (gap): "W0 to W7" in sections 0 and 9; B_salt justified by "accepted salts are uniform" | Sections 0 and 9 say W0 to W10; B_salt cites W9 and the cross-wallet premise in sections 0, 2, 6 and 10. |
| 15 (unclear): references to `PROOF-E2.md` revision 4; the n_v = 32, b = 256 row; V used for two things | The file points to revision 6; the b = 256 row of section 0 is given per model (AC one chain at n_v = 32: 2^108.27 / 2^104.27, `proof_e2_qrom3.out` X7 and `proof_e2_r6.out` Y4); the signer's view is View(tau) in 5.2 (c), 5.3 and 9.4. |
| 17 (ok): status word of the optional variant | "sketch" here; `PROOF-E2.md` now uses the same word. |
| 1-6, 16, 18 (ok) | No change. |

## 16. Revision 5: the round-8 review (`REVIEW-R8.md`), items that concern this file

The round-8 reviewer examined revision 4 and found no remaining fundamental counterexample to the Good/Good' argument,
the projected hybrid, Lemma S' or Lemma D, reproduced every D40 figure, and asked for local corrections. Revision 5
makes those that concern this file; items 3 to 7 concern `PROOF-E2.md` (its section 14.4) and item 11 and the
end-to-end work are in `PROOF-E2-E2E.md`. Nothing was disputed; on item 8 the adopted constant is larger than the one
the reviewer proposed. Revision 4 is kept as `PROOF-E2-QROM-r4.md`. Nothing below has been checked by anyone.

| Review item | What was done | Status |
|---|---|---|
| 1: Corollary P' omits the key-point case f_i hidden, g_{q(i,0)} exposed (i < i_0 after a release at i_0) | Three cases written out (9.3); the omitted one fixes the index through the exposed g and needs the hidden f_i to match, 1/N; per point m (1 + L/N)/N as before, and the coarse m L/N; both below 64 m L / N, so eps_S' is unchanged. Z1: exact projected masses on a toy with and without a release. | proved in draft (unchecked) |
| 2: Lemma L's "every register outside the owner's secret registers" is too broad | Restated for the public transcript and the adversary-accessible registers, every private register traced out; factorisation sum_tau p(tau) \|tau><tau\| (x) Unif(A(tau)) (x) rho_A(tau) stated; Corollary P and Lemma D read only that; the reviewer's example (c = H_c(X_K)) quoted; Z2. | proved in draft (unchecked) |
| 8: the source of Theorem 7.3 and the constant | Sources read and cited: Zhandry, "How to Construct Quantum Random Functions" (ECCC TR12-140), Theorem 7.3 and Corollary 7.5 (l(q) = pi^2 (2q)^3 / 3 < 27 q^3); Zhandry 2015 (arXiv 1312.1027), Theorem 3.1: C' (q + 2)^3 / N for M <= 2N (two verification queries), 24 C' (q + 1)^3 / N = 64 pi^2 (q + 1)^3 / N for a general domain. (q + 2)^3 <= 8 (q + 1)^3 derived. Decision: 632 (Q + N_I + 1)^3 2^-512, neither 27 (q + 2)^3 (valid only for M <= 2N) nor revision 4's 216 (q + 2)^3 (not implied for HI's domain). Every displayed row unchanged to four decimals (Z6). The Bernoulli bound is attributed to Zhandry CRYPTO 2012, restated as Theorem 7.2 of TR12-140. | derived from the published statements (their proofs not re-checked line by line) |
| 9: section 6 says a real multi-target search "matches" the tree crossover | Removed; the generic vulnerability is kept with its estimate sqrt(2^b / N_T) over realisable nodes; N_T' counts discarded candidates and the constant 8 alone is 1.5 bits (Z8). | done |
| 10: optional 7.2 overstates (candidate-leaf prefixes can still collide) | 7.2 now says which aliasing the whole-B salt removes (chain, key, record tweaks) and which it does not (leaf inputs, untweaked by B); a prefix-collision event B_pref is kept, N_A^2 2^-(2n+1) (two chains) or N_A^2 2^-(n+1) (one chain), or B must enter the leaf hash; Z7 shows the leak. | sketch |
| Status, references | Header and status table at revision 5; `PROOF-E2.md` revision 7 cited; premise R of the salt bound named in sections 0, 2, 6, 10; checking history updated (round 8 reviewed revision 4). | done |

## 17. Revision 6: the fifth AI check (`PROOF-E2-CHECK5.md`), findings that concern this file

The check found every round-8 correction of this file made (items 1, 2, 8, 9 and 10), reproduced every figure with its
own script, and listed three small points. Revision 6 changes no lemma and no figure. Revision 5 is kept as
`PROOF-E2-QROM-r5.md`. Nothing below has been checked by anyone.

| Check-5 finding | What was done | Status |
|---|---|---|
| 2: Lemma L's proof still says the G-run and the lazy run have "the same joint law of transcript and state" | Now "of the public transcript and the adversary-accessible registers", as the statement and the following paragraph say (section 3). | done |
| 8: "(Q + N_I + 2)^3" left in section 6's log-convexity argument; C' not read from ECCC TR12-140 | Expansion corrected to (Q + N_I + 1)^3. Corollary 7.5 read from the PDF served at the ECCC report page: l(q) = pi^2 (2q)^3 / 3 < 27 q^3, so C' = 8 pi^2 / 3 (section 5.2; `proof_e2_r8.out` R8). | done (statements read; proofs not re-checked line by line) |
| 18: out of sync (W6 at 256 bits; premise R pending) | Sections 0, 2, 6 and 10 now say: seed guessing excluded (W6), end to end W6' and Lemma W in `PROOF-E2-E2E.md`; premise R in its revision 8 form (distinct inputs, owner-side choice) and discharged in draft there; Adv_fb^Q's F3 leaf specified there as a sketch. Under SP and AC every B_alpha is fixed at setup, so N_A is already the per-wallet cap count that `PROOF-E2.md` 4.2 item 1 now uses. | done |
| Reruns | Every script rerun (`PROOF-E2.md` 11, revision 8 paragraph); `proof_e2_r8.py` is new. | done |

## 18. Revision 7: the round-9 review (`REVIEW-R9.md`), remarks that concern this file

The round-9 reviewer examined revision 6 with `PROOF-E2.md` revision 8 and `PROOF-E2-E2E.md` revision 2: "GO" for the
theorem's own terms, with recomputed log2 B_E2(2^128) = -24.529242 (I) and -16.530315 (II) for the single-chain AC D40
row and log2 B(1) about -161 / -137 (kept in sections 0 and 12 of `PROOF-E2.md`; `proof_e2_r9.out` N5); "NO-GO" end to
end. Revision 7 changes no lemma's statement and no figure. Revision 6 is kept as `PROOF-E2-QROM-r6.md`. Nothing below
has been checked by anyone.

| Round-9 remark | What was done | Status |
|---|---|---|
| Lemma IA: targets from the actual block bodies of the authenticated headers; do not narrow Fork | 5.2 (c) S4', 5.3 step 6 and 9.4 use T*(X) (creation bodies of View(tau_g)'s headers, ordinals below 6,553), a function of the classical transcript before tau_g <= t(X); count 64 N_e unchanged; B1/B2 split on full blocks, so a different body under a checked header is Fork; no step uses the inclusion proof (5.3); N2. | proved in draft (unchecked) |
| Premise R: the root-domain independence for (0xC8, P \|\| R_fb); no general subtree sentence; N_A = sum of setup caps | Sections 0, 2 and 10 now claim the salt law only for the F3 leaf, from the independence of SE2D/leaf given the Der outputs and the WOTS computations, with sampling without replacement; N_A is the sum of setup caps (under SP and AC every B_alpha is fixed at setup). | proved in draft in `PROOF-E2.md` 4.2 item 1 (unchecked) |
| Constant 632: the published 2015 version keeps 27 (q + 2)^3 / N for general domains (Theorem 7, its 3.2) | 5.2 now separates what we read (arXiv v3: 24 C' (q + 1)^3 / N) from the journal version (reviewer's reading; paywalled, not read by us); the wrong sentence of revisions 5 and 6 is withdrawn; 632 kept as conservative, valid under either reading; N6 shows both constants give the same rows. Sections 0 (status table), 10 and 12 follow. | cited; correction made |
| Recovery rebasing | Premise DESC added to the assumption on secrets (section 2) and to the exclusions of section 0; the birth-parameter alternative is described with the reason it needs an AC update (t_alpha fixed at creation instead of setup). | assumption |
| Status, references | Header, status table, checking history (section 10) and sources (section 12) at revision 7; `PROOF-E2.md` revision 9 cited. | done |

## 19. Revision 8: the sixth AI check (`PROOF-E2-CHECK6.md`), findings that concern this file

The sixth check examined revision 7 with `PROOF-E2.md` revision 9 and `PROOF-E2-E2E.md` revision 3: no break, every
figure reproduced independently (its script `proof_e2_check6.py`, 12 of 12). Revision 7 is kept as
`PROOF-E2-QROM-r7.md`. No lemma's statement and no figure changes. Nothing below has been checked by anyone.

| Check-6 finding | Category | Revision 8 |
|---|---|---|
| 11: a creation body kept private is not a function of the classical transcript that S4' needs (5.2 (c)) | gap | A creation body is now the body of a block **published** (delivered to an honest party) before tau_g, as `PROOF-E2.md` revision 10 defines it in 2.2; it is part of the public transcript, so S4' holds as stated. A body held only by the adversary gives a placeholder, hence Fork if final (section 0's exclusion list says so). This adds a case to Fork; it does not narrow it. The checker's other option (a body counts once it is copied into an environment register by deferred measurement) was not taken, because it would make the target set depend on when the simulator measures. No count changes (64 N_e). |
| 8: the header and the sources still cited `PROOF-E2-E2E.md` at its revision 2, as under rewrite | unclear | Header and sources now cite `PROOF-E2-E2E.md` revision 4 and `PROOF-E2.md` revision 10. |
| 13: "coins" means random bits in this file but UTXOs elsewhere | unclear | Section 2 (assumption AC), Lemma H's omega and Lemma L's registers and lazy run now say "random bits". "Coins of alpha" in 5.3 means UTXOs, as in Bitcoin usage, and is kept. |
| 14: the corrected explanation of 632 | ok | Nothing to do: 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3 for q >= 0, checked by the checker (K9) and by `proof_e2_r9.out` N6. |

Reruns: see `PROOF-E2.md` section 11 (revision 10).

## 20. Revision 9: the round-10 review (`REVIEW-R10.md`), items that concern this file

The round-10 external reviewer examined revision 8 with `PROOF-E2.md` revision 10 and `PROOF-E2-E2E.md` revision 4:
conditional GO retained for the theorem's own terms, NO-GO end to end. Revision 8 is kept as `PROOF-E2-QROM-r8.md`.
No lemma of revisions 3 to 8 changes its statement; section 9.7 is new. No displayed figure changes. The reviewer's
examples are credited to the reviewer. Nothing below has been checked by anyone.

| Round-10 item | Revision 9 | Status |
|---|---|---|
| Fork redefined with published bodies, not enlarged; prove the theorem directly for the new event | Section 0's exclusions and 5.3 step 6 say "redefined"; the proof uses only that the creation body is valid, published before the release and a function of the transcript (`PROOF-E2.md` 2.2) | done |
| Garbage body published first under a genuine header | Creation body = first **valid** published body; 5.2 (c): the validators' verdicts before X opens are answered from rho (S3'), so T*(X) stays a function of rho and the transcript (S4') | done; unchecked |
| Body availability as a ledger premise; header common prefix | Pointer to AV, CB and Fact F2 of `PROOF-E2.md` 2.2 in section 0 | done |
| DESC wording; RC3 does not discharge DESC | Section 2: "no derivation label is reassigned to a different address or creation descriptor"; the round-10 counterexample summarised; discharge left to the recovery theorem of `PROOF-E2-E2E.md`; section 10 | done |
| Birth parameters in the secret derivation (round 9's open item; adopted as design B, rule RC0, in `PROOF-E2-E2E.md` revision 5) | Section 9.7: designs A and B; candidate set, factor L, Good' and J, Lemma D (D1 to D5) and the counts checked item by item under the coupling Lemma BCP; design B with Lambda and the variant fixed per label (c births per index, no restore; with a restore, plus Pr[Spoof]) and with them inside the birth (through the coupling not established); the pre-sampled re-count, that note's Lemma BB, checked item by item (B8); a first wording with Spoof inside eps_G' withdrawn; Theorem 1-Q' unchanged; Lambda or variant at creation with sh-fold counts and a corrected table; pre-sampling every descriptor shown to fail; 9.6 updated | proved in draft; unchecked |
| Status, references | Header, status table, section 10, section 11 at revision 9; `PROOF-E2.md` revision 11 cited | done |

## 21. Revision 9, final pass: the seventh AI check (`PROOF-E2-CHECK7B.md`), findings that concern this file

The first pass of revision 9 was interrupted before the three notes were consistent. An AI agent checked the drafts
(this file's is kept as `PROOF-E2-QROM-r9-draft.md`): no break, no error. For this file it found one gap and one
unclear point; both are answered here. No lemma's statement and no displayed figure changes. Nothing below has been
checked by anyone.

| Check-7B finding | Category | Final pass |
|---|---|---|
| 2: 9.7 ("Counts") excludes the restore scan's leaf and root values of uncreated pairs from the tree targets because "their outputs are in no program on chain outside Spoof"; that is about usefulness, while Lemma S' needs targets fixed at setup (S4'); counting them would fail budget II (-122.54) | gap | 9.7 "Counts": **Lemma D per label** over the birth-indexed set C_lambda (D1 to D4 checked; the scan runs after the last creation), so T is at most N_T' values fixed at setup whichever pair is chosen, and the scan's values enter only B_treeown, now over N_T' + 2 N_A N_beta values (2^-204.1 / 2^-188.1); the honest-call count as a cross-check (-151.97 / -136.84); why term (b) still counts every pre-sampled chain. `proof_e2_r11b.out` C1, C2: no printed digit moves. |
| 3: a masked set defined by "never created" depends on future choices | gap (stated for `PROOF-E2-E2E.md` Theorem RC) | 9.7 "Tree inputs": the hidden set holds the pairs not created by time t; a pair leaves it at its creation (D4). |
| 12: stale cross-references | unclear | Header and sources: `PROOF-E2-E2E.md` revision 5; status row of DESC points to Theorem RC; 9.7's open list updated. |

## 22. Revision 10: external review round 11, recovery items that concern this file

Round 11 examined revision 9 with `PROOF-E2.md` revision 11 and `PROOF-E2-E2E.md` revision 5: conditional GO for the
main theorem under its premises; recovery GO for provenance, quantitative results on hold; end to end NO-GO. Revision
10 answers the items that concern section 9.7. Its other remarks (Lemma K(b) in the main note, Theorem F, the ledger)
are not handled here. Nothing below has been checked by anyone.

| Round-11 item | Revision 10 |
|---|---|
| Lemma D per label insufficient for the restore scan: the chosen point's input depends on beta*, so the never-chosen inputs are not fixed at setup (S1'); pre-issuance branch masks depend on the candidate leaf values | 9.7: **Lemma DP**, a pool of N_beta slots per label with a distinguished slot, the pool fixing every sorted branch input at setup; permutation invariance of the pre-issuance transcript and adversary state; issuance by a uniform bijection; never-issued labels specified; D and T fixed at setup; aliases in step 1; halt at the first Spoof; a distinguished leaf and root per potential label within N_T' (premise TB). Proved in draft; G3. |
| If the repair fails | Honest fallback: every potential leaf and root a target, -130.54 (I, met) / -122.54 (II, not met). |
| Charging scan evaluations as extra calls does not establish S' | Revision 9's cross-check withdrawn. |
| Sorted branches: either word can be the public B | Both orders counted, 2 m N_beta per input; eps_S' unchanged (G2). |
| Display should bound (BAD_rest or Spoof) and not Fork, or include the fallback term | 9.7, "The display". |
| -182.081841 / -166.081841 and -204.081136 / -188.081136 rounded the wrong way | 2^-182.08 / 2^-166.08 and 2^-204.08 / 2^-188.08 (G6). |

No displayed digit moves: 2^-24.527598 / 2^-16.530308 at Q = 2^128, composed 2^-23.972237 / 2^-15.974472, max log2
B(Q)/Q -151.972 / -137.000 composed (G5). Budget II's verdict now rests on Lemma DP.

**Reruns.** `proof_e2_e2e5.py` prints its saved output. Two older text checks now fail by design, as `proof_e2_check6.py`
did after revision 4: `proof_e2_r11.py`'s last check looks for this file's revision-9 header, and `proof_e2_r11b.py`'s
C6 looks for "C_lambda" (revision 9's Lemma D per label, withdrawn) and for "`PROOF-E2-E2E.md` (revision 5)" (now
revision 6). Their saved outputs are kept as the record and not overwritten.

## 23. Revision 10, second part: the eighth internal check (`PROOF-E2-CHECK8.md`), findings that concern this file

The eighth internal check examined revision 10 with `PROOF-E2.md` revision 12 and `PROOF-E2-E2E.md` revision 6: no
break; Lemma DP held on a larger exact toy (630 policies, adaptive and post-issuance queries, collisions). The answers
below are made here and in `PROOF-E2-E2E.md` (section 16 there, which lists every finding); the revision number stays
10. Nothing below has been checked by anyone.

| Check-8 finding | Answer in this file |
|---|---|
| 1 (gap). Lemma H "in the pool run" (9.7 by reference) | 9.7, "Order of the hybrids": Lemma H between Aux' and the masked run M with real leaf values (hidden set a function of H at the candidate leaf inputs and of the creation record, so H1 to H3 hold); Lemma DP evaluates only the right-hand side; Lemma DP's statement defines M's hidden set without "slots". P4. No figure moves. |
| 2 (gap). Step 1 omits a hidden pool branch input as the validator's branch input; Lemma DP (c) | 9.7 step 1: the case is event (a), charged through Q eps_S'; (c) says the branch input over slot 1 stays masked when an unheld slot repeats its value (Coinc', inside B_treeown+, same rule in both runs). No figure moves. |
| 3 (gap). D2's policy premise | 9.7 Lemma DP (a) cites RC3' of `PROOF-E2-E2E.md` 5.4 (any scan counts as a restore; a device that scanned never creates under that root again). Specification. |
| 4 (error). The routes through Lemma BCP | 9.7 "What remains open": not established for RC0; with the charged Spoof bound their budget-II maximum is -136.0 (P2). |
| 5 (nit). Rounding at Q = 1 | 9.7's display now reads "≈" with the exact -136.999999997. The tables of section 6 print the main theorem's maxima to three decimals; at budget II they too are nearest roundings of values a few 1e-9 bit above -137 (P1 gives -137.000000000 to nine decimals for Theorem 1-Q' as printed, above -137 in exact arithmetic), and are read as "≈". |
| 6 (nit). Truncated sentence "a creation unmasks exactly / values it exposes" | Completed in 9.7. |

The figures of this file do not move: 2^-24.527598 / 2^-16.530308 at Q = 2^128 for RC0 (composed 2^-23.972237 /
2^-15.974472), and Theorem 1-Q' as printed. End to end stays NO-GO (`PROOF-E2-E2E.md` section 7).

## 24. Revision 11: external review round 12, recovery items that concern this file

External review round 12 examined revision 10 with `PROOF-E2.md` revision 12 and `PROOF-E2-E2E.md`
revision 6: main theorem **conditional GO**; Theorem F **GO**; recovery **GO for provenance**, **quantitative GO after
the specified proof corrections**; end to end **NO-GO**. Revision 10 is kept as `PROOF-E2-QROM-r10.md`. Revision 11
changes section 9.7 only; `PROOF-E2-E2E.md` revision 7 (sections 5.5, 5.6 and 17) writes the same correction out in
full. **Nothing below has been checked by anyone.**

| Round-12 item | Answer in this file |
|---|---|
| Masses computed with "i.i.d. pool values" after issuance; false on a pool collision (within and across labels) | 9.7, "Projection on Gamma and the reference run": Lemma H projected on Gamma = Good' and not B_salt and not B_treeown+ for every call's mass, the classical hidden-call event included; masses bounded through the unhalted issued-only reference run Ref with tables C, D, coupled by C = R and D = H on the pool branch inputs and C = H and D = R elsewhere; agreement with M on Gamma up to the first Spoof; branch part 2 m N_beta 2^-n on Good' and not B_salt, other parts by Corollary P'; eps_S' = N_A 2^-n unchanged; no i.i.d. claim after conditioning. Proved in draft (H1). |
| Spoof through the reference run | 9.7, same paragraph: Pr_M[Spoof and Gamma] <= Pr_Ref[Spoof and not Coinc'] <= N_X N_A N_beta 2^-n (H1 (f)). |
| Tree exception charged once outside the hybrid | 9.7, B_treeown+ paragraph and the display: r + (sqrt(a) + h)^2 <= (sqrt(a + r) + h)^2; the printed display is an upper bound (H2). |
| Extraction: a leaf call at an uncreated candidate of another label receives R | 9.7 step 1: event (a), no longer counted as an owner collision. |
| TB a cap on the experiment | 9.7 term (d): N_T' = 16 N_A = at most 14 N_A candidate subtree evaluations in total plus two reserved values per label, enforced at setup (H5). |
| delta_R | Absorbed in Pr[B_salt] <= N_A^3 2^-257 (`PROOF-E2-E2E.md` 5.5; H3). |

The figures of this file do not move (H4, every digit equal to round 12's): 2^-24.527598014 / 2^-16.530308199 at
Q = 2^128 for RC0, composed 2^-23.972236621 / 2^-15.974472112, max log2 B/Q -151.972237 / -136.999999997, and at budget
II log2 B/Q = -143.974472 at Q = 2^128; Theorem 1-Q' as printed is unchanged. End to end stays NO-GO
(`PROOF-E2-E2E.md` section 7).

## 25. Revision 11, second part: the ninth internal check (`PROOF-E2-CHECK9.md`), points that concern this file

The ninth internal check examined revision 11 with `PROOF-E2.md` revision 13 and `PROOF-E2-E2E.md` revision 7: no
break, no wrong figure; 9.7's projected mass argument correct and complete up to its findings 1 and 3, its bullets
matching `PROOF-E2-E2E.md` 5.5 step by step. This part changes section 9.7 only; the revision number stays 11.
`PROOF-E2-E2E.md` section 19 lists every finding. **Nothing below has been checked by anyone.**

| Check-9 point | Answer in this file |
|---|---|
| 1 (gap). TB, term (d): a cap of E_ideal only, not carried to real wallets by Lemma W | 9.7 term (d): the capped experiment E_ideal^TB; the uncapped E_ideal adds eps_TB <= 2^(-1242.8 N_A) (I) / 2^(-1138.8 N_A) (II); written out in `PROOF-E2-E2E.md` 5.6 item 4. T1, T2: no digit moves. Proved in draft. (Revision 12, round 13: the derivation applied the delta_R allowance to the uncapped run; replaced by the prefix event and the sharper bound 2^(-1243.252 N_A) / 2^(-1139.252 N_A), section 26.) |
| 3 (unclear). The N_X cap in the unhalted reference run | 9.7 "Spoof": N_X is a rule of every run (a restriction on the adversary and the ledger, whatever the oracle answers), so it holds in Ref. T5. |
| 4 (nit). Uniform "without conditioning on Gamma" | 9.7 "Agreement": uniform for V in Good', without conditioning on not B_salt or not B_treeown+. T4. |
| 5 (nit). Coinc' and B_treeown+ | 9.7 B_treeown+ paragraph, "Spoof" bullet and Lemma DP (c): Coinc' is contained in B_treeown+ or not Good'. T3. |
| 6 (nit). What a law test detects | 9.7 "Coupling": D5 carries the law; "swap nowhere" and "swap everywhere" fail only the agreement test. |

The figures of this file do not move (T2): 2^-24.527598014 / 2^-16.530308199 at Q = 2^128 for RC0, composed
2^-23.972236621 / 2^-15.974472112, max log2 B/Q -151.972237 / -136.999999997, and log2 B/Q = -143.974472 at Q = 2^128
for budget II; Theorem 1-Q' as printed is unchanged. End to end stays NO-GO (`PROOF-E2-E2E.md` section 7).

## 26. Revision 12: external review round 13, recovery and TB items that concern this file

External review round 13 examined revision 11 (both parts) with `PROOF-E2.md` revision 13 and
`PROOF-E2-E2E.md` revision 7: main theorem **conditional GO** under pre-opening transcript determination of body*
(premise TV as quantified does not establish it); Theorem F **GO**; recovery **GO for RC(i)** and **quantitative GO for
RC(ii) and the recovery part of Lemma BB with local edits**; end to end **NO-GO**. It found the projection on Gamma, the
table swap, the agreement of M and Ref through the first Spoof on Gamma and the reference mass 2 m N_beta / 2^n correct,
and noted that the proof avoids uniformity after conditioning on not B_treeown+. Revision 11 is kept as
`PROOF-E2-QROM-r11.md`. Revision 12 changes section 9.7, this file's header and section 11, and 5.2 (c) (one sentence
pointing to premise TD of `PROOF-E2.md` 2.2, made with that note's revision 14; the first pass of this section said
"section 9.7 only", which omitted it; check 10 finding 2); `PROOF-E2-E2E.md` revision 8 (sections 5.5, 5.6 and 20)
writes the 9.7 edits out in full. **Nothing below has been
checked by anyone.**

| Round-13 item | Answer in this file |
|---|---|
| Salt-domain weighting: keep the good-salt restriction in every term using m; weight each domain bound by its measured query-domain probability under the reference distribution given Good' (weights sum to one); Corollary P' gives the normalization, so the max is justified for adaptive quantum queries: mu_k^Gamma <= N_A / 2^n | 9.7 "Masses": Gamma relaxed to Good' and not B_salt in every domain; a sum over admissible salt setups; weights omega_D(sigma) = Pr[w in D | Good', sigma]; each domain bound holds for every measured input given Ref's state, Good' and sigma; Corollary P' supplies the normalization; mu_k^Gamma <= max_D c_D / N = N_A 2^-n. Proved in draft. |
| DP post-issuance wording: a branch stays masked if any unheld slot has that sorted input, including a slot of another label | 9.7 Lemma DP proof (c). Wording only; the formal masking rule already said so. |
| TB prefix event (K = 14 N_A; repeated seed in the prefix <= C(K, 2) 2^-256 <= delta_R; fresh-salt coupling until a repeat; cap decided by the prefix); no bounded-count allowance over the uncapped run | 9.7 term (d): the prefix event, eps_TB = Pr[TB_fire and not Rep_K], and the sharper bound **eps_TB <= 2^(-1243.252 N_A) (I) / 2^(-1139.252 N_A) (II)**, proved in `PROOF-E2-E2E.md` 5.6 item 4 (`proof_e2_e2e8.out` X1, X2). Revision 11's 2^(-1242.8 N_A) / 2^(-1138.8 N_A) were true upper bounds, but their derivation applied delta_R to the uncapped run. Proved in draft. |
| eps_TB explicit; the capped display labelled | 9.7 "The display": the capped experiment E_ideal^TB is named, and the uncapped E_ideal adds eps_TB. |
| Ratio "less than 0.33333340" | 9.7 "The display": Pr[B_salt] is the charge for B_salt or Rep_K; the absorption ratio is less than 0.33333340 (0.333333392705147 at budget I; X5). |

The figures of this file do not move (`proof_e2_e2e8.out` X4, every digit equal to round 13's recomputation):
2^-24.527598014 / 2^-16.530308199 at Q = 2^128 for RC0, composed 2^-23.972236621 / 2^-15.974472112, max log2 B/Q
-151.972237 / -136.999999997, and log2 B/Q = -143.974472 at Q = 2^128 for budget II; Theorem 1-Q' as printed is
unchanged. Round 13's items on the ledger (the TV/AVT quantifier gap, the stopped form, population-wide ledger bounds),
Bitcoin content binding and the wallet and device premises are not this file's; end to end stays NO-GO
(`PROOF-E2-E2E.md` section 7).

## 27. Revision 12, second part: the tenth internal check (`PROOF-E2-CHECK10.md`), findings that concern this file

The tenth internal check examined this file's revision 12 with `PROOF-E2.md` revision 14 and `PROOF-E2-E2E.md`
revision 8 against external review round 13: no break, and no figure wrong; the TB prefix argument, the sharper
discard bound, the salt-domain weighting and premise TD were found correct. Its findings for this file are answered
here; the revision number stays 12. Script `proof_e2_r14b.py` (output `proof_e2_r14b.out`; a second `python3 -I -B`
run prints the same bytes). **Nothing in this section has been checked by anyone, and no human has reviewed any of
the notes.**

| Check-10 finding | Answer in this file |
|---|---|
| 2 (error). The only TD change was one sentence in 5.2 (c); the statements of Theorems 1-Q (section 0) and 1-Q' and their status rows omit TD; section 26 says "Revision 12 changes section 9.7 only", false since 5.2 (c) changed; the main note's "the same T*(X) in its 5.3 and 9.4" points to places with no TD pointer | Theorem 1-Q and Theorem 1-Q' (section 0) and their status rows now read "conditional on premise TD (or on TV with CB) of `PROOF-E2.md` 2.2"; 5.3 step 6 (case B1) and 9.4 carry the pointer; section 26 lists the 5.2 (c) sentence. E6 checks the text. |
| 4 (gap of scope; owned by `PROOF-E2.md`). TD is stronger than the proof needs: TV with CB also fixes body*, and the round-13 ambiguity lives only on CB failures | `PROOF-E2.md` 2.2, "Premise TV with CB": one transcript-only procedure P returns body* under TD, under TV with CB, and under a height-by-height mixture. 5.2 (c) now says that T(X) is read from P, which is a function of the transcript and rho before t(X) on every run and equals T*(X) under either premise, so S4' holds under either. E1 (toys). **Proved in draft**; the stopped-experiment proof stays open. |
| 9 (nit). The weighting display of 9.7 multiplies Good'-conditioned weights by per-point bounds and by Pr[Good' given sigma]; Corollary P' bounds the unconditioned joint probability for the non-branch domains, so the clean form uses mixed weights | 9.7 "Masses": the mixed weighting is written out (unconditioned weights for the non-branch domains, Good'-conditioned for the branch domain, summing to at most one), with the same result mu_k^Gamma <= max_D c_D / N = N_A 2^-n; E4 recomputes the constants (record 2^22.46, chain-top 2^26.46, branch 2^27.46, leaf 2^32 or 2^40). Presentation only. |

No figure of this file moves (E5 recomputes them: Lemma BB 2^-24.527598014 / 2^-16.530308199 and composed
2^-23.972236621 / 2^-15.974472112 at Q = 2^128, max log2 B/Q -151.972236621 / -136.999999997, -143.974472112 at
Q = 2^128 for budget II). End to end stays **NO-GO** (`PROOF-E2-E2E.md` section 7).

## 28. Revision 13: external review round 14, items that concern this file

External review round 14 examined revision 12 (both parts) with `PROOF-E2.md` revision 14 and
`PROOF-E2-E2E.md` revision 8. Its main remaining edit concerns this file: 5.2 (c) used the transcript target (the
procedure P of `PROOF-E2.md` 2.2) while 5.1, 5.3 and 9.5 still used the **semantic Fork** in the masked terminal event;
in a game where validators get masked answers, a premise on the real ledger does not identify the semantic creation
body with the transcript's. Revision 12 is kept as `PROOF-E2-QROM-r12.md`. **Nothing in revision 13 has been checked
by anyone, and no human has reviewed any revision.**

| Round-14 item | Where answered (status) |
|---|---|
| Freeze P per release (signer's header view, publications and verdicts strictly before tau_g; at t(X) the union of stored field targets) | `PROOF-E2.md` 2.2, revision 15 (definitions); used here in 5.2 (c) and 9.4. **Proved in draft**; `proof_e2_r15.out` F1 shows the unfrozen procedure wrong on TD runs of a toy, and an A2 failure for it |
| Define Fork_P internally (final blocks against the release-frozen P views); use it in the detached, masked and seed games | 5.1 (E'' = BAD_rest and not Fork_P and not B_treeown, decided by classical registers in the real run, Aux and the G-run alike), 5.3, 9.5 and 9.7's display (pool, reference and masked runs); the detached game G_det is in `PROOF-E2.md` 4.2 and 4.3. **Proved in draft** |
| T_P(X) from those views, truncated to the first 6,553 ordinals per height on every transcript; target <= 64 N_e | 5.2 (c) and 9.4: S4' holds for T_P(X) on every run with no premise; |T_P(X)| <= 64 N_e on Good (Good') on every transcript; F4 (truncation toy) and F6 (term (c) 2^-35.15 at Q = 2^128, unchanged) |
| Re-run the extraction A2, B1, B2 | 5.3 steps 5 and 6 (and 9.5 through them): A2, a block created after tau_2 is neither a placeholder nor a candidate published before tau_2, so Fork_P(rho_2); B1, agreement puts H(X) at an ordinal below 6,553 (oracle-free size rule) in the selected body, so in T_P(X), event (c); B2, disagreement is Fork_P(rho_g). F4: no failure on any toy pair |
| On real traces satisfying LP, Fork_P = Fork, hence Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q); restate Theorems 1-Q and 1-Q'; ledger failure a separate obligation | Lemma FP in `PROOF-E2.md` 2.2 (it uses only the TD condition or TV with local CB, height by height; AV is part of LP but not used); section 0 restates both theorems and 5.3 and 9.5 end with the two inequalities; the status rows say so. The oracle is never conditioned on a ledger premise; the probability of Fork or not LP is not bounded (section 10) |
| Recovery wording of 9.7 (delete the "literal mixed weights" paragraph; use omega_D = Pr_Ref[w in D \| Good', s]) and the TB wording | **not made by this revision**; owed in 9.7 and in `PROOF-E2-E2E.md` 5.5 (true of revision 13 as first written; the `PROOF-E2-E2E.md` revision-9 pass then made them in 9.7 and in its 5.5, section 29) |

**Reruns.** After these edits every earlier `proof_e2_*.py` with a saved output was re-run with `python3 -I -B` and
compared byte for byte (36 scripts; `proof_e2_lemmas.py` has no saved output): 25 print their saved output; 11
(`proof_e2_check6`, `check8`, `check9`, `check10`, `e2e8`, `r6`, `r11`, `r11b`, `r13`, `r14`, `r14b`) differ only in
lines that test the text of the notes as of an earlier revision (status lines, passages since replaced, the line count
of `proof_e2_r6.py`), so some of their text checks now fail, as expected for scripts that check an older text; no
line with a computed figure differs. `proof_e2_r15.py` passes 7 of 7.

No digit of this file moves. End to end stays **NO-GO**: the ledger events (Fork, and the premises LP) are excluded and
not bounded; `PROOF-E2-E2E.md`'s displays still print the semantic Fork (true when written; its revision 9 restated
them for Fork_P, section 29); Bitcoin content binding, the wallet and device
assumptions and recovery liveness are open; no human has reviewed any of it.

## 29. Revision 13, second part: the eleventh internal check (`PROOF-E2-CHECK11.md`)

Internal check 11 (an internal checking agent, not a human) examined revision 13 of this file in the form that
includes the 9.7 common-weight edit, with `PROOF-E2.md` revision 15 and `PROOF-E2-E2E.md` revision 9: **no break**;
5.1, 5.2 (c), 5.3, 9.4, 9.5 and 9.7 carry Fork_P as their terminal event, and every figure was reproduced. Two
findings concern this file; the others are answered in `PROOF-E2.md` section 14.17 and `PROOF-E2-E2E.md` section 23.
Script `proof_e2_r15b.py` (G4 checks the text below). **Nothing in this second part has been checked by anyone, and no
human has reviewed any revision.**

| Check-11 finding | Answer (status) |
|---|---|
| 3 (error). 5.2 (c) keeps "so this item, and Theorems 1-Q and 1-Q', are conditional on TD", which contradicts section 0 (both theorems stated with no ledger premise) | 5.2 (c): the sentence is quoted as revision 12's and withdrawn as a statement about the item and the theorems; the item reads T_P(X), which needs no premise, and TD, or TV with CB, enters only through LP0 in Lemma FP. The two theorem status rows near the top now say that the TD condition was revision 12's. **Corrected** |
| 4 (b) (error, stale status). The header and section 28 say the 9.7 recovery edits are not made, while 9.7 has the common-weight text, inserted by the `PROOF-E2-E2E.md` revision-9 pass without a revision bump here and without a saved copy of revision 13 before it | The header now says that revision 13 as first written did not make them and that the `PROOF-E2-E2E.md` revision-9 pass made them in 9.7 afterwards; section 28's row and closing sentence are kept and marked "true when written". The revision number stays 13, with this second part (the convention used for revisions 12 and 14) in place of the "13b" the check proposed. Revision 13 with the 9.7 edit, as check 11 read it, is kept as `PROOF-E2-QROM-r13.md`. **The copy of revision 13 before the 9.7 edit was not saved and cannot be recovered byte for byte**: revision 12 (`PROOF-E2-QROM-r12.md`) and `PROOF-E2-QROM-r13.md` bracket it, and `PROOF-E2-E2E.md` section 22 describes what the edit changed. That part of the finding is disclosed, not corrected |
| 2 (unclear, `PROOF-E2.md` 2.2) | 5.2 (c) now reads the creation body as published strictly before tau_g(a), as `PROOF-E2.md` 2.2 does since its second part of revision 15 |

No digit of this file moves. Theorems 1-Q and 1-Q' stay **proved in draft** in the Fork_P form (checked once
internally, by no human). End to end stays **NO-GO** (open): the ledger events, Bitcoin content binding, the wallet and
device premises, recovery liveness and human review.

## 30. Revision 14: external review round 15, items that concern this file

External review round 15 examined revision 13 (both parts), `PROOF-E2.md` revision 15 and
`PROOF-E2-E2E.md` revision 9. Verdicts: main theorem **GO** under its model for the internal not Fork_P bound and the
semantic joint bound with LP0; Theorem F **GO** under its ideal-oracle, population and one-time-state premises, both
freshness games; recovery **GO** for RC provenance and its quantitative Spoof bound, with discovery and post-loss
spending liveness separate; end to end **NO-GO** for an unconditional claim. The reviewer reproduced the figures
(composed -23.972236621 / -15.974472112; max log2(B/Q) -151.972236621 / -136.999999997; cap-tail exponents
-1243.252979590 / -1139.252979590) and found no further blocking mathematical step. Revision 13 with its second part
is kept as `PROOF-E2-QROM-r13b.md`. Script `proof_e2_r16.py`, output `proof_e2_r16.out` (a second `python3 -I -B` run
prints the same bytes). **Nothing in revision 14 has been checked by anyone, and no human has reviewed any revision.**

| Round-15 item | Answer (status) |
|---|---|
| 5.2 (c): narrow one sentence: before X opens another input Y may be open, so an earlier verdict can depend on F(Y); S4' needs the verdict in the recorded history and the target fixed before F(X) is used | 5.2 (c): revision 13's sentence ("rho-measurable as well") quoted and replaced: the verdicts are in the recorded classical history before t(X) and may depend on F(Y) for inputs opened earlier; a call at X before t(X) is answered from rho, and T_P(X) is fixed at t(X) before F(X) is used, which is what the distinguisher of Lemma S' needs. **Wording narrowed; the bound is unchanged** |
| The total 64 N_e = 60,392,448 uses one owner identity per field on Good / Good' (outside B_coll classically) | 5.2 (c) and 9.4, and `PROOF-E2.md` 2.2: truncation gives N_e = 943,632 per identity on every transcript; the total needs one identity per field. H3 recomputes both. **Stated** |
| Common weights: the actual j = j(sigma) in both normalization factors; J only for the birthday estimate (or pad the table) | 9.7: c_D / (N - j + 1) and Pr[Good' \| sigma] <= (N - j + 1) / N with the same j; J <= N_A N_beta (L + K) stays the bound used for Pr[not Good'] < J^2 2^-(n+1). H4 checks on an exact small table that the j form holds and that the J form of the second factor can fail when j < J. **Corrected; no figure moves** |
| Main 2.2 and E2E 6.1 conditional forms; main section 4 and Theorem 2; E2E 5.5; content binding; status | `PROOF-E2.md` section 14.18 and `PROOF-E2-E2E.md` section 24 |

No digit of this file moves. Theorems 1-Q and 1-Q' stay **proved in draft** in the Fork_P form. End to end stays
**NO-GO** (open): Pr[Fork or not LP0] over the population and the horizon, Bitcoin content binding within the
remaining budget, the wallet and device premises, recovery liveness, D40 and 0xC8, the SHAKE256 / QROM instantiation,
and independent human review.
