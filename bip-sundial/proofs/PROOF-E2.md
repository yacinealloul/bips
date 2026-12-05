# Sealed epochs (E2): intent safety and liveness proof

Status: revision 16 (2026-12-06), written by an AI agent. History: revision 1; an adversarial check by another AI agent
(`PROOF-E2-CHECK.md`, answered in revision 2, section 13); an external review of revision 2 (round 6, `REVIEW-R6.md`,
answered in revision 3, section 14); the quantum proof rewritten in `PROOF-E2-QROM.md`; a second AI check
(`PROOF-E2-CHECK3.md`, answered in revision 4, section 14.1); an external review of revision 4 and of
`PROOF-E2-QROM.md` revision 2 (round 7, `REVIEW-R7.md`), answered in revision 5 (section 14.2) and in
`PROOF-E2-QROM.md` revision 3; a third AI check of those two revisions (`PROOF-E2-CHECK4.md`: 0 errors, 3 gaps,
2 unclear points, no break found), answered in revision 6 and in `PROOF-E2-QROM.md` revision 4 (section 14.3); an
external review of revision 6 and `PROOF-E2-QROM.md` revision 4 (round 8, `REVIEW-R8.md`), whose local corrections 1
to 10 are made here and in `PROOF-E2-QROM.md` revision 5 (section 14.4); a fifth AI check of revision 7, of
`PROOF-E2-QROM.md` revision 5 and of `PROOF-E2-E2E.md` revision 1 (`PROOF-E2-CHECK5.md`: ten of the eleven round-8
corrections made correctly, one gap in premise R), answered in revision 8 (section 14.5), `PROOF-E2-QROM.md`
revision 6 and `PROOF-E2-E2E.md` revision 2; an external review of revision 8, `PROOF-E2-QROM.md` revision 6 and
`PROOF-E2-E2E.md` revision 2 (round 9, `REVIEW-R9.md`), whose main-theorem remarks are answered in revision 9
(section 14.6) and in `PROOF-E2-QROM.md` revision 7; a sixth AI check of revision 9, `PROOF-E2-QROM.md` revision 7 and
`PROOF-E2-E2E.md` revision 3 (`PROOF-E2-CHECK6.md`: 16 findings, no break, no figure moved), answered in revision 10
(section 14.7), `PROOF-E2-QROM.md` revision 8 and `PROOF-E2-E2E.md` revision 4; an external review of those three
(round 10, `REVIEW-R10.md`), whose items on this note are answered in revision 11 (section 14.8) and in
`PROOF-E2-QROM.md` revision 9. Revisions 2, 4, 5, 6, 7, 8, 9 and 10 are kept as `PROOF-E2-r2.md`, `PROOF-E2-r4.md`,
`PROOF-E2-r5.md`, `PROOF-E2-r6.md`, `PROOF-E2-r7.md`, `PROOF-E2-r8.md`, `PROOF-E2-r9.md` and `PROOF-E2-r10.md`;
revision 11 is kept as `PROOF-E2-r11.md`, revision 12 as `PROOF-E2-r12.md`, revision 13 (both parts) as
`PROOF-E2-r13.md`, revision 14 (both parts) as `PROOF-E2-r14.md` and revision 15 (both parts) as `PROOF-E2-r15.md`. **No human cryptographer
or Bitcoin Core developer has reviewed this note or the quantum proof, and nothing is implemented.** "Checked" below
always means checked by an AI agent or by the external reviewer, never by a human. Revision 8 was examined once by the
external reviewer (round 9); revision 9 was checked once by an AI agent (`PROOF-E2-CHECK6.md`); revision 10 was
examined once by the external reviewer (round 10). The first pass of revision 11 was interrupted; its draft (kept as
`PROOF-E2-r11-draft.md`) was checked once by an AI agent with the drafts of `PROOF-E2-QROM.md` revision 9 and
`PROOF-E2-E2E.md` revision 5 (`PROOF-E2-CHECK7B.md`: no break, no error, three gaps, all in the recovery work of
`PROOF-E2-E2E.md` and `PROOF-E2-QROM.md` 9.7); the **final pass** of the three notes answers it (section 14.9, script `proof_e2_r11b.py`), moves no
figure, and has not been checked by anyone.

**Revision 16 (this file) answers external review round 15** (section 14.18, script `proof_e2_r16.py`, output
`proof_e2_r16.out`; made together with `PROOF-E2-QROM.md` revision 14 and `PROOF-E2-E2E.md` revision 10). Round 15
examined revision 15 (both parts), `PROOF-E2-QROM.md` revision 13 and `PROOF-E2-E2E.md` revision 9.
Its verdicts: main theorem **GO** under its model for the internal not Fork_P bound and the semantic joint bound with
LP0; Theorem F **GO**; wallet recovery **GO** for RC provenance and its quantitative Spoof bound; **end to end NO-GO**
for an unconditional claim. It found no further blocking mathematical step under the stated premises; the items it
listed are expository, and revision 16 makes those that concern this note: (1) 2.2 and section 9 no longer divide the
theorems' bound alone by Pr[not Fork]: for positive Pr[not Fork],
**Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]**, because even perfect agreement of the
final chain with the checked chain can coexist with a late verdict (a failure of LP0); (2) section 4's per-address
paragraph leads with not Fork_P,alpha; (3) Theorem 2's authorization conclusion is one joint bound with L4 and LP0,
and its deterministic inclusion under L1 to L5b is stated separately; (5) 2.2 says that the total 64 N_e =
60,392,448 uses one owner identity per field (Good or Good', or outside B_coll classically), while truncation alone
gives 6,553 per height on every transcript; (8) the content-binding crossovers are labelled as those of a
fixed-target estimate, and pricing CB for adversarially chosen headers and valid bodies needs a reduction (open);
(9) the verdict table, the open list and the public status line follow round 15. Items (4), (6) and (7) are in
`PROOF-E2-QROM.md` 5.2 (c), the common-weight proof (`PROOF-E2-E2E.md` 5.5 and `PROOF-E2-QROM.md` 9.7) and
`PROOF-E2-E2E.md` 5.5. **No displayed figure moves** (`proof_e2_r16.out`). **Revision 16 has not been checked by
anyone, and no human has reviewed any revision.**

**Revision 15 (kept as `PROOF-E2-r15.md`) answers external review round 14** (section 14.16, script `proof_e2_r15.py`, output
`proof_e2_r15.out`; made together with `PROOF-E2-QROM.md` revision 13). Round 14 examined revision 14 (both parts),
`PROOF-E2-QROM.md` revision 12 and `PROOF-E2-E2E.md` revision 8. Its verdicts: main theorem **conditional GO** "with
the release-frozen P predicate carried through the hybrids" (TD and TV with CB each sufficient on real traces; the
written proof should make the terminal-event substitution explicit); Theorem F **GO** (2^-59.456893394 at
Q = 2^128); wallet recovery **GO for RC(i) and the quantitative RC(ii) bound**; **end to end NO-GO**. Revision 15
makes the items that concern the main theorem: (1) the procedure P of 2.2 is **frozen per release**: for the view of
a release rho it reads the signer's header view at tau_rho and the publications and verdicts **strictly before
tau_rho**, and an input's targets are the union, at its opening, of the targets stored at each field's release;
revision 14 wrote "before the opening", which lets a placeholder at an early release acquire a body before a second
field opens (`proof_e2_r15.out` F1: a run with TD where the unfrozen procedure differs from body*, and a final block
created after the release that agrees with it); the sentence that transcript determination holds "only under premise
TD" now names TV with CB as well. (2) The proofs now exclude an **internal event Fork_P**, defined by comparing the
final chain with the release-frozen P views, in the detached, masked and seed games alike, with targets T_P(X) from
the same views truncated to 6,553 ordinals per height on every transcript; the extraction (A2, B1, B2) is re-run for
it and needs no ledger premise; the target count stays 64 N_e. (3) **Lemma FP**: on real traces where, at every
height of every release, the TD condition or TV with local CB holds (round 14's premise set, written LP here because L is the number of epochs per address, adds AV, which the lemma
does not use), Fork_P = Fork; hence **Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q)**, and Theorems 1,
1-Q and 1-Q' are restated in this form; the oracle is never conditioned on a ledger premise, and the stopped-experiment
proof that revision 14 left open is no longer needed for the charge (the premise failures enter by inclusion), while
the ledger failure probability stays a separate, open obligation. (4) In 2.4 only the committed-fallback-leaf
disjunct of BAD(iii) lies in Forge^acc (strictly); the other-tree disjunct is charged to the tree-opening events.
Exact toys (F1 to F5) and the figures that quote N_e (F6) are in `proof_e2_r15.out`. No displayed figure moves.
Revision 15's first part did not edit `PROOF-E2-E2E.md`; that note's revision 9, made afterwards, restates its
displays for Fork_P (section 14.17). Revision 15's first part was then checked once internally (`PROOF-E2-CHECK11.md`,
next paragraph); **no human has reviewed any revision.**

**A second part of revision 15** (section 14.17, script `proof_e2_r15b.py`, output `proof_e2_r15b.out`; made together
with the second parts of `PROOF-E2-QROM.md` revision 13 and `PROOF-E2-E2E.md` revision 9) answers the eleventh internal
check (`PROOF-E2-CHECK11.md`: no break; the release-frozen P, Fork_P, the truncated T_P(X), Lemma FP and
Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q) hold on every check it ran; for this note one gap, one
unclear definition, one stale status and residual wording). (1) **Theorem 2** (section 6): its conclusion without L5b
used Theorem 1 per address with "no Fork_alpha, given by L4"; since revision 15 the per-address inclusion is for
not Fork_P,alpha, which L4 gives only on LP0, so that conclusion now bounds an unauthorised consumption **jointly with
LP0**, and the closing sentence of 2.2 that still said the statements of sections 0, 6 and 7 assume TD "on every
execution" is restated in the Fork_P form. (2) **"Published before tau"** in V(tau), body* and Fork now reads
**strictly** before tau, as P_rho, TD, TV and AV already did; Lemma FP needs it (`proof_e2_r15b.out` G1: read "at or
before", Fork_P and Fork differ on 24,352 LP0 pairs of revision 15's toy, none on LP), and Fact F1 now reads "created at
or after tau", the complement. (3) The statements that `PROOF-E2-E2E.md` revision 8 is unedited are corrected (here,
2.2, sections 12 and 14.16). (4) The remaining semantic Fork / T*(X) wording outside the game proofs (section 0's list,
4.2 item 6, the 4.3 remark, section 5's display, sections 6 and 7) now names Fork_P, T_P(X) and the selected body,
with Fork on LP0. (5) The content-binding limit 2^109 - 3 is labelled as the binding term's alone; with the composed
hash bound added, the last certified integer lies about 2^66.03 (I) and 2^74.03 (II) below 2^109 (G3). No displayed
figure moves. **This second part has not been checked by anyone, and no human has reviewed any revision.**

**Revision 14 answers the items of external review round 13 that concern this note.** Round 13
examined revision 13, `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md` revision 7. Its verdicts: main theorem
**conditional GO** "under pre-opening transcript determination of body* and the other model premises", with the
remark that **TV as quantified does not give that property**; Theorem F **GO** for both freshness games (2^-59.456893394
at Q = 2^128 reproduced); wallet recovery **GO for RC(i)**, **quantitative GO for RC(ii) and the recovery part of Lemma
BB with local edits** (made in `PROOF-E2-E2E.md` revision 8 and `PROOF-E2-QROM.md` revision 12, which this revision does
not re-prove), recovery liveness open; **end to end NO-GO** (ledger, Bitcoin binding, device). Revision 14 makes the
rest (section 14.14, script `proof_e2_r14.py`, output `proof_e2_r14.out`): (1) the round-13 gap: revision 13 said that
property (iii) of body* (a function of the public transcript before the opening) needs TV; the reviewer's example (body
A published first, body B second under one header and prefix, B judged valid before the release, A's verdict pending)
satisfies TV and AVT while the transcript does not determine body* (A if valid, else B). A new premise **TD (transcript
determination, 2.2)** is stated as the reviewer proposes: by each relevant opening, a public positive verdict on the
selected body and public negative verdicts on every earlier published candidate under that header, on the recursively
established prefix, with a deterministic publication order and a stated way for the transcript to establish a
placeholder. The example is checked exactly, with a toy target search: with k earlier candidates whose verdicts come
after the opening, the target probability reaches k + 1 times its bound, and TD removes the gap (D1 to D3). **Theorems 1, 1-Q and 1-Q'
are restated as conditional on premise TD**; Lemma C and `PROOF-E2-QROM.md` 5.2 (c) (S4') are the places that use it.
TD as a charged event (a stopped experiment) stays **open**. (2) R4: settlement depth counts confirmations on the
current active branch; former confirmations are kept as history (D4). (3) A final-chain fallback violation (BAD(iii))
is contained in Forge^acc, which also counts mempool-only acceptances; revision 13 called the two equal (D5). (4) The
verdict table, the open list (in round 13's priority order) and the public status line follow round 13. No displayed
figure moves; the round-13 figures quoted here are recomputed (D6). **Nothing in revision 14 has been checked by
anyone, and no human has reviewed any revision.**

**A second part of revision 14** (section 14.15, script `proof_e2_r14b.py`, output `proof_e2_r14b.out`; made together
with the second parts of `PROOF-E2-QROM.md` revision 12 and `PROOF-E2-E2E.md` revision 8) answers the tenth internal
check (`PROOF-E2-CHECK10.md`: no break, no wrong figure; three errors of propagation, two gaps, five nits). The
condition on TD now reaches every statement that rests on Theorems 1, 1-Q and 1-Q' (sections 6, 7 and 9 here, the
QROM theorem statements and status rows, and the E2E bounds). Check 10's gap of scope is answered in 2.2 by a second
sufficient premise, **TV with CB**: one transcript-only procedure (at each height, the earliest candidate with a public
positive verdict on the established prefix) returns body* under TD and under TV with content binding, so the theorems
hold under either, and an unconditional statement may charge Pr[not TV] in place of Pr[not TD]
(not TV lies in not TD or not AV, so the TV form's excluded event lies in the TD form's). Proved in draft; the stopped-experiment proof stays
**open** under either premise. The revision number stays 14. No figure moves. **Nothing in this second part has been
checked by anyone, and no human has reviewed any revision.**

**Revision 13 answers the items of external review round 12 that concern this note.** Round 12
examined revision 12, `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6. Its verdicts: main theorem
**conditional GO** (base intent safety under SP/AC, with the wallet and ledger-transcript premises); Theorem F **GO**
for both freshness games (Forge^end and Forge^acc); wallet recovery **GO for provenance**, quantitative part GO only
after the specified proof corrections (the projected mass argument on Gamma = Good' and not B_salt and not
B_treeown+, a reference run with two branch tables, the tree exception charged once outside the hybrid); **end to
end NO-GO** (ledger events and operational assumptions unbounded). The recovery corrections are made in
`PROOF-E2-E2E.md` revision 7 (5.5, 5.6) and `PROOF-E2-QROM.md` revision 11 (9.7), which this revision does not
re-prove. Revision 13 makes the rest (section 14.12, script `proof_e2_r13.py`, output `proof_e2_r13.out`): rule R3
of 1.8 no longer calls an evicted spend dead (the inputs, the registration pointer and the full window are
re-evaluated on the active branch; only an expiry on that branch lets the wallet register a later epoch under W5),
and R4 keeps M_T explicit; in 2.2 the unconditional form now uses the inclusion it needs, **Fork contained in the
listed ledger failures** (revision 12 stated the reverse direction), timely availability of the validity verdict is a
separate premise with a combined availability-and-timeliness term, and a uniform CP(min M_T) is noted as sufficient
(and possibly stronger than CP(M_T) per tier); in 2.4, "without a valid owner signature" is defined as intent
authorization at acceptance, and Theorem F proves freshness of an intent, not distinct signature bytes for an
already signed intent; Theorem F's text in `PROOF-E2-E2E.md` 4.7 states Q as a deterministic cap before the stop plus
at most 1,237 terminal calls, the monotonicity of Signed(leaf, t) and the first fresh acceptance as a classical
stopping time; and the recovery scope says that the spend window is a necessary age condition only, and that RC8's
half window applies only to coins that met the age invariant at the loss. No displayed figure moves. **Nothing in
revision 13 has been checked by anyone, and no human has reviewed any revision.** A ninth internal check
(`PROOF-E2-CHECK9.md`) then examined revision 13 with `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md` revision 7:
no break and no wrong figure; for this note one error: four places (sections 3, 7 and 12 and the open list) still
credited `PROOF-E2-E2E.md` revision 6 with the quantitative recovery bound, which round 12 said revision 6 does not
establish, and a section-8 row cited its revision 5. **A second part of revision 13** (section 14.13, script
`proof_e2_r13b.py`, output `proof_e2_r13b.out`) cites that note's revision 7 in those places, records that round 12
found revision 6's mass step wrong, and asks for an external check of revision 7; the other findings concern the
other two notes and are answered there. No displayed figure moves. The second part has not been checked by anyone.

**Revision 12 answers external review round 11**, which examined revision 11,
`PROOF-E2-QROM.md` revision 9 and `PROOF-E2-E2E.md` revision 5. Its verdicts: main delayed-path theorem
**conditional GO** (classical and the base SP/AC quantum theorem; DESC, the ledger transcript premise and the symbolic
fallback term retained), with one local qualification here; fallback Theorem F **GO after local corrections**;
recovery **GO for provenance**, quantitative part on hold; **end to end NO-GO**. Revision 12 makes the items that
concern this note (section 14.10, script `proof_e2_r12.py`, output `proof_e2_r12.out`, 9 of 9 checks, byte-identical
on a second `python3 -I` run): Lemma K(b), single-release isolation, is qualified as a two-chain property, and
single-chain safety is said to rest on K(a) and the closed windows of Lemma T (section 3); the ledger statement says
that the theorems bound **Pr[BAD and not Fork]**, a joint probability, and what a conditional or an unconditional
statement would need (2.2); the reviewer's rule for **reorganisations** is added as section 1.8 (validity at the
inclusion height on each branch, the window kept, mempool recheck and eviction, confirmation depth for settlement
confidence only, the wallet slack W + C <= P - M_T) and checked on a toy ledger at both window edges; and the recovery
figures quoted here follow `PROOF-E2-E2E.md` revision 6 (Spoof about 2^-161 (I) / 2^-137 (II) at Q = 1; Lemma DP). The
Theorem F corrections, the ledger wording of `PROOF-E2-E2E.md` 6.1 and Lemma W's optional v2 wording are made in that
note's revision 6. No displayed figure of this note moves. Revision 12 was then checked once by an internal check
(`PROOF-E2-CHECK8.md`, with `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6: no break; for this note
one error, the section-12 row that called the restore-scan route through Lemma BCP proved in draft with revision 5's
figures). **A second part of revision 12** (section 14.11, script `proof_e2_r12b.py`) restates that row and records
the answers made in the other two notes; no displayed figure of this note moves. **The second part has not been
checked by anyone, and no human has reviewed any revision.**

The round-10 reviewer's verdicts on revision 10, `PROOF-E2-QROM.md` revision 8 and `PROOF-E2-E2E.md` revision 4:
**theorem's own terms: conditional GO retained**, "under its stated premises, including DESC and the revised
published-body definition of Fork"; the claims about how that Fork relates to the previous definition and to a header
common prefix "need correction". **Theorem F** (the fallback, `PROOF-E2-E2E.md`): "not yet correct as written" (no
forgery found, figures right; hypothesis, coupling, extraction and timing repairs owed). **End to end: NO-GO**: the
recovery scan does not discharge DESC (the reviewer's counterexample: an attacker funds a copy of an address with an
earlier birth epoch, built from its public B and G), an optional Lemma W variant is false, and the recovery and ledger
composition is incomplete. **Revision 11** answers what concerns this note (section 14.8): Fork is **redefined** with
the first **valid published** body, and the theorem is proved directly for that event (2.2, the reviewer's
private-body and garbage-body examples); **pre-release body availability (AV)** and **content binding (CB)** are
stated as ledger premises, and only under both is Fork a reorganisation or an eclipse (Fact F2); DESC is reworded as
"no derivation label is reassigned to a different address or creation descriptor", with the recovery theorem of
`PROOF-E2-E2E.md` as the place where it must be discharged (section 3); and **birth binding** (the birth descriptor
inside the secret derivation label) is worked out for SP, the classical theorem and AC (section 3, Lemma BCP): with
Lambda and the chain variant fixed per index, every figure is unchanged; with them chosen at creation, corrected
figures are given. For the design that `PROOF-E2-E2E.md` revision 5 adopts (rule RC0: only t_alpha bound, the salt
per index), one birth per label with Lambda and the variant fixed per label and no restore leaves every figure
unchanged; a restore scan adds Pr[Spoof], and with Lambda and the variant inside the birth, as RC0 is written,
Theorem 1-Q' as printed does not apply (`PROOF-E2-QROM.md` 9.6). The figure that covers RC0 in every case is the
pre-sampled re-count that that note adopts as its Lemma BB, **2^-24.527598 (I) / 2^-16.530308 (II)** at Q = 2^128,
criterion met (section 3). Every displayed figure of revision 10 is unchanged.

The round-9 reviewer's verdict on revision 8, `PROOF-E2-QROM.md` revision 6 and `PROOF-E2-E2E.md` revision 2:
**theorem's own terms: GO** "as a conditional proof draft for D40, n_v 40, including the single-chain AC row, with the
stated population budgets and fallback advantage left symbolic. I found no new blocking mathematical defect in the
repaired delayed-path core." The round-8 repair list was judged closed for the concrete delayed-path model. **End to
end: NO-GO**: the F3 fallback estimate is invalid (a chosen-message collision attack), Lemma W needs local repairs, E2
recovery needs invariants (a rebasing attack), and the ledger stays an assumption. The reviewer's recomputed figures,
kept here: log2 B_E2(2^128) = **-24.529242** (budget I) and **-16.530315** (budget II) for the single-chain AC D40 row,
log2 B(1) about -161 / -137. Revision 9 answers the main-theorem remarks (section 14.6): Lemma C and the record search
now use targets T*(X) defined from the actual block bodies of the authenticated headers (the route the reviewer gave
for Lemma IA), premise R is discharged for the concrete fallback leaf only, the explanation of the constant 632 is
corrected, and the address-generation assumptions gain an immutable-creation-descriptor premise (DESC, section 3).
The end-to-end items (F3 repair, recovery, Lemma W) are in `PROOF-E2-E2E.md` (revision 4); this note does not depend
on them. **Revision 10** answers the sixth check's findings that concern this note (section 14.7): a creation body is
now a **published** body (2.2), the recovery pointers and descriptor storage are corrected (section 3), the word
"coins" is split into "random bits" and "UTXOs" (W9, W10, 4.2 item 1), and an F3 self-test may not evaluate a real
key's digest (W9). No figure moves.

For the record, the round-8 reviewer's verdict on revision 6 and `PROOF-E2-QROM.md` revision 4: for the theorem's own terms, **"GO
after the local corrections"** ("no remaining fundamental counterexample to the main Good/Good' secrecy argument, the
projected hybrid, or the repaired staged-search applications"; the D40, n_v = 40 bounds "meet your stated per-query
128-bit criterion, including the single-chain AC case"; "I would not mark the submitted pair literally correct
as-is"); **end to end: "not established"** (wallet key derivation, fallback security, inner commitment widths,
authenticated record inclusion, explicit ledger and network assumptions). Revision 7 made the ten local corrections
of this note; revision 8 finishes item 5 (premise R reduced to what the salt bound uses, N_A counted as a sum of
per-wallet caps, 4.2 item 1) and synchronises with `PROOF-E2-E2E.md` revision 2, which treats the end-to-end items
(W6' in 1.6; premise R discharged there for seed-derived wallets, proved in draft).

What revision 15 claims, in the stated model (statuses in section 12; each bullet keeps the changes of earlier revisions; revision 15's changes are listed in the first paragraph above and in section 14.16, revision 14's in sections 14.14 and 14.15, revision 13's in sections 14.12 and 14.13, revision 12's in section 14.10):

- **Theorem 1 (classical random oracle model): proved in draft.** Revision 4's Fact G is **withdrawn** (the
  reviewer's two-query counterexample, 4.1). The proof runs in a detached experiment G_det, coupled to the real one
  until the first flag (4.1). Revision 5's rewrite was checked once by an AI agent (`PROOF-E2-CHECK4.md`, no break);
  revision 6 closes the holes that check found: a tie rule, the time at which B_pre is raised, B_rec bounded on
  unflagged runs, one stated wallet assumption W10 used by every item (which removes the factor L that revision 5
  put on the single-chain key term), and the cross-wallet premise of the salt term (4.1, 4.2). The bound eps_cl below
  is unchanged except that the single-chain key term is m q_k 2^-n again. **Revision 7 (round-8 item 3):** the salt
  event is now a causal stop (raised when a third accepted address repeats a salt), charged separately, and items 3 to
  5 of 4.2 are bounded on the prefixes before it, without conditioning on a future event; the salt bound itself is
  proved through the conditional law of the next accepted salt (round-8 item 5). **Revision 8 (check-5 finding 5):**
  that law is now stated given the owner-side history only, premise R keeps only the clauses the bound uses (distinct
  candidate root inputs, candidates chosen on the owner side), and N_A in the salt term is the sum of per-wallet
  address caps fixed at setup. eps_cl is unchanged. **Revision 9 (round 9):** the record-target sets of Lemma C and
  of B_rec are now T*(X), read from the actual block bodies of the headers of the signer's view, not from record
  contents the signer is assumed to have checked (Lemma C, 4.3 step 6); the count is still at most N_e per field and
  64 N_e per input, so eps_cl is unchanged; Theorem 1 never uses the truth of the signer's inclusion proof, so a false
  claimed owner inclusion only makes the owner's own pointer fail. That is intent safety only: it freezes the attempt,
  burns the epoch (and so one of the address's L epochs), and can force the fallback; **Fork is not narrowed** (it
  still includes a final-chain block whose header the signer checked but whose body differs). Premise R is discharged
  for the concrete fallback leaf only (4.2 item 1), and a premise DESC (one immutable creation descriptor per address
  secret, no rebasing) is added to the assumptions on secrets (section 3). **Revision 11 (round 10):** Fork is
  redefined with the first valid published body under each checked header (2.2); this is a different event from
  revision 9's (neither contains the other), and the theorem is proved directly for it, with eps_cl unchanged. Under
  the ledger premises AV and CB (2.2), Fork is exactly a header divergence at depth >= M_T + 1 (Fact F2). With birth
  binding of design A (section 3), eps_cl holds with N_A the number of creation slots fixed at setup; design B
  (`PROOF-E2-E2E.md` RC0) is treated in the quantum model only, through the pre-sampled re-count. **Revision 14
  (round 13): Theorems 1, 1-Q and 1-Q' are conditional on premise TD** (2.2: by each opening that reads the signer's
  view, the public transcript holds a positive verdict on the selected body and negative verdicts on every earlier
  candidate under that header, on the established prefix). Revision 13 derived the transcript property from TV; that
  derivation is **withdrawn** (round 13's A/B example, `proof_e2_r14.out` D1 to D3). TD is taken to hold on every
  execution; its failure is not charged (open). **Second part of revision 14 (check 10, finding 4):** the theorems hold
  equally under **TV with CB** in place of TD (2.2; the same transcript-only procedure fixes body* under either,
  `proof_e2_r14b.out` E1), so an unconditional form may charge Pr[not TV] instead of Pr[not TD]; proved in draft,
  unchecked, and the stopped-experiment proof is open under either premise. **Revision 15 (round 14):** the proofs
  exclude the internal event **Fork_P** (2.2: the final chain against the release-frozen P views) and bound
  **Pr[BAD and not Fork_P] <= eps_cl + Adv_fb** with no ledger premise; by **Lemma FP**, Fork_P = Fork on every real
  trace where each height of each release meets the TD condition or TV with local CB, so
  **Pr[BAD and not Fork and LP] <= eps_cl + Adv_fb**, and revision 14's conditional statement is the case where LP holds
  on every execution. The premise failures are charged by inclusion (Fork_P lies in Fork or not LP), so no stopped
  experiment is needed; their probability is not bounded (open). Proved in draft; checked once internally
  (`PROOF-E2-CHECK11.md`, no break), by no human.
- **Theorem 2 (liveness): proved in draft under an unverified network assumption.** The deadline is on the inclusion chain,
  max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1, with h_b the final chain's height at broadcast. h_b counts blocks
  an attacker mines privately and publishes later, so **no wallet can observe it** (check-4 finding 13). A wallet can
  check the observable form max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1, with h_view the best height it
  sees; it implies the hypothesis only under the stated, unverifiable assumption that the final chain is at most W
  blocks above h_view at broadcast (section 6). L5 is split into L5a (non-conflict validity and the inclusion-fee
  premise) and L5b (no input consumed); the alternative conclusion drops only L5b. **Revision 7 (round-8 items 6 and
  7):** L1, L2 and the proof use "eligible until first inclusion" instead of "valid at every height" (which fails as
  soon as the transaction confirms early), and L5a requires every input's funding output to exist in the final chain
  at or below h*. At the earliest release the observable form leaves a margin W only if **W + C <= P - M** (P = 6,
  M = 3, C = 3 allows W = 0; P = 12, M = 3, C = 3 allows W = 6), and **no deadline that a wallet can check without a
  network assumption exists**: two executions with identical visible histories can differ in h_b (section 6).
  **Second part of revision 15 (check 11, finding 1):** the conclusion without L5b uses Theorem 1, so its
  probabilistic part bounds an unauthorised consumption jointly with LP0 (section 6). **Revision 16 (round 15):** the
  authorization conclusion is stated as one joint bound,
  Pr[an unauthorised consumption at a member address, and L4, and LP0] <= eps_cl + Adv_fb, with L4 inside the event;
  the deterministic inclusion under L1 to L5b is stated separately and uses no probability.
- **Theorem 1-Q (SP) and Theorem 1-Q' (AC), quantum random oracle model: proved in draft in `PROOF-E2-QROM.md`
  (revision 7), checked by an AI agent (`PROOF-E2-CHECK4.md`, revision 3: no break), by the round-8 external
  reviewer (revision 4: "GO after local corrections") and by the round-9 external reviewer (revision 6: "GO" for the
  theorem's own terms, no new blocking defect), not reviewed by a human.** The round-7 counterexamples to the
  exact-independence lemmas are answered by conditional exchangeability on an injective-table event (Good, and Good'
  with every candidate key output under AC) and a Good-projected hybrid. Revision 5 of that file adds the missing
  key-point case under AC (eps_S' unchanged), restricts Lemma L to the adversary's view, replaces the intent-collision
  constant 216 (q + 2)^3 by **632 (q + 1)^3**, a conservative bound from the general-domain argument of the arXiv v3
  preprint of Zhandry's collision paper (64 pi^2 = 631.65...; revision 9 corrects the explanation: the published 2015
  version keeps 27 (q + 2)^3 / N for general domains, by the round-9 reviewer's reading, section 5; no displayed
  figure moves at four decimals), removes an exact-match claim
  for the tree term, and corrects the optional variant of its 7.2. The figures below are **crossovers of the
  displayed upper bound**, not attack costs.
- **Post-quantum figures per deployment** ("met" = the displayed bound B(Q) satisfies B(Q) <= Q 2^-128 for every
  1 <= Q <= 2^128, constants included, at the stated budgets; budget I: 2^32 addresses, budget II: 2^40). Each entry
  is SP / AC two chains / AC one chain where they differ.

| Deployment | n_v = 32 | n_v = 40 |
|---|---|---|
| Ordinary P2MR leaf (format O, 256-bit tree), whole bound | **not met**: 2^108.50 / 2^104.50 (SP), 2^108.50 / 2^104.50 (AC two chains), 2^108.27 / 2^104.27 (AC one chain), budgets I / II | **not met**: 2^108.50 (I), 2^104.50 (II) in every model |
| Format O, E2's own terms only (tree term set aside) | not met: 2^123.27 (SP), 2^118.49 (AC two chains), 2^111.00 / 2^107.00 (AC one chain) | met for the theorem's terms: 2^145.57 (SP), 2^145.53 (AC two chains), 2^142.78 / 2^138.985 (AC one chain) |
| Dedicated 40-byte program (format D40), whole bound of Theorem 1-Q / 1-Q' | **not met**: 2^123.27 (SP), 2^118.49 (AC two chains), 2^111.00 / 2^107.00 (AC one chain) | **met for the theorem's terms**: two chains 2^140.50 (I), 2^136.50 (II), bound at Q = 2^128 about 2^-25.0 (I), 2^-17.0 (II); one chain under AC 2^140.26 (I), 2^136.27 (II), at Q = 2^128 2^-24.529242 (I), 2^-16.530315 (II) (round-9 reviewer's recomputation, `proof_e2_r9.out` N5) |

  The figures are where the displayed bound reaches one. They are not attack costs: the 64 N_e and N_T' unions are
  not realisable target sets (N_T' even counts discarded tree candidates). "Met for the theorem's terms" rests on
  `PROOF-E2-QROM.md` and on the specification and lemmas it takes from this note, drafts that AI agents and one
  external reviewer have checked and no human has. Format O cannot reach 128 bits whatever E2 does: its 256-bit tree
  admits a generic multi-target search of about 2^110 at 2^36 realisable owner nodes, shared by every 32-byte
  script-committed output (the displayed crossover 2^108.50 is an upper-bound crossover, not that attack's cost).
  **End to end, no deployment is established at 128 bits (round 9: NO-GO):** for D40 the post-quantum leaves under a
  40-byte tree are unspecified here (Adv_fb^Q), and the round-9 reviewer's chosen-message collision attack (about
  2^106.7 evaluations) shows that the F3 fallback estimate of `PROOF-E2-E2E.md` revision 2 (2^-58.43) is not an upper
  bound; it is withdrawn there, and `PROOF-E2-E2E.md` revisions 3 and 4 repair F3 with a 40-byte signer randomiser and
  give it a proof draft (Theorem F: 2^-59.46 at Q = 2^128) that holds only for a stateful signer with no undetected
  clone or rollback (assumption A_dev there), and the round-10 reviewer found it "not yet correct as written" (no
  forgery; repairs owed in its coupling, extraction and timing); an E2 wallet restored from backup that rebases an old
  chain to a new birth epoch exposes its new key (premise DESC, section 3), and round 10 showed that the recovery
  scan of `PROOF-E2-E2E.md` revision 4 does not establish DESC (an attacker-funded copy of an address with an earlier
  birth epoch); the wallet seed's multi-target search (about 2^112 at 2^32 untweaked wallets with
  256-bit seeds) is excluded and by itself would fail the target; Fork is excluded and not bounded; format D needs a
  new witness version (section 5.5). The end-to-end items (seed and key derivation, fallback leaves, inner commitment
  widths, authenticated record inclusion, ledger and network assumptions) are worked in `PROOF-E2-E2E.md`
  (revision 5 since round 10: Theorem F repaired, birth binding RC0 with its recovery theorem, Theorem RC, and the
  re-count Lemma BB; composed 2^-23.972237 (I) and 2^-15.974472 (II) at Q = 2^128, criterion met; a restore recovers
  only coins whose address is still inside its delayed-path window, 42.6 days from birth at Lambda = 1, P = 6, because
  the fallback is forbidden after a restore; that age condition is necessary, not sufficient, and the sweep rule RC8
  leaves half a window only for coins that met its age invariant at the loss (revision 13); all checked once by an AI agent in draft form, check 7B, no break; the
  final pass unchecked; earlier, revision 4): with 320-bit roots (W6') and the reviewer's repaired composition
  (Lemma W with delta_R charged) the E2 and seed components give 2^-23.973593 (I) and 2^-15.974477 (II) at Q = 2^128,
  max log2 B(Q)/Q about -151.974 / -137 (`proof_e2_r9.out` N5), with Adv_fb^Q left symbolic or set to Theorem F's
  bound (no printed digit moves); Theorem F, Lemma W and the recovery policy are drafts checked once by an AI agent,
  the fallback's bound rests on a device assumption, and the ledger is an assumption, so end to end is not established.
  The theorems of this note do not depend on that file.
- **Cost headline, with its caption (revision 5, review headline wording).** "D40, n_v = 40, single chain: +23.9 %"
  is a **modelled weight comparison**, not a security claim and not a "full 128-bit option": 1 input, 2 D40
  outputs, batch-100 registration (14.07 vB per record, from a 407 vB carrier), no fee ladder, the delayed path
  without retries or fallback; 190.82 vB against P2TR's 154.00 vB, and 191.07 vB (+24.1 %) once the spend
  transaction is rounded to whole vB (176.75 to 177). Equal weight does not mean equal fee percentage (the two
  transactions may pay different fee rates). Format D is not implemented and needs a new witness version.
- **Specification (revision 3, review item 1):** revision 2's witness [W, control] is invalid under BIP-360 as written.
  The BIP-360-compatible format is [A, S, control] with the literal committed script S (format O, 1.5.1); the
  reconstruction format survives only as a separately specified witness program (format D, 1.5.2). Format O costs
  92.5 vB per input at n_v = 40 (revision 2 said 72.25).
- **Public status (one line; revision 16, external review round 15's wording):** "E2's draft hash-security proofs
  meet the stated 128-bit per-query criterion under explicit model assumptions. End-to-end Bitcoin security remains
  unproved, and the drafts await independent human review." The bounds are on BAD and not Fork_P, and on BAD and not
  Fork jointly with LP0 (TD's condition, or TV with local CB, height by height; 2.2, Lemma FP); they are not bounds on
  Pr[BAD | not Fork] (2.2, "The conditional form"); the explicit assumptions include the ledger premises, the wallet
  and device assumptions and the ideal-oracle model. When recovery is described, add that it
  restores spending only for recent addresses, and only for coins that met the age condition at the loss
  (`PROOF-E2-E2E.md` 5.4). (Revision 15's line, external review round 14's wording: "E2's draft hash-security bounds
  meet its 128-bit per-query target under explicit assumptions. End-to-end Bitcoin security remains unproved, and the
  drafts await independent human review." Revision 14's line, external review round 13's wording: "E2's draft hash proofs meet the
  stated 128-bit per-query criterion under explicit model assumptions. End-to-end Bitcoin security remains unproved,
  and the drafts await independent human review." Revision 13's line, external review round 12's wording: "E2 has a conditional quantum
  intent-safety proof draft for its 40-byte delayed path and stateful fallback. The wallet-recovery proof needs one
  further correction, and end-to-end 128-bit security remains unestablished." Revision 12's line, external review
  round 11's wording: "E2 has a conditional quantum proof draft for its 40-byte delayed spending path. The stateful
  fallback and wallet-recovery proofs remain under review, and end-to-end 128-bit security has yet to be
  established." Revision 11's final-pass line: "E2's 40-byte delayed path has a conditional quantum proof draft, under
  review, whose bound meets our 128-bit target; the corrected proofs for its randomised fallback and its recovery
  procedure are new drafts, not yet independently reviewed, and recovery restores spending only for recent addresses,
  so end-to-end 128-bit security has not been established.") When the fallback is described, add that it is stateful
  and assumes signing devices cannot be cloned or rolled back
  (check 6, finding 4). (The first-pass line said the fallback and the recovery composition "still require
  corrections"; `PROOF-E2-E2E.md` revision 5 now makes them, in draft. Revision 10's line said the fallback "has a
  proof draft"; round 10 found that draft not yet correct as written and the recovery scan insufficient for DESC.
  Revision 10 was examined by the round-10 external reviewer, revision 11's draft by one AI check, its final pass by
  no one, and no human has reviewed any of it.)

For the design of section 1, a coin whose owner follows the wallet rules is never spent in the final chain with an
intent, or a fee level, that the owner did not release, unless Fork_P happens (the final chain differs from a
release-frozen P view, 2.2, revision 15; first item below) or a hash event or a forgery (second item). With no ledger premise this bounds
Pr[BAD and not Fork_P]. On every real trace in which the public transcript fixes the signer's creation bodies height
by height (premise TD, or TV with CB; Lemma FP), Fork_P is the event Fork described below, so on those traces the
statement holds with Fork (revision 14 stated it conditional on TD on every execution; revision 15 states it for the
event BAD and not Fork and LP, 2.2):

- **Fork_P, and on LP0 Fork:** Fork_P is the final chain differing, **at the coin's address**, at a height inside or
  before the released epoch, from the release-frozen P view of a release (each accepted header with the earliest
  candidate carrying a positive verdict, both read strictly before the release; 2.2, revision 15). On real traces in
  LP0 it is the event **Fork**: the final chain differs from the chain the owner's signer checked at that release,
  where the checked chain holds each accepted header with the first valid body published **strictly** before the
  release (2.2, revision 11; "strictly" stated since the second part of revision 15). The rest of this item describes
  Fork. Under two ledger premises, **AV**
  (pre-release body availability) and **CB** (content binding), this means a reorganisation that removes at least
  M_T + 1 headers the signer had checked, where M_T >= M(val) is the address's wait tier, or a signer shown a branch
  that is not the final one (eclipse; its price is not computed, section 6) (Fact F2). Without AV, Fork also holds
  when the final chain carries the signer's own header with a valid body that no honest party had received before
  the release; without CB, when it carries a second valid body under a checked header. Neither is a reorganisation.
- **A hash event** (section 4), classical, with q_X non-owner oracle calls of each kind, n = 8 n_v bits per hidden
  value and b the width of the tree hashes (256 in formats O and D32, 320 in format D40):

      eps_cl = m (q_s + 2 q_F + q_k + 64 q_c) 2^-n + 64 q_c N_e 2^-320
               + q_T N_T' 2^-b + N_T'^2 2^-(b+1) + (q_I + N_I)^2 2^-513
               + N_A^3 2^-257 + (N_A K)^2 2^-(n+1),

  with m = 2, K = 2L + Lambda L + 3 <= 3,072, N_e <= 943,632, plus the forgery advantage Adv_fb of the post-quantum
  leaves. N_A, N_T', N_I are the honest population's addresses, tree-hash evaluations (discarded candidates
  included) and intents; for the salt term N_A is the sum of the per-wallet address caps fixed at setup
  (revision 8, 4.2 item 1). The last two terms do not shrink with q: at N_A = 2^40 the salt term alone is 2^-137.
  The salt term counts accepted addresses, not tree candidates, only because the wallet follows the generation
  policy W9 (revision 5): a union over all N_T' = 2^44 candidates would give 2^-125, above the 2^-128 residual
  criterion (section 4.2 item 1).
  The same bound holds for both chain variants and for addresses created after the adversary starts, because the
  wallet's choices read no hidden value (W10, revision 6). Revision 5 multiplied the single-chain key term by L to
  avoid assuming this for e_0, but its Fact D already assumed it for every choice. If only the choice of e_0 were
  freed, a union over e_0 would be needed in items 3 and 4 of 4.2, giving 2^-111.0 at n_v = 32 and q = 2^128 instead of
  2^-120.9 (n_v = 40: 2^-175.0); `proof_e2_r6.out` Y1 shows on a toy that a wallet which reads its chain values to
  pick e_0 does reach the factor L.
  The quantum counterpart is Theorem 1-Q / 1-Q' of `PROOF-E2-QROM.md` (section 5 here).

Censorship of any length and a host that withholds the released spend do not by themselves make a theft (Theorem 1 has
no censorship condition): BAD and not Fork_P still has probability at most eps_cl + Adv_fb, and in the Fork form only
jointly with LP0 (2.2; qualified by internal check 12, which found this sentence unqualified). They freeze the attempt, which dies at the end of the next epoch; the owner can register
again only while the address has epochs left (L epochs), then only the fallback leaves remain; and a censoring
majority that also reorganises can create the excluded Fork (section 6).

Design changes needed to make the theorems true, each shown necessary by a counterexample or a check:
- **a one-epoch spend window (D = 1)** (sim S3);
- **the wait bound to the address, not to the coin** (sim S5);
- **the epoch key tweaked by salt and epoch** (`proof_e2_check.py` X2, lemma K3);
- **post-quantum leaves only beside the hash-path leaf, at depth exactly 1** (otherwise the model's adversary
  spends a classical leaf);
- **one P per group** (lemma GRP: 21 of 41 mixed-P pairs never have a common spend window);
- **a header-difficulty rule for the signer** (otherwise an eclipse with cheap headers steals while the real
  epoch is open);
- **the literal script S in the witness** for a BIP-360 spend (`proof_e2_r3.py` 1: the reconstruction witness fails
  BIP-360's root check);
- **a release deadline for liveness** (`proof_e2_r3.py` 5 and sim S10: a release at the latest tip W2 allows can
  expire with C <= P - M), **measured on the inclusion chain** (revision 5; `proof_e2_r5.py` F6 and sim S12: a
  signer whose checked tip is stale meets a deadline on its own tip while the spend can no longer confirm);
- **a salt generation policy** (W9, revision 5; `proof_e2_r5.py` F4: a wallet that grinds its subtree root
  concentrates salts, and the salt term would have to be taken over candidates);
- **40-byte tree nodes and 40-byte chain values** for any 128-bit post-quantum claim (section 5.5); not sufficient
  by themselves.

## 1. Specification proved

### 1.1 Encodings and value profile

- `TH_t(m) = SHA256(SHA256(t) || SHA256(t) || m)`, the BIP-340 tagged hash, `t` an ASCII tag.
- `SH(d, m, n)` = the first n bytes of SHAKE256(`byte(len(d)) || d || m`), `d` an ASCII domain string.
- `le24`, `le16`, `le32`: little-endian; `be32`: big-endian. `op` = txid (32) || le32(vout), 36 bytes.
- **Value profile** n_v, a consensus constant of the deployment: **n_v = 32** (chain values, keys and address
  secrets of 32 bytes) or **n_v = 40** (40 bytes). n = 8 n_v. The analysis covers both; **n_v = 40 is the one
  recommended for any 128-bit post-quantum claim** (sections 5 and 5.5: with n_v = 32 the displayed quantum bound
  reaches one at 2^123.27, below 2^128; the quantum proof is a draft checked once by an AI agent).
- **Chain step** at tweak (sigma, pos):
  `Step_t(x, sigma, pos) = TH_t(x || sigma || be32(pos))` if n_v = 32 (52-byte input, one SHA-256 compression
  after the tag midstate), `SH(t, x || sigma || be32(pos), 40)` if n_v = 40 (66-byte input, one Keccak-f).
- Every hash input below is a concatenation of fixed-length fields, except the intent template of 1.4, which
  is length-prefixed as in BIP-341. All encodings are therefore injective.

### 1.2 Parameters

| Name | Value | Role |
|---|---|---|
| format | O (ordinary P2MR, BIP-360 leaf), D32 or D40 (dedicated witness program) | 1.5; O is the BIP-360 one |
| leaf version | 0xC6 (control byte 0xC7), a placeholder not yet checked against BIP-360's final values | hash-path leaf |
| b | 256 (formats O, D32) or 320 (format D40) | width of the tree hashes and of the program |
| n_v | 32 or 40 bytes (deployment constant) | size of chain values, keys, address secrets |
| P | 6, 12, 36 or 144 blocks | epoch length, per address |
| Lambda | 1 or 4 | fee ladder levels per epoch |
| L | 1,023 if Lambda = 1, 255 if Lambda = 4 | epochs per address (hash-path lifetime) |
| S_max | 1,024 | chain steps per input, worst case (implied by L) |
| tiers T | 0..4 with M_T = 3, 6, 20, 50, 100 and value caps V_T = 80,000; 290,000; 13,800,000; 12,800,000,000 sat; none | wait after the epoch closes, by address |
| allowed (P, T) | M_T <= P - 3 | window of at least 3 blocks |
| R_max | 262,144 record bytes per block (6,553 records) | ordinals fit 2 bytes; bounds N_e |
| retention | 288 blocks | oldest record a spend may point to |
| n_max | 64 members per record | |

`M(val)` = the smallest M_T with val <= V_T. The value caps are the hard bound of `vault_record_fixes.md` 4.1 at
a 45 % coalition; they are a policy input, not part of the proof. The proof only uses M(val) <= M_T.

`pcode` (1 byte): bits 0-1 select P, bit 2 selects Lambda (0: 1, 1: 4), bits 3-5 the tier T, bits 6-7 zero.
A pcode with T > 4, nonzero bits 6-7 or M_T > P - 3 makes the hash path invalid. The pcode has no D field:
D = 1 always.

### 1.3 Address, tree and key schedule

Owner side, per address alpha (hardened derivation only, as `spec.md` 10.1):

```
t_alpha  = SH("SE2/addr", kseed || c (1) || idx (4), n_v)                        secret
B        = the sibling subtree; every leaf under B is a post-quantum signature leaf
           (WOTS+ 0xC8 or Anchor 0xC4), unique per address                         (rule W7)
sigma    = first 16 bytes of B                                                    public salt
f_0      = SH("SE2/ftop", t_alpha || sigma, n_v);   f_{i+1} = Step_"SE2/f"(f_i, sigma, i),  i = 0 .. L-1;  F = f_L
N        = Lambda * L
g_N      = SH("SE2/gtop", t_alpha || sigma, n_v);   g_{q-1} = Step_"SE2/g"(g_q, sigma, q),  q = N .. 1;    G = g_0
epoch index i = e - e_0 in [0, L);  level j in [0, Lambda);  g-position q(i, j) = Lambda i + j + 1
key       kappa_{alpha,i} = SH("SE2/key", sigma || le24(e_0 + i) || f_i || g_{q(i,0)}, n_v)
release (i, j)            = the pair ( f_i , g_{q(i,j)} )
leaf script S_alpha       = F (n_v) || G (n_v) || le24(e_0) || pcode (1)             2 n_v + 4 bytes
output, formats O, D32    = root = TapBranch( TapLeaf(0xC6, S_alpha), B )             depth exactly 1, 32 bytes
output, format D40        = root = Branch40( Leaf40(0xC6, S_alpha), B )               depth exactly 1, 40 bytes
```

In format D40, B is the 40-byte root of the post-quantum subtree, built with Leaf40 and Branch40 (1.5.2) throughout,
and sigma is its first 16 bytes.

- f runs forward and g backward, so a release (f_i, g_q) gives every f at index >= i and every g at position
  <= q. One release gives the key of its own epoch only, at levels <= j (Lemma K).
- The key input names its address and epoch through (sigma, e): one key query can hit at most m owner keys.
- The wallet generates subtrees, and hence salts, by the policy W9 (1.6): acceptance never reads the root except
  to reject a salt that repeats one of the wallet's own (the fallback leaf is already unique per address).
- **Single-chain variant:** no f; `kappa_{alpha,i} = SH("SE2/key", sigma || le24(e_0 + i) || g_{q(i,0)}, n_v)`;
  leaf `G || le24(e_0) || pcode`; witness without f. Every statement below holds for it with the computable set
  of Lemma K(a), single-chain clause. It saves n_v / 4 vB per input in format D (8.0 vB at n_v = 32, 10.0 at
  n_v = 40) and n_v / 2 vB in format O, where both A and S lose a value (16.0 and 20.0 vB). Two chains add
  single-release isolation (Lemma K(b), a two-chain property only) but no security in this model: single-chain safety
  rests on Lemma K(a) and the closed windows of Lemma T (revision 12); which to deploy is a design decision, left
  open.

### 1.4 Records and intent

- **Carrier.** An annex TLV of a new type (placeholder 0x51) in any Taproot or P2MR input. Its value is a
  nonempty list of 40-byte commitments. A block holds at most R_max record bytes. Commitments are numbered in
  block order (transaction index, then input index, then position) by an ordinal in [0, 6553).
- **Commitment** of one owner for one transaction spending n owner coins (1 <= n <= 64) of addresses with one
  common P, members in input order:

```
c = SH("SE2/rec", byte(n) || [ kappa_k || sigma_k || le24(e_k) || op_k ] for k = 1..n || I, 40)
```

  `kappa_k`, `sigma_k`, `e_k` are member k's epoch key, salt and the epoch the record is meant for. The salt and
  epoch cost nothing on chain (validators know them); they make every key field a tweaked input.
- **Well-formed record-hash inputs (revision 4).** byte(n) can say up to 255, but only inputs of exact length
  1 + n (n_v + 16 + 3 + 36) + 64 bytes with 1 <= n <= 64 are **well-formed**; only they have **member fields**. The 64
  lengths are distinct (`proof_e2_r4.out` R1). Validators (V7) and the owner evaluate only well-formed inputs; the
  proofs count member fields of well-formed inputs only (check-3 finding 2: revision 3 said "at most 64 fields" of
  every input, which was false).
- **Intent** `I = SH("SE2/intent", T, 64)`, with T the template of `spec.md` 7.2 except that the ladder flag is
  `0x00 | 0x01 || u (1) || s (le32)` (the sizes of `vault_record_fixes.md` 3.2): version, locktime, the ladder
  flag, every input (outpoint, sequence, spent amount, spent scriptPubKey, annex hash), every output with the
  level-0 template value `value'[u] = value[u] + j s` in ladder mode. It covers the whole transaction except
  witnesses.
- **The owner's transaction at a level (revision 3).** When the owner computes an intent I it stores the template
  T_o(I) it hashed. For a level j, `tx_o(I, j)` is the transaction without witnesses whose template at level j is
  the stored T_o(I): output u carries value'[u] - j s, so the fee is fee_0 + j s (`spec.md` 7.3). The level-j
  template map is injective on transactions without witnesses, so tx_o(I, j) is well defined once T_o(I) is; T_o(I)
  is unique unless two owner templates share an intent, which is part of the intent event B_I (section 4). Without
  the ladder only j = 0 exists.

### 1.5 Spend: witness and validation

Revision 2 specified one witness, `[W, control]`, from which validators rebuilt the leaf script S' and checked
`TapBranch(TapLeaf(0xC6, S'), B')`. That is not valid under BIP-360 as written (review item 1): a BIP-360 node
takes the literal second-to-last witness element as the leaf script and checks the Merkle root over it before any
leaf-version rule, so it would check `TapBranch(TapLeaf(0xC6, W), B')` and reject the spend; an unknown leaf version
does not bypass the root check. (`proof_e2_r3.py` 1 shows the failure with real hashes.) Revision 3 therefore has
two formats: format O, an ordinary P2MR leaf valid under BIP-360 as written, and format D, a separately specified
witness program in which reconstruction is the program's own rule.

#### 1.5.1 Format O: ordinary P2MR leaf (BIP-360 as written)

Output: a P2MR output (BIP-360) whose root is `TapBranch(TapLeaf(0xC6, S_alpha), B)`.

Witness of a hash-path input: `[ A , S , control ]`, optional annex.

```
A        = f (n_v) || g (n_v) || le24(h_r) || le16(ord)            2 n_v + 5 bytes (69 or 85)
           ladder mode, first hash-path input only: || j (1) || u (1) || s (4)
S        = F (n_v) || G (n_v) || le24(e_0) || pcode (1)            the literal committed script, 2 n_v + 4 bytes
control  = control byte (0xC7) || one 32-byte path node            33 bytes
single-chain variant:  A = g || le24(h_r) || le16(ord) (n_v + 5);  S = G || le24(e_0) || pcode (n_v + 4)
```

BIP-360 itself checks `TapBranch(TapLeaf(0xC6, S), node) = program`. If BIP-360 keeps BIP-341's rule that a leaf
version unknown to a node succeeds after the root check (to be confirmed against the final BIP-360 text), the rules
below for leaf version 0xC6 only restrict, so they are a soft fork on top of BIP-360. Leaf-0xC6 semantics: the stack
left after removing S, the control block and the annex is exactly [A], and the input passes V1 to V8 below with V5
read as **V5-O**.

#### 1.5.2 Format D: dedicated witness program

A new witness version w_D (placeholder: any version not otherwise assigned), so old nodes treat it as
anyone-can-spend (BIP-141) and the rules only restrict. Two widths:

```
Leaf40(v, s)    = SH("SE2D/leaf", byte(v) || compact_size(len(s)) || s, 40)
Branch40(a, b)  = SH("SE2D/branch", min(a, b) || max(a, b), 40)        (lexicographic order)
D40: program    = Branch40(Leaf40(0xC6, S_alpha), B)                     40 bytes
D32: program    = TapBranch(TapLeaf(0xC6, S_alpha), B)                   32 bytes
witness         = [ W , control ], optional annex
W               = f (n_v) || g (n_v) || le24(e_0) || pcode (1) || le24(h_r) || le16(ord)   2 n_v + 9 bytes
                  (ladder: first hash-path input adds j (1) || u (1) || s (4); single chain: no f)
control         = control byte (0xC7) || one path node of 40 bytes (D40) or 32 bytes (D32)
```

40 bytes is the largest SegWit witness program (2 to 40 bytes), so D40 uses the whole width. In D40 every tree hash
is 40 bytes wide (leaf, branch and the subtree B); widening only the outer program would leave the inner 256-bit
nodes as targets (section 5.5). The post-quantum leaves under B (their leaf versions, key commitments and widths
under Leaf40) are **not specified here** and need their own analysis before format D can be deployed. Inputs pass
V1 to V8 with V5 read as **V5-D**.

#### 1.5.3 Validation rules (both formats)

A transaction `tx` in a block at height s is valid only if every hash-path input x (spent value val, spent program)
passes:

- **V1 Format.** A and S (format O) or W (format D) parse; pcode is valid; the control block has exactly one path
  node. Ladder mode: every hash-path input has Lambda = 4, `j < 4`, `u < n_out`, `value[u] + j s <= MAX_MONEY`.
  Otherwise j = 0.
- **V2 Tier.** M(val) <= M_T.
- **V3 Pointer.** `h_r < s`, `s - h_r <= 288`, and the block of this chain at height h_r has a commitment with
  ordinal `ord`; call it R. (Absolute pointer: the same witness is valid at every height of the window.)
- **V4 Epoch.** `e = floor(h_r / P)`, `i = e - e_0`, `0 <= i < L`, `floor(s / P) = e + 1` and
  `s - (e + 1) P >= M_T`, with s the height of the block on its own branch (revision 12: after a reorganisation the
  rule is applied again at the re-inclusion height, and the window is never extended; 1.8).
- **V5-O Chains against the anchors in S.** BIP-360 has already checked the root over the literal S. Let B' be the
  path node and sigma its first 16 bytes; read F, G, e_0, pcode from S. Step f forward from position i through
  L - 1 and require the result to equal F. Step g backward from position q(i, j) down to 1 and require G; let g_key'
  be the value at position q(i, 0), reached after j steps.
- **V5-D Chains and reconstruction.** Let B' be the path node and sigma its first 16 bytes. Step f forward from
  position i through L - 1 to F', g backward from q(i, j) to 1 to G' (g_key' as above). With
  S' = F' || G' || le24(e_0) || pcode, require `Branch40(Leaf40(0xC6, S'), B')` (D40) or
  `TapBranch(TapLeaf(0xC6, S'), B')` (D32) to equal the program.
- **V6 Key.** `kappa = SH("SE2/key", sigma || le24(e) || f || g_key', n_v)`.
- **V7 Group.** The hash-path inputs of tx with the same (h_r, ord), in input order, form the group (n <= 64).
  **All members have the same P**, else tx is invalid. `R = c(group members' (kappa, sigma, e, op), I(tx))`.
- **V8 Ladder.** The fee at level j is fee_0 + j s, as `spec.md` 7.3.

#### 1.5.4 Byte layouts and costs

Per input: 41 vB outside the witness plus witness / 4; witness = 1 count byte + one length byte and the bytes of
each element. Payment: 10.5 vB overhead, two outputs of 43 vB (32-byte program) or 51 vB (40-byte program).
Registration allowance per record: 10 vB (the 40-byte commitment at witness weight) plus 1/100 of a 407 vB sponsor
carrier (a WOTS+ input of 352 vB, one 43 vB output, overhead and 1.5 vB of annex framing, from `vault_fix_costs.py`)
= 14.07 vB at batch 100; 30.35 at batch 20; 417 for a record carried alone. These carrier figures are a cost model,
not certified. Ladder: +6 bytes = +1.5 vB per transaction. The review's table (n_v = 40, no ladder, batch 100),
recomputed in `proof_e2_r3.py` 2, every row reproduced:

| Construction (n_v = 40) | witness B | spend input | + registration | 1-in/2-out | vs P2TR 154 |
|---|---|---|---|---|---|
| P2TR key path | 66 | 57.50 | 57.50 | 154.00 | - |
| **O, two chains** | 206 | 92.50 | 106.57 | 203.07 | +31.9 % |
| **O, single chain** | 126 | 72.50 | 86.57 | 183.07 | +18.9 % |
| D32, two chains | 125 | 72.25 | 86.32 | 182.82 | +18.7 % |
| D32, single chain | 85 | 62.25 | 76.32 | 172.82 | +12.2 % |
| D40, two chains | 133 | 74.25 | 88.32 | 200.82 | +30.4 % |
| D40, single chain | 93 | 64.25 | 78.32 | 190.82 | +23.9 % |

Whole-vB rounding of the spend transaction gives 183.07, 173.07, 201.07 and 191.07 for the D rows (the O rows are
already whole). D40's total is close to O's although its input is smaller, because both outputs widen to 40-byte
programs (+8 vB each). At n_v = 32: O 84.50 and 68.50 vB per input (195.07 and 179.07 per payment), D32 68.25 and
60.25, D40 70.25 and 62.25; n_v 32 to 40 costs +8 vB (two chains) or +4 vB (single chain) in format O. Revision 2's
figures (72.25 vB and 182.8 vB at n_v = 40) are the D32 row, not a BIP-360 spend. None of the D rows is implemented
or proved, and format D needs a new witness version.

**Caption for any headline drawn from this table (revision 5, round-7 review).** Every row is a modelled weight
comparison: 1 input, 2 outputs, batch-100 registration (a 407 vB carrier shared by 100 records), no fee ladder, the
delayed path without retries or fallback spends. The D40 single-chain row (190.82 vB, +23.9 %; 191.07 vB, +24.1 %, with
the spend transaction rounded from 176.75 to 177 vB) is a weight comparison, not a security level: it is not a "full
128-bit option" (section 0), and equal weight does not mean equal fee percentage. `proof_e2_r5.out` F7.

### 1.6 Wallet and signer rules (Pi)

- **W0.** One coin per address is recommended. The tier is chosen for the expected value; a larger payment
  makes V2 fail and the coin uses the fallback leaf.
- **W1.** A record for epoch e is broadcast while epoch e is open. At most one owner record per (coin, epoch).
  Never key a record for an epoch at or below the address's released counter. A group record joins only
  addresses with the same P.
- **W2 (release rule).** The signer releases (f_i, g_{q(i,j)}) for (alpha, e, j), to anyone including its own
  host, only if, in the chain V it has checked, the record is at (h_r, ord) with floor(h_r / P) = e, and V's tip
  t satisfies `(e + 1) P + M_T - 1 <= t <= (e + 2) P - 2`. **Header rule:** V starts at a checkpoint the signer
  trusts, less than one retarget period (2,016 blocks) below h_r, and every header of V meets the target that
  the consensus retarget rules assign to it, with no allowance below it; the record's inclusion is proved
  against V. (Revision 9: the proof's truth is used only for liveness; Theorem 1 never uses it. A false inclusion
  proof accepted by the signer makes the owner's own spend fail its pointer, V3 and V7, unless Fork: a freeze that
  burns the epoch, not a theft; section 4.3, Lemma C.) The signer then sets the released counter to e. A group release satisfies W2 for every member,
  so the tip is at least (e + 1) P + max M_T - 1. **Timing (revision 3):** the signer releases, and the spend is
  broadcast, at the earliest tip W2 allows, (e + 1) P + max M_T - 1, or as soon after it as it can. A later
  release is still safe (Theorem 1 holds for every tip W2 allows) but leaves fewer heights for inclusion. Theorem 2
  (revision 5) measures the deadline on the inclusion chain, not on V: with h_b the final chain's height when the
  spend is broadcast, it needs max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1. A signer whose view is stale (V's
  tip far below the network's) can meet t_rel + C <= (e + 2) P - 1 on its own tip while the window has already
  passed on the network (sim S12). **h_b cannot be observed** (revision 6, check-4 finding 13): it counts blocks of
  the final chain that exist at broadcast but that nobody honest has seen yet, for example blocks an attacker mines
  privately and publishes later. Checking the network's height therefore does not establish the deadline. What a
  wallet can do is broadcast only if max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1, where h_view is the
  best height its node sees at broadcast and W is a margin for blocks it cannot see; this implies the deadline only
  under the network assumption h_b <= h_view + W, which no wallet can verify (Theorem 2, section 6). The same holds
  for a stated signer lag Delta (h_b <= t_rel + Delta, release only if t_rel + Delta + C <= (e + 2) P - 1). At the
  earliest release a margin W fits only if W + C <= P - M (revision 7: W = 0 at P = 6, M = 3, C = 3); and no rule
  that reads only what the wallet sees can establish the deadline without some such network assumption (section 6).
- **W3.** A ladder bump releases a higher level for the same (alpha, e) and the same record.
- **W4 (release unit).** Releasing (alpha, e) releases every owner record keyed by kappa_{alpha,e}. At a reused
  address the wallet treats all of them as released.
- **W5 (revision 13, external review round 12).** If the attempt expires on the active branch (that branch's next
  height is above (e + 2) P - 1 and the spend is not in it), the wallet may register again for a later eligible epoch
  while the address has epochs left. Until then it re-evaluates the attempt after every disconnect (1.8, R3): a
  mempool eviction alone does not end it. (Revision 12 and earlier said "the attempt is dead"; see R3.)
- **W6 (seed, for the theorems' own terms).** The theorems take the address secrets t_alpha as independent uniform
  strings and exclude seed guessing (section 3, assumption on secrets). 12-word seeds (128 bits, about 2^64 Grover
  iterations) are not allowed for wallets that use this leaf. Revision 7 and earlier said "at least 256 bits (24
  BIP-39 words)"; that is not enough for an end-to-end claim, see W6'.
- **W6' (seed, end to end; revision 8, check-5 finding 18).** For a 128-bit claim end to end the wallet follows the
  QW1 specification of `PROOF-E2-E2E.md` section 2: a 40-byte root computed once through the oracle from entropy
  inputs with at least 320 bits of min-entropy, every secret one domain-separated derivation from the root, no 256-bit
  intermediate. Its Lemma W (proved in draft there) then replaces the independent uniform t_alpha by derived values at
  a cost that meets the per-query criterion; a 256-bit seed does not (2^35 at 2^32 wallets and Q = 2^128). A restore
  from backup must also respect premise DESC (section 3; reworded in revision 11): no derivation label is reassigned
  to a different address or creation descriptor. Round 10 showed that the recovery scan of `PROOF-E2-E2E.md`
  revision 4 does not ensure it (section 3).
- **W7 (tree).** Every leaf under B is a post-quantum signature leaf. The optional BIP-342 Schnorr leaf of
  `spec.md` 4.1 and 8.2 is not allowed: the model's adversary computes discrete logarithms, so that leaf is
  spendable by anyone once its key is exposed. A tree with a classical leaf is outside the theorem.
- **W8 (self-carry, optional; revision 3).** The record for the next spend of a change output may ride in the annex
  of the transaction that creates it (`vault_redteam.md`), when the change address uses the same P (then the
  record lands in epoch e + 1). The current intent commits to every input's annex hash, so this is a **forward
  dependency**: the next record, and hence the next transaction's intent and the change output's outpoint, must be
  fixed before the current record is registered. With the fee ladder each level changes the parent's outputs,
  hence its txid and the child's outpoint, so one carried record serves one level only. Allowed ways: plan the next
  spend in advance; carry one child record per ladder level (up to 4 x 40 bytes); use a later carrier; or an unbound
  carry field outside the intent, which this note does not analyse (stripping it would be a freeze, but its
  interaction with groups and the ladder is not checked). Self-carry is not used by Theorems 1 and 2.
- **W9 (salt generation policy; revision 5, round-7 item 8).** For each address index the wallet builds a candidate
  subtree from fresh per-address leaf data (its own seed and the index) and computes its root B once.
  It may discard a candidate for any reason that does not read the bits of B (a parameter choice, a failed self-test),
  and it must discard a candidate whose salt (first 16 bytes of B) equals the salt of one of its own earlier
  addresses; a discarded candidate is replaced by a candidate built from a new derivation index. Nothing else about
  B may influence acceptance: no vanity prefixes, no grinding, no choice among several finished candidates by their
  roots, and no dependence on other wallets' salts. **Revision 8 (check-5 finding 5):** the candidates are taken
  in a fixed order of derivation indices, each candidate's root input is fixed by the wallet's own secrets and index
  without reading the tree oracle at it, a discard that does not read B reads only the candidate's own leaf data (a
  failed self-test; not the chain, messages or the wallet's UTXOs, revision 9, wording of revision 10), and each
  wallet has an address cap fixed at setup. In design B of section 3 (`PROOF-E2-E2E.md` RC0), "earlier" means earlier
  in the fixed index order over every label below the cap, created or not, and the cap is a constant of the backup
  version, so a restore recomputes every accepted candidate (that note's RC3; final pass, check 7B finding 6).
  **Under birth binding of design A (revision 11, section 3)** the rejection of a
  candidate whose salt repeats an earlier address's salt is dropped (BB-W9): a slot accepts its first candidate that
  passes the self-test, the cap counts creation slots, and the salt bound below holds without the rejection.
  **Revision 10 (check 6, finding 2):** a self-test of an F3 candidate may
  recompute its chains, key commitments and nodes, but must not evaluate the digest domain QFB/msg on an input that
  begins with a real key's prefix P || byte(o) || R_fb || R_o, nor sign with a real key (`PROOF-E2-E2E.md` 3.4 and
  4.5: Theorem F needs that nobody reads the oracle on that prefix set before the key signs). Then, given the owner-side history, the wallet's next accepted salt is uniform on the 2^128 values
  minus its own earlier salts, provided the candidate root inputs of all wallets are pairwise distinct (premise R of
  4.2 item 1). Revision 9 proves this conditional law for the concrete fallback leaf F3 (B = Leaf40(0xC8, P || R_fb))
  from the independence of the root domain SE2D/leaf (4.2 item 1), and does not claim it for arbitrary subtrees. A wallet that does not follow W9 is covered only by the
  candidate-count bound N_T'^3 2^-257, which is 2^-125 at N_T' = 2^44 and fails the 2^-128 residual criterion.
- **W10 (choices read no hidden value; revision 6, check-4 finding 11).** Every choice the wallet and the signer make
  (when to create an address, e_0, P and the tier, which coins and intents go into which records, when to release,
  which tree candidates to keep under W9) is a function of the chain and the messages the wallet has seen (its UTXOs
  included), its schedule, its own random bits and its stored public data (salts, F, G, published commitments). No choice depends on the
  bits of a chain value, an epoch key or t_alpha that is **still hidden under the formal exposure definition** of 4.1
  (not computable at that time from the public anchors F, G and the releases, Lemma K(a)). Revision 6 said "that has
  not been released", which read literally would forbid the anchors F and G, public from creation and allowed as
  inputs to choices (round-8 item 4). A wallet that, for example, picks e_0
  after looking at its new chain values breaks this rule (`proof_e2_r6.out` Y1). Revision 5 used this assumption
  in Fact D and declined it in one place (4.2 item 3); revision 6 states it once and uses it everywhere.

### 1.7 Choices made where the sources were ambiguous or the theorem needed it

| # | Choice | Reason |
|---|---|---|
| 1 | Epoch keys per (address, epoch) from two hash chains (f forward, g backward) | Address/epoch separation, not per-coin keys: the key input has the address salt and the epoch, not the outpoint; the address is the disclosure unit (W4) and the outpoint is bound in the record. Two chains give single-release isolation: one release reveals only its own epoch, at levels <= j (Lemma K(b)). Two releases at one address expose every epoch between them; their safety rests on those epochs' windows being closed (Lemma T), not on the key schedule. A Merkle tree of keys would also isolate but costs 32 bytes per level (about +80 vB). |
| 2 | Spend window D = 1 epoch (E2 had D = 24, 12, 4, 1); the pcode no longer encodes D | With two releases at one address, epochs between them become computable whatever the key schedule; only D = 1 keeps their spends below the second release's sealed heights (Lemma T, sim S3). |
| 3 | Wait tier fixed per address in pcode, consensus cap M(val) <= M_T | Keys cannot be per coin at a reused address; binding the wait to the address answers the shared-key point (sim S5). |
| 4 | Absolute pointer (le24 height, le16 ordinal) | E2-P. |
| 5 | Chain steps with one compression or permutation each, S_max = 1,024 (sources: 2,048) | E2-D. S_max = 1,024 halves the hash-path lifetime (43 days instead of 85 at P = 6, Lambda = 1) to halve worst-case validation work; 2,048 would be equally safe at twice the work. |
| 6 | Retention 288 as an explicit rule | Mandated; redundant with D = 1 for P <= 144 (Lemma Ret). |
| 7 | Salt and epoch inside each record member | Tweaked multi-target bounds at zero on-chain cost. |
| 8 | Ladder level j explicit (1 byte), same j for all inputs, Lambda in {1, 4} (sources: {1, 2, 4, 16}), Lambda = 4 required in ladder mode | Removes a search; one rule for groups; fewer pcode values. |
| 9 | Record cap R_max = 262,144 bytes | 2-byte ordinals; bounds N_e. |
| 10 | Unknown pcode values invalid, not anyone-can-spend | Safer reading. |
| 11 | Release unit is (address, epoch) (W4) | What the key schedule can express. |
| 12 | Key input `sigma || le24(e) || f || g` (revision 2) | Without the tweak, one key query tests every owner's hidden g in the single-chain variant (finding 2). |
| 13 | Tree `TapBranch(TapLeaf(0xC6, S), B)` at depth exactly 1, post-quantum leaves only under B (revision 2) | The salt has one definition, and no leaf is spendable by a discrete-log adversary (findings 4, 5). `spec.md` 8.2's classical leaf is excluded. |
| 14 | One P per group, consensus rule V7 (revision 2) | Mixed-P groups rarely have a common spend window (finding 10). |
| 15 | Value profile n_v in {32, 40}; 40 recommended for the 128-bit target (revision 2) | With 256-bit hidden values the chain preimage search costs about 2^128 and no bound of the usual shape stays above it (finding 6). The displayed quantum bound (`PROOF-E2-QROM.md`, proved in draft, AI-checked once) reaches one at 2^123.27 at n_v = 32 and 2^145.57 at n_v = 40 for E2's own terms (SP). |
| 16 | Domains "SE2/..." (sources: "SE/rec"); chain tops under "SE2/ftop", "SE2/gtop" | Separate from the chain steps in both profiles. |
| 17 | Ladder fields u (1 byte) and s (4 bytes) as `vault_record_fixes.md` 3.2, not `spec.md` 7.2 (2 and 8) | Follows the E2 source. |
| 18 | Signer header rule (W2) and seed rule (W6) (revision 2) | Findings 9 and 11. |
| 19 | Format O witness [A, S, control] with the literal S; format D as a separate witness program (revision 3) | Revision 2's witness fails BIP-360's root check (review item 1). |
| 20 | Format D40: 40-byte program, Leaf40 and Branch40 throughout (revision 3) | The only width inside SegWit's 2-to-40-byte programs whose tree term can pass 2^128 at realistic populations (review item 9). |
| 21 | Earliest release recommended; release deadline in Theorem 2 (revision 3) | Late releases can expire (review item 3). |
| 22 | tx_o(I, j) defined through the stored owner template (revision 3) | "The unique transaction" was circular before excluding intent collisions (review item 5). |
| 23 | Salt generation policy W9, 16-byte salt kept (revision 5) | The salt term needs accepted salts to be uniform (round-7 item 8). The whole-B salt (`PROOF-E2-QROM.md` 7, and the reviewer's suggested simplification with an explicit relative index) would remove the term at n_v = 40 but does not fit one SHA-256 compression at n_v = 32 and needs a new proof; not adopted here. |
| 24 | Theorem 2's deadline on the inclusion chain; L5 split into L5a and L5b (revision 5) | A stale signer tip meets a deadline on V while the window has passed (round-7 item 7); an nLockTime beyond the window breaks the "without L5" conclusion (item 6). |
| 25 | W10 stated as a wallet rule (revision 6) | Fact D and every per-call bound need the owner's choices to read no hidden value; revision 5 used this without stating it as a rule (check-4 finding 11). |
| 26 | The broadcast margin W in W2 and Theorem 2 (revision 6) | The inclusion-chain height h_b is not observable (check-4 finding 13); the observable condition needs a stated margin W for unseen blocks. |
| 27 | B_salt as a causal stop in the classical experiment (revision 7) | Items 3 to 5 of 4.2 count m = 2 addresses per tweak, which holds only before a third address repeats a salt; the proof must not condition on that future event (round-8 item 3). |
| 28 | "Eligible until first inclusion" in L1, L2 and Theorem 2's proof; funding outputs in the final chain in L5a (revision 7) | "Valid at every height" fails after an ordinary early confirmation; a shallow fork above the released epoch can remove a funding transaction without any Fork_alpha (round-8 items 6 and 7; sim S13). |

### 1.8 Reorganisations: the window is kept, validity is per branch (revision 12, external review round 11)

Status: specification, following the round-11 reviewer's rule; checked on a toy ledger (`proof_e2_r12.out` H5, H6).
R3 and R4 reworded in revision 13 after external review round 12 (`proof_e2_r13.out` R1); R4's depth reworded again in
revision 14 after external review round 13 (`proof_e2_r14.out` D4).

- **R1 (consensus: keep the window).** V4 is unchanged. A block at height s that carries a hash-path spend for a
  record of epoch e is valid only if, **on that block's own branch**, (e + 1) P + M_T <= s <= (e + 2) P - 1, with V3
  (the record on that branch at h_r, h_r < s, s - h_r <= 288). The verdict is a function of the block and of its
  branch below it, as for every consensus rule; it does not depend on the tip, on later blocks, or on whether the
  transaction was confirmed on another branch.
- **R2 (a confirmed spend stays valid).** A spend included at an eligible height stays valid as the tip advances:
  later blocks do not change the verdict of an earlier block.
- **R3 (after a disconnect; reworded in revision 13 after external review round 12).** If the block that carries the
  spend is disconnected, the spend is valid again only if it is re-included at a height that qualifies on the new
  branch; the window does not move. Nodes recheck the transaction when it returns to the mempool after the
  disconnect, and evict it when it cannot go into the next block of the active branch: the next height is above
  (e + 2) P - 1, or its record or a funding output is not on that branch. (According to the round-11 reviewer, Bitcoin
  Core already rechecks transactions returned from disconnected blocks against the new tip; the window check is one
  more such check, not implemented anywhere.) **After a disconnect, the wallet re-evaluates the inputs, the
  registration pointer and the full epoch window for next-block inclusion on the active branch.** A next height below
  (e + 1) P + M_T is a wait, not a failure; a missing record or funding output can come back with a later
  reorganisation, and so can a next height inside the window (a branch with fewer blocks). An eviction is a node's
  decision about its current branch, not a property of the spend. **If the attempt expires on that branch** (next
  height above (e + 2) P - 1, spend not included), the wallet may register for a later eligible epoch under W5.
  Revision 12 said "an evicted spend is dead"; that sentence is withdrawn, because a later tip can restore
  eligibility (`proof_e2_r13.out` R1). Safety does not depend on the wallet's choice here: both spends carry released,
  hence authorised, intents (2.4), and if the old spend is included in the final chain in a block created after the
  release of the later epoch e' > e, its height is at most (e + 2) P - 1 <= (e' + 1) P - 1, below that release's tip,
  so the final chain differs from the released view there (Fact F1) and the run is in Fork for that release (R1 also
  checks this on the toy).
- **R4 (confirmation depth is for settlement only).** Recipients use confirmation depth to decide when they treat a
  payment as settled, for **settlement confidence**; consensus does not use it. **Settlement depth counts the spend's
  confirmations on the current active branch** (revision 14, external review round 13). Former confirmations on a
  branch that was later disconnected are **kept as history** (a node or wallet may record them), but they do not count
  toward settlement: revision 13 counted them, which can call a payment settled while it has fewer confirmations on
  the active branch, or none (`proof_e2_r14.out` D4: 5,760 of 10,400 toy runs at threshold 6, 800 of them with the
  spend absent from the active branch). The wait tier **M_T** is a
  different quantity and stays explicit in consensus and in the wallet: it fixes the window's first height
  (e + 1) P + M_T (V4, R1), the signer's earliest release tip (e + 1) P + M_T - 1 (W2), the slack W + C <= P - M_T
  (R5) and the depth M_T + 1 at which a header divergence is Fork (2.2). A rule that gave old confirmations a
  consensus status (for example "valid again on re-inclusion once confirmed in the window", or a window that grows
  with depth) would make a block's validity depend on its history, and any extension of the window beyond
  (e + 2) P - 1 breaks Lemma T(ii), the one place where D = 1 is used.
- **R5 (wallet slack).** At the earliest release, a wallet that allows W blocks of the final chain it has not seen
  and C blocks for inclusion needs **W + C <= P - M_T** (section 6, latency budget). At P = 6, M_T = 3, C = 3 the
  headroom is **zero**; a longer P buys slack (P = 12, M_T = 3: W <= 6; P = 36, M_T = 3: W <= 30 at C = 3). A
  re-inclusion after a reorganisation is a new inclusion at its own height, inside the same deadline.
- **What a reorganisation can still do.** A reorganisation that removes only the spend, while the record and its epoch
  stay, can make the spend expire: if the new branch passes (e + 2) P - 1 without re-including it, it is invalid from
  then on. Example (P = 6, M_T = 3, e = 10, window 69 to 71): the spend is included at 71; a reorganisation from height
  71 to a branch of tip 72 without it; the mempool evicts it; the record at 60 stays. The attempt has expired on that
  branch: a freeze, not a theft; the owner may register again (W5). (Only a further reorganisation to a branch whose
  next height is at most 71 would make the spend eligible again, R3.) A reorganisation that reaches the released epoch deeply enough to change the signer's
  view is Fork (2.2).

*Check (H5, H6).* A toy ledger with a validator, a mempool and reorganisations: the 11 allowed (P, M_T) pairs, records
at both ends of epoch e, spends at both window edges, every relevant fork height, new-branch length and re-inclusion
height, 10,766 runs. On every branch lo - 1 = (e + 1) P + M_T - 1 is rejected, lo accepted, hi = (e + 2) P - 1
accepted and hi + 1 rejected; no inclusion lies outside [lo, hi] (Lemma T(ii) holds on every branch); no verdict
changes when the tip advances 300 blocks; the mempool evicts exactly the spends that are expired or whose record is
gone; 590 runs expire through a reorganisation that removed only the spend. The two rejected alternatives fail: the
"valid again once confirmed" rule re-includes spends above (e + 2) P - 1 (23 runs), and a depth-dependent rule makes
one block at height 73 valid after one history and invalid after another. H6 brute-forces "safe for every unseen lead
up to W" against W + C <= P - M_T (no mismatch). The toy restates the rule as arithmetic on heights and branches: it
shows the rule is consistent at the edges, not that any node implements it.

## 2. Model

### 2.1 Oracles

The chain steps Step_f and Step_g, the key map Hk, the record map Hc, the intent map HI, the chain-top
derivations Hs ("SE2/ftop", "SE2/gtop"), and the tree hashes (TapLeaf and TapBranch in formats O and D32, Leaf40
and Branch40 in D40, b bits wide) are independent random oracles; the tree hashes are treated together as one
oracle family with outputs in {0,1}^b. For n_v = 32, a single SHA-256 compression under a fixed tag midstate is modelled as a random oracle on
its one-block input (an explicit assumption). Classical counts q_F, q_k, q_c, q_I, q_s, q_T bound the
evaluations of each oracle by anyone other than the owner: the adversary, relays, and validators (validation
evaluates witnesses through the same oracles). Convention: the adversary evaluates the chain step at every
chain value it puts in a witness, at the moment it outputs it (one extra call each). The address-secret
derivation "SE2/addr" is not modelled (assumption on secrets, section 3).

### 2.2 Ledger

- Each block is a pair (header, body) with a height, a parent and a creation time: the time the pair was first
  produced by anyone. A header alone is not a block. Two blocks with one header and different bodies are different
  blocks (revision 9). **Publication (revision 10, check 6 finding 11):** a block is **published** at the first time
  the pair is delivered to an honest party (a node, validator, relay or the owner's signer); from then on it is part of
  the public classical transcript. Publication is never earlier than creation. A body that exists only in the
  adversary's own registers, possibly never measured, is not published. **Validity (revision 11, round 10):** a block
  at height h is **valid on** a chain below h if the consensus rules accept it as that chain's next block. The verdict
  is a classical function of the blocks and of oracle answers; in the experiment honest validators compute it, and
  their oracle calls are classical and counted in Q (2.1).
- `V(tau)`: the chain the owner's signer has checked at time tau. **What the signer checks is headers** (W2's header
  rule) and one inclusion proof for its own record; it does not hold the bodies. As a model object (revision 9, round 9,
  Lemma IA; revision 11, round 10), V(tau) at height h is the header hdr_h the signer accepted there together with its
  **creation body** body*(h): the body of the first block with header hdr_h, in the deterministic publication order
  of premise TD below, that was **published strictly before tau** and is **valid on** V(tau) below h, or a placeholder "no
  body" if there is no such block. (Strictly: a block first delivered to an honest party at time tau itself is not
  a candidate of V(tau). The second part of revision 15 states this, internal check 11 finding 2: P_rho, TD, TV and AV
  read the transcript strictly before tau_rho, and Lemma FP fails if body* alone is read "at or before", because a
  candidate published at exactly tau_rho would then be body* while P_rho returns a placeholder; `proof_e2_r15b.out`
  G1. Every other "published before tau" or "before the release" in these notes, `PROOF-E2-QROM.md` and
  `PROOF-E2-E2E.md` included, reads strictly in the same way.) Below the signer's checkpoint, V(tau) is the checkpoint's own chain. Above a
  placeholder every height of V(tau) holds a placeholder: a sequence with no body at some height is not a chain, so no
  block is valid on it (revision 14 adds this to the definition: revision 13's definition did not say whether a
  block can be valid on a sequence that holds a placeholder; the first pass of revision 14 called it a consequence of
  the definition, which it was not, check 10 finding 10; it changes no Fork event, since a placeholder at a height
  where `C_inf` has a block is already Fork there). (Revision 9 took the first block
  **created** before tau, which included bodies kept private; revision 10 took the first block published before tau,
  valid or not.) The signer need not know body*(h). Revisions 10 to 13 said that body*(h) "is a function of the public
  classical transcript before tau (the published blocks and the honest validators' verdicts on them)"; that holds
  only under premise **TD**, or **TV with CB**, below (revision 14, external review round 13; revision 15, external
  review round 14, adds TV with CB to this sentence), and then for the transcript strictly before tau, which is what
  the release-frozen procedure P below reads; without either premise a verdict on an earlier published candidate may
  still be pending at the release, and body*(h) is not a function of the transcript. V(tau) contains only valid blocks published, hence created, strictly
  before tau (and placeholders, which equal no block).
- `C_inf`: the final chain, the honest chain at the end of the experiment's horizon. Its blocks are valid on it.
- A **release** rho = (alpha, e, j, tau) is the moment the signer hands out (f_i, g_{q(i,j)}). A transaction
  releasing several inputs makes one release per input address, at the same tau. Every block that uses a
  released value is created after tau.
- **Fork(rho):** `C_inf` and `V(tau_rho)` differ at some height <= (e_rho + 1) P_alpha - 1, where "differ at h"
  means that the block of `C_inf` at h is not the pair (hdr_h, body*(h)): a different header, **or the same header with
  a different body, or a header with no body published strictly before tau_rho that is valid on V(tau_rho) below
  it**
  (revision 9; "published" since revision 10, "valid" since revision 11; revision 8 compared blocks without saying that V(tau) holds bodies the signer never
  saw). `Fork_alpha` = the union over the releases at address alpha; `Fork` = the union over all releases.

**Fork is redefined, not enlarged (revision 11, round 10).** Revision 10 said that taking published bodies added "one
more case" to Fork and "narrowed nothing". That is wrong: revisions 9, 10 and 11 define three different events, and
revision 9's and revision 10's do not contain each other. The round-10 reviewer's example: under a header the signer
checked, a body A is created first and kept private, a body B is published, and the final chain uses B; revision 9's
Fork holds (its creation body is A), revision 10's does not. Conversely, a body created before the release but
published only after it, which the final chain uses, is Fork under revision 10 and not under revision 9. The
reviewer's second example: a garbage body published first under a genuine header, a valid body published later but
before the release, and the final chain using the valid one, is Fork under revision 10 with no reorganisation, no
eclipse and no hash event, so revision 10's exclusion was broader than its prose said. Revision 11 skips invalid
bodies: that run is not Fork, and revision 11's Fork is contained in revision 10's, the difference being exactly
the runs in which an invalid body was published first (`proof_e2_r11.out` F1, an exhaustive toy ledger: 4,700 runs;
183 in revision 9's Fork only, 753 in revision 10's only, 70 in revision 10's and not revision 11's, each with an
invalid body published first). The theorems are therefore **not inherited** from an earlier statement: **they are
proved directly for the revision-11 event.** The proofs use exactly three properties of body*(h), and each holds for
it: (i) body*(h) is the body of a block published, hence created, before tau (Fact F1); (ii) it is valid, so its
ordinals are below 6,553 (4.3 step 6, case B1); (iii) it is a function of the public classical transcript before
each opening that reads it, so the record targets T*(X) are fixed before the opening of X without the oracle's answer
at X (Lemma C; revision 15: of the transcript strictly before the release tau_g whose view it belongs to, which precedes
every opening that reads it). **Property (iii) is premise TD (revision 14), not a consequence of the definition, of TV or of AVT**
(external review round 13; see TD below); TV **with CB** also gives it (second part of revision 14, "Premise TV with
CB" below); (i) and (ii) hold by definition. For (iii),
the validators' verdicts are part of that transcript; a verdict that needed an evaluation of Hc at X while a key in X
was hidden is the flagged event B_pre (4.2 item 4) in the classical proof, and in the quantum proof such a call is
answered from the masked table before X opens (`PROOF-E2-QROM.md` 5.2 (c)).

**Two ledger premises (revision 11, round 10).** Revision 10 wrote that every Fork is a reorganisation removing at
least M_T + 1 checked blocks or an eclipse. With published bodies that is no longer exhaustive, and the round-10
reviewer gave the case: a header the signer accepted whose body is published only after the release puts in Fork an
execution with no header divergence and no binding failure (`proof_e2_r11.out` F1 (d)). The two premises that make the
sentence true are stated here, separately from Fork:

- **AV (pre-release body availability).** For every release rho and every height h <= (e_rho + 1) P_alpha - 1 at
  which V(tau_rho) holds a header, some block with that header, valid on V(tau_rho) below h, was published strictly
  before tau_rho.
- **CB (content binding).** No header has two different bodies that are both valid on the same chain below it, among
  the blocks published at any time and the blocks of `C_inf`. In Bitcoin this rests on the 256-bit binding of the
  header's Merkle commitment together with the consensus rules that make a mutated body invalid (the duplicated
  transaction case of CVE-2012-2459 gives an invalid body under the same header; such a body is not a creation body
  since revision 11). CB is an assumption on Bitcoin, outside E2's bound (`PROOF-E2-E2E.md`, ledger section).

**Fact F2 (revision 11).** If AV and CB hold, Fork(rho) holds if and only if `C_inf` and V(tau_rho) have different
**headers** at some height <= (e_rho + 1) P_alpha - 1. *Proof.* A different header is Fork by definition. Conversely,
suppose the headers agree at every height <= (e_rho + 1) P_alpha - 1 and Fork(rho) holds, and let h be the lowest such
height at which the blocks differ. The blocks below h agree, so `C_inf`'s block at h and body*(h) carry the same header
and are both valid on the same chain below h. By AV, body*(h) is not a placeholder, so the two bodies differ, which CB
excludes. QED. (`proof_e2_r11.out` F1 (e): on
all 600 runs of the toy ledger with AV and CB, Fork equals header divergence.) Under W2 the header divergence is at
depth >= M_T + 1 below the view's tip, so under AV and CB Fork is a reorganisation that removes at least M_T + 1
headers the signer had checked, or an eclipse. Without AV or CB it is not exhaustive, and the theorems do not need
either premise: they exclude Fork as defined above, whatever its cause.

**Fact F1.** If a block b of `C_inf` has height <= tip(V(tau)) and was created at or after tau, then `C_inf` and
`V(tau)` differ at height(b). (V(tau) holds only blocks published, hence created, strictly before tau, or a
placeholder, so its entry at that height is not b: a block with b's header and body created strictly before tau would
make b's own creation time earlier. Revisions 9 to 15's first part wrote "created after tau", which covers every block
that uses a released value; "at or after" is the exact complement of "strictly before", second part of revision 15.)

**Relation to a common-prefix assumption (revision 11 corrects it).** Let CP(k) say: for every tau, `V(tau)` and
`C_inf` agree at every height <= tip(V(tau)) - k (Garay, Kiayias and Leonardos's common prefix, applied to the
signer's view). Since revision 9 "agree" is on (header, creation body). A common prefix of **headers** gives CP(k) only
together with AV and CB (Fact F2); revision 10 said "only together with content binding", which omitted AV. Under
W2, tip >= (e + 1) P + M_T - 1, so Fork(rho) needs a disagreement at depth >= M_T + 1: **CP(M_T) excludes Fork.** In
words, under AV and CB the excluded event is a fork reaching back into the closed epoch, removing at least
M_T + 1 >= M(val) + 1 headers the signer had checked, or a signer shown a chain that is not the final one (eclipse).
W2's header rule makes an eclipse show headers that meet the consensus targets from a checkpoint less than one
retarget period below h_r; without it, an eclipse with cheap headers would close epoch e in the signer's view while the
real epoch e is still open, and Fork would cost almost nothing. The rule does not show that the attacker out-mined the
honest network by M_T blocks (revision 3, review item 12): the shown branch may fork from the honest chain before the
record, a retarget boundary between the checkpoint and the tip lets a branch with chosen timestamps lower its targets,
and the signer does not see the honest chain's progress during the eclipse. Fork's probability is not bounded here;
section 6 gives an idealised estimate for the reorganisation branch only.

**Several releases, several tiers (revision 3, review item 7).** Fork is a union over every release in the
experiment, each at the depth of its own address's tier. CP(k) is weaker for larger k, so CP(max M_T) over a group
does not exclude Fork for an earlier release at a member address with a lower tier (`proof_e2_r3.py` 6: a fork of
depth 4 against a tier-3 release is allowed by CP(6)). Excluding Fork needs CP(M_T) at every release at every
address involved, each at its own tier. A uniform CP(min M_T) over them also suffices, since it implies each per-tier
premise; it is **not equivalent** to them, as revisions 3 to 12 said ("or equivalently"): it can be strictly stronger,
because a divergence at a depth between min M_T + 1 and a higher tier's M_T at a release of that higher tier violates
the uniform premise and not the per-tier one (revision 13, external review round 12; `proof_e2_r13.out` R2). Its
failure probability can therefore be larger, and per-tier bounds give the smaller charge. (Revision 4, check-3 finding 7: Theorem 1's proof uses only
releases at the spent coin's address, so what each theorem needs is no Fork_alpha at the addresses it concerns, and
CP(M_T) at every release at alpha excludes Fork_alpha.)

**What the theorems bound (revision 12, external review round 11; revision 16, external review round 15).** Theorems
1, 1-Q and 1-Q' bound the probability of an intersection in one experiment: since revision 15,
**Pr[BAD and not Fork_P] <= B(Q)** with no ledger premise, hence **Pr[BAD and not Fork and LP0] <= B(Q)** (Lemma FP,
below). They do not bound **Pr[BAD and not Fork]** without LP0, they do not bound **Pr[BAD | not Fork]**, and they do
not bound Pr[BAD]. (Revisions 12 to 15 wrote "Pr[BAD and not Fork]" here; since revision 15 that is true only
jointly with LP0.)

- *The conditional form (revision 16, external review round 15).* Split not Fork on LP0:
  Pr[BAD and not Fork] <= Pr[BAD and not Fork and LP0] + Pr[not Fork and not LP0] <= B(Q) + Pr[not Fork and not LP0].
  So, whenever Pr[not Fork] > 0,

      Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork].

  Revisions 12 to 15 divided the theorems' bound alone by Pr[not Fork], which drops the term
  Pr[not Fork and not LP0], which nothing in these notes bounds: LP0 concerns when honest verdicts become public, and
  **even perfect agreement of the final chain with the signer's checked chain (not Fork) can coexist with a late
  verdict** (a verdict on the selected body, or on an earlier candidate under the same header, given only after the
  release). That is a failure of LP0, on which Fork_P can hold without Fork, so the theorems do not exclude BAD there
  (`proof_e2_r16.out` H1: on revision 15's toy, pairs with not Fork and not LP0, among them pairs with not Fork and
  Fork_P; H2: an exact finite example in which the division without that term is false and the bound above holds).
  The conditional form therefore needs a lower bound on Pr[not Fork] (a bound on Fork) **and** a bound on
  Pr[not Fork and not LP0]. The one exception is a model in which the ledger premises make not Fork **and LP0** hold on
  **every** execution (for example CP(M_T) at every release, AV and CB taken as deterministic assumptions, and TD's
  condition, or TV with local CB, at every height of every release); then Pr[BAD] = Pr[BAD and not Fork and LP0] and
  the theorems bound it. If not Fork alone holds on every execution, Pr[BAD] <= B(Q) + Pr[not LP0]. If Fork can happen
  with some probability, an adversary that makes Fork likely can make the conditional probability large while the
  joint one stays small: at Pr[not Fork] = 2^-100 the theorems give only
  Pr[BAD | not Fork] <= 2^100 (eps_cl + Adv_fb + Pr[not Fork and not LP0]).
- *An unconditional form* Pr[BAD] <= eps + Pr[Fork] + (a timeliness term, below) needs explicit bounds on:
  **common-prefix failure** at depth M_T + 1 for every release (each at its own address's tier); **eclipse** of the
  signer despite W2's header rule; **pre-release availability** of valid bodies (AV); **Bitcoin content binding** (CB;
  its generic SHA256d bound stops certifying at about 2^118.5, `PROOF-E2-E2E.md` 6.4); and **timely availability of
  the validity verdict** (TV, below). None of them is bounded in these notes.
- *The direction of the inclusion (revision 13, external review round 12).* A union bound Pr[Fork] <= Pr[CPF] +
  Pr[not AV] + Pr[not CB] needs **Fork contained in the listed ledger failures**. Let CPF be the event that at some
  release rho the headers of V(tau_rho) and `C_inf` differ at a height <= tip(V(tau_rho)) - M_T, with M_T the tier of
  rho's address (a header common-prefix failure at depth M_T + 1; an eclipse of the signer is such a failure, since
  its view's headers are not the final chain's). Then **Fork is contained in CPF or not AV or not CB**: if AV and CB
  hold, Fact F2 makes Fork(rho) a header divergence at a height <= (e_rho + 1) P_alpha - 1, and W2's tip
  t >= (e_rho + 1) P_alpha + M_T - 1 puts that height at or below t - M_T. Revision 12 wrote the reverse direction
  (the failures "are inside the excluded event"). That is not what the bound uses, and it is false for two of them: a
  second valid body under a checked header that the final chain does not use is a CB failure without Fork, and a
  header divergence above (e_rho + 1) P_alpha - 1 at depth more than M_T is CPF without Fork (`proof_e2_r13.out` R2).
  (A failure of AV is inside Fork, by Fork's definition; that does not help the bound.)
- *Timely availability of the validity verdict: a separate premise.* **TV.** For every release rho and every height
  h <= (e_rho + 1) P_alpha - 1 at which V(tau_rho) holds a header, an honest validator's verdict that some block with
  that header is valid on V(tau_rho) below h is in the public classical transcript before tau_rho. Revision 13 said
  that property (iii) above "needs TV, so that T*(X) is fixed before X opens". **TV does not give property (iii)**
  (external review round 13): TV asks for a positive verdict on **some** block with the header, while body*(h) is the
  **first** valid published one, so a pending verdict on an earlier candidate leaves body*(h) open (the A/B example
  under premise TD below). Property (iii) is premise TD, or TV with CB (below); TV is not necessary for it either (a
  placeholder fixed by
  negative verdicts satisfies TD and not TV; AV then fails, and the run is Fork if the final chain has a block there).
  TV is **not** implied by not Fork, AV and CB: a
  valid body published before the release but verified only after it gives a run with no Fork, AV and CB true, and
  TV false (R2). An unconditional statement must therefore charge it, either separately,
  Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TV], or through one **combined
  availability-and-timeliness** premise **AVT** (some block with that header was published **and** judged valid
  before tau_rho), which implies AV and TV: Pr[BAD] <= eps + Pr[CPF] + Pr[not AVT] + Pr[not CB]. Revision 13 took TV
  as the modelling premise of the theorems; **revision 14 replaces it by TD** (below), and the two charging forms of
  this bullet are superseded by the TD form there. AVT still implies AV and TV, and TD with AV implies AVT
  (`proof_e2_r14.out` D3). (Second part of revision 14, check 10 finding 4: the first form, with Pr[not TV], is valid
  again, for a different reason than revision 13 gave: TV fixes body* **together with CB**, which that form charges;
  see "Premise TV with CB" below. TV alone still does not.)
- *Uniform or per-tier common prefix.* The CPF above is per tier. A uniform CP(min M_T) suffices in its place (it
  implies every per-tier premise) and can be strictly stronger (see "Several releases, several tiers").

**Premise TD (transcript determination of body*; revision 14, external review round 13).** Revision 13's TV and AVT do
not make body*(h) a function of the transcript. The reviewer's example: under one header the signer checked, on one
prefix, body A is published first and body B second; before the release B has a public positive verdict and A's
verdict is pending. TV and AVT hold, and so does AV, but body*(h) is A if A is valid and B otherwise, and the
transcript before the opening does not say which. If both are valid, CB fails; a second valid body need not cause
Fork (the final chain may use body*(h)). `proof_e2_r14.out` D1 checks the example exactly: two runs with identical
pre-opening transcripts, TV, AVT and AV true and no Fork in both, body* = A in one and B in the other. D2 shows what
it costs on a toy target search (the target set is the commitment of body*, F(X) uniform on R values and read only at
the opening): with k earlier candidates whose verdicts are decided after the opening by F(X), the largest
Pr[F(X) in T*] over all strategies is (k + 1)/R (exhaustive at R = 4 for k <= 2 and at R = 8 for k <= 1), against
|T*|/R = 1/R when T* is fixed before the opening. The premise that removes the gap:

- **Publication order.** Candidates under a header are ordered by their publication events in the public classical
  transcript. Blocks first delivered to honest parties in the same step are ordered by a fixed public rule computable
  from the transcript (the byte order of the serialised bodies is the rule used here). "First" in the definition of
  body*(h) means first in this order.
- **TD(rho).** Fix a release rho at address alpha. Its **relevant openings** are the openings of the Hc inputs X whose
  target sets T*(X) (Lemma C) read V(tau_rho), that is, X has a field equal to an owner key whose rho_g is rho; an
  input whose only owner key is exposed at rho opens at tau_rho itself, so the earliest relevant opening is tau_rho.
  TD(rho) holds if, before tau_rho, the public classical transcript **establishes** body*(h) for every height
  h <= (e_rho + 1) P_alpha - 1 at which V(tau_rho) holds a header hdr_h, taking the heights upward from the signer's
  checkpoint (below it, the prefix is the checkpoint's own chain, fixed at setup), in one of these ways. Let pi_h be
  the prefix established at the heights below h, and the candidates the blocks with header hdr_h published before
  tau_rho, in publication order.
  - (a) **Selected body.** The transcript holds an honest validator's **positive** verdict that a candidate c is valid
    on pi_h, and a **negative** verdict on pi_h for **every** candidate published before c. Then body*(h) = c.
  - (b) **Placeholder** (how the transcript establishes a placeholder outcome, which the selection rule permits).
    Either pi_h holds a placeholder at a lower height (then body*(h) is a placeholder by the
    definition, with no verdict needed), or the transcript holds a negative verdict on pi_h for every candidate. When
    no block with header hdr_h was published before tau_rho there is no candidate, and the placeholder is
    established by the publication events themselves, which are part of the transcript.
  A verdict on a prefix other than pi_h does not count, and neither does a verdict on a later candidate while an
  earlier one is pending: in both cases body*(h) is not established and TD(rho) fails.
- **TD.** TD(rho) holds at every release rho. (The proofs use it only at the releases rho_g of 4.3 and Lemma C.)

*Where it is used.* Lemma C (T*(X) fixed once every owner key in X is exposed), item 6 of 4.2 (B_rec: T*(X) fixed
before the first evaluation of X) and 4.3 step 6 in the classical proof; in `PROOF-E2-QROM.md`, hypothesis S4' of
Lemma S' in the record search 5.2 (c) (T(x) computed at t(x) from the transcript and rho; one sentence there now
points here), and the same T*(X) in its 5.3 and 9.4.
Verdicts given before an opening by validators who evaluated Hc at a point of a hidden input are, as before, the
flagged event B_pre (classical) or answered from the masked table, part of rho (quantum); TD adds nothing there.

*What TD gives* (`proof_e2_r14.out` D3: an exhaustive two-height toy ledger with two candidates per header, validity
and verdict timing per prefix, ties and placeholders, 45,657 runs). On every run where TD holds (9,991), a procedure
that reads only the pre-opening transcript returns the true body* at both heights, so runs with one transcript have
one body*. TV and AVT at both heights do not: 681 transcripts carry runs with different body*. The prefix clause is
needed (a variant that accepts verdicts on another prefix is wrong on 2,006 runs), and so is the tie rule (5,508
runs tie two bodies that are both valid on the prefix). TD and AV imply AVT, and AVT implies AV and TV, at every height.

*Statement (revision 14; revision 15 replaces it by the Fork_P form below, of which it is the case where TD holds on
every execution).* **Theorems 1, 1-Q and 1-Q' are conditional on TD**: they bound Pr[BAD and not Fork] for experiments in
which TD holds on every execution. TD is a premise on the ledger and on the honest validators' publication of
verdicts; it is not observable by the signer, and nothing here bounds its failure. An unconditional statement would
read Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TD], and needs the theorems in the form
Pr[BAD and not Fork and TD] <= eps. TD before an opening is decided by the public classical transcript at that time,
so stopping the experiment at the first opening where it fails is a classical stopping time; the **stopped-experiment
proof** (the classical stop of 4.1 and the quantum hybrid of `PROOF-E2-QROM.md` run with that stop) has not been
written: **open**. The probabilistic charge of TD failure therefore remains open, as TV's did in revision 13.
(Revision 15: the Fork_P route below charges the failure by inclusion, so this stopped-experiment proof is no longer
needed; the probability of the failure is still not bounded.)

**Premise TV with CB (revision 14, second part; check 10, finding 4).** TD is stronger than the proofs need. Round 13's
example leaves body* open only because A may be valid while B is judged valid, and then A and B are two valid bodies
under one header on one prefix, which CB excludes. Define the transcript-only **procedure P**: take the heights
upward from the signer's checkpoint; at height h, with pi_h the prefix P has established below h, return a placeholder
if pi_h holds one, else the **earliest** candidate (in the publication order of TD) that carries an honest
validator's public positive verdict on pi_h given **strictly before tau_rho**, the release whose view P reconstructs,
else a placeholder. P always returns a value, and it reads only the signer's header view at tau_rho and the public
classical transcript strictly before tau_rho. (Revision 15, external review round 14: revision 14 wrote "before the
opening" here; for an input X whose fields have different releases, the opening is the last of them, and a reading at
the opening lets a placeholder of an earlier release acquire a body published after that release; the frozen form and
its use are in the next paragraph but one.)
- *Under TD*, P returns body*: in case (a) every candidate before c carries a negative verdict, so c is the earliest
  positively judged one; in case (b) no candidate carries a positive verdict, or the prefix holds a placeholder.
- *Under TV and CB*, P returns body*, by induction on the height: if pi_h is the true prefix V(tau_rho) below h, TV
  gives
  a public positive verdict on pi_h for some candidate; honest verdicts are correct, so that candidate is valid on
  pi_h; by CB it is the only candidate valid on pi_h, so it is both the earliest positively judged candidate and the
  first valid published one, body*(h). (Only the local form of CB is used: at most one candidate published before
  tau_rho is valid on the true prefix.)
- The two premises may be mixed height by height: P returns body* whenever every height satisfies the TD condition or
  TV and CB there. The theorems' **property (iii)** therefore holds under **TD, or TV with CB**, with the target sets
  read from P's output: T'(X) is always a function of the transcript before the opening and equals T*(X) on those
  runs, so every place that uses TD (Lemma C, 4.2 item 6, 4.3 step 6, `PROOF-E2-QROM.md` 5.2 (c), S4') goes through
  with T'(X). **Theorems 1, 1-Q and 1-Q' hold under premise TD, or under TV with CB** (proved in draft; unchecked).
- *What it changes in the charge.* CB is charged anyway, so the target form may read
  Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TV]. TD and AV imply TV (TD gives at each height a
  positive verdict on a selected body, or a placeholder; with AV the placeholder case cannot occur), so
  Pr[not TV] <= Pr[not TD] + Pr[not AV]. Charged as one event, not AV or not CB or not TV lies inside not AV or not CB
  or not TD, so the TV form is never worse than the TD form (term by term it costs at most a second Pr[not AV]); it is
  strictly better when TD
  fails only through an earlier **invalid** candidate whose negative verdict is still pending at the opening, a
  failure an adversary can cause cheaply (a body under a copied header, published before the honest one, whose
  rejection is slow). The stopped-experiment proof is the same item for either premise and stays **open** (revision 15:
  no longer needed, the Fork_P route below; and, as round 14 notes, the TV-with-CB improvement is an inclusion between
  unions of events, it does not order sums of individual probabilities).
- *Why TD is kept as well.* TD does not use CB: it fixes body* even when two valid bodies share a header and a prefix,
  which TV cannot. A model that does not grant CB, or that charges CB elsewhere, keeps TD.

`proof_e2_r14b.out` E1 (an exhaustive two-height toy ledger with two candidates per header, 45,657 runs, and a
one-height toy with three candidates, 493 runs): P returns the true body* on every one of the 9,991 TD runs, on every
one of the 2,800 runs with TV and local CB at both heights, and on every one of the 11,866 runs that satisfy the TD
condition or TV and local CB height by height (747 of them satisfy neither premise at both heights); runs grouped by
pre-opening transcript have one body* each. TD fails on 1,128 of the TV-and-CB runs, each with an earlier invalid
candidate whose verdict is pending. On the runs with TV at both heights P is wrong on 1,992 runs, every one of them a
local CB failure (681 transcripts carry two values of body*, as in D3). TD and AV imply TV at each height. The
three-candidate toy agrees (TD 175 of 175 runs, TV and CB 99 of 99, TD failing on 36 of those 99; every wrong answer
under TV, 60 runs, a CB failure). These toys show that P is right where the argument says; they do not show that any
ledger satisfies TD, TV or CB.

**The release-frozen procedure and the internal event Fork_P (revision 15, external review round 14).** Revision 14
substituted P's output for body* in the target sets only. The **terminal event** of the proofs still excluded the
semantic Fork, whose body*(h) is the first **valid** published body; validity is a function of oracle answers, and in
the games the proofs run (the detached experiment G_det of 4.1, the masked runs of `PROOF-E2-QROM.md` and the seed
games of `PROOF-E2-E2E.md` (Lemma W's simulated run) and of `PROOF-E2-QROM.md` 9.7) honest validators compute verdicts from that game's answers, not from the
real oracle. A premise on the real ledger (TD, or TV with CB) therefore does not identify the semantic body with the
transcript's inside those games. Round 14's repair, made here: define an internal fork event from the transcript
alone, use it in every game, and relate it to Fork only on real traces.

- **The release-frozen view.** Fix a release rho = (alpha, e, j, tau_rho). At every height h <= (e_rho + 1) P_alpha - 1
  at which V(tau_rho) holds a header hdr_h, taking the heights upward from the signer's checkpoint, let the candidates
  be the blocks with header hdr_h **published strictly before tau_rho**, in the publication order of TD, and set
  P_rho(h) = a placeholder if P_rho holds a placeholder at a lower height; otherwise the earliest candidate carrying an
  honest validator's positive verdict, **given strictly before tau_rho**, on the prefix P_rho has established below h;
  otherwise a placeholder. Below the checkpoint the view is the checkpoint's chain. P_rho reads only the signer's
  header view at tau_rho (a classical owner-side record) and the publications and verdicts strictly before tau_rho:
  nothing later, whatever opening reads it. The **P_rho view** holds (hdr_h, P_rho(h)) at each such height.
- **Frozen targets.** For a member field of an Hc input X that equals an owner key (alpha, e), with rho_g = rho_g(alpha,
  e) of Lemma C, the field's targets are the commitments with ordinal o < 6,553 in P_{rho_g}(h), for the heights h of
  epoch e: at most 6,553 per height **on every transcript**, whatever the selected body holds and whether or not the
  verdict that selected it was right (the truncation is part of the definition). They are stored at tau_g, and
  **T_P(X)** is their union over X's fields that equal an owner key, formed at the opening t(X). |T_P(X)| <= 64 N_e
  outside B_coll (on Good, or Good', in the quantum proof) and 64 m N_e on a B_coll branch, the counts of Lemma C.
  **Two different facts give the count** (revision 16, external review round 15): the truncation gives at most 6,553
  ordinals per height, so at most N_e = 943,632 targets per owner identity that a field equals, **on every
  transcript**; the sharper total **64 N_e = 60,392,448** (at P_alpha = 144) also uses **one owner identity per
  field**, which holds on Good (Good' under AC) in the quantum proofs and outside B_coll in the classical proof, not on
  every transcript (on a B_coll branch a field can equal the keys of the m addresses sharing its salt, hence
  64 m N_e). `proof_e2_r16.out` H3 recomputes both. T_P(X)
  is a function of the header views and of the classical transcript strictly before the last tau_g of X's fields,
  hence before t(X), on every run of every game, with **no premise**.
- **Fork_P(rho):** `C_inf` and the P_rho view differ at some height <= (e_rho + 1) P_alpha - 1: another header, the
  same header with another body, or a placeholder. Fork_P,alpha and Fork_P are the unions over the releases at alpha
  and over all releases. In each game Fork_P is computed from that game's own transcript (its verdicts included), so it
  is decided by a final measurement of classical registers in the real run, in G_det, in the auxiliary and masked runs
  and in the seed games alike.
- **Why freeze** (`proof_e2_r15.out` F1, an exact two-height toy: 247,360 runs, 742,080 run and final-chain pairs).
  Let U be the same procedure read at a later opening t(X) > tau_rho (a second field of X opens later). The toy prints
  a run in which TD holds, the view at the upper height is a placeholder established by the absence of candidates
  before tau_1, and a body published and judged between tau_1 and t(X) is what U returns: U differs from body*, the
  final chain that uses that body has Fork and not Fork_U, and its block, created after the release, agrees with U,
  so step A2 of the extraction fails for U (22,080 pairs). U differs from body* on 17,504 TD runs; on the runs that
  also satisfy AV it never does (0 runs: with a valid body before the release at every height, a later verdict cannot
  move the selection under the TD condition or TV with local CB). The frozen P_rho has no A2 failure on any pair.

**Lemma FP (revision 15). Status: proved in draft.** Let **LP0** be the event that at every release rho and every height
h <= (e_rho + 1) P_alpha - 1 at which V(tau_rho) holds a header, taking the heights upward, the **TD condition** holds at
h (case (a) or (b) of TD(rho) on the true prefix V(tau_rho) below h) **or TV and local CB** hold at h (body*, TD, TV and AV
read "before tau_rho" strictly; for body* this is the definition of V(tau) since the second part of revision 15), and let **LP** = LP0 and AV (round 14's premise set, which round 14 calls L; renamed
here because L is the number of epochs per address). On every **real trace** in LP0,
P_rho(h) = body*(h) at every such height of every release; so
Fork_P(rho) = Fork(rho) at every release, Fork_P = Fork and Fork_P,alpha = Fork_alpha. *Proof.* Induction on the
height, as for P in the paragraph "Premise TV with CB" (revision 14): if P_rho has established the true prefix below h,
the TD condition at h makes the selected candidate both the first valid and the first positively judged one, or makes
both values a placeholder; TV with local CB gives a positive verdict on some candidate, which is valid (honest verdicts
on real traces are correct) and, by local CB, the only valid candidate, so it is body*(h). Both premises and P_rho read
the same transcript, strictly before tau_rho, so the induction compares like with like. Fork(rho) and Fork_P(rho)
compare `C_inf` with two views that are then equal. QED. AV is not used; LP is contained in LP0, so the equality holds on
LP. A **real trace** is one of an experiment in which validity, hence body*, is defined with the oracle that the honest
validators themselves query: the real experiment, and `PROOF-E2-E2E.md`'s E_real and E_ideal (in E_ideal only the Der
values change, the oracle is the same for everyone). It is not a trace of G_det, of the auxiliary or masked runs, or of
Lemma W's simulated run, where validators receive detached, masked or simulated answers; that is why the theorems are
proved there for Fork_P, and Lemma FP is applied only at the end, to the real experiment. Off LP0 the events differ in both directions (`proof_e2_r15.out` F3: 64,960 toy pairs, 62,752 with Fork_P and not
Fork, 2,208 with Fork and not Fork_P; round 13's A/B example gives one of each).

**The theorems in the internal form.** The proofs of Theorems 1, 1-Q and 1-Q' run with T_P(X) and Fork_P in place of
T*(X) and Fork: 4.2 item 6 and 4.3 here, `PROOF-E2-QROM.md` 5.1, 5.2 (c), 5.3, 9.4, 9.5 and the display of 9.7. The
extraction, re-run for Fork_P with no ledger premise (`proof_e2_r15.out` F4: no failure on any toy pair):
- **A2.** A block of `C_inf` created after tau_2, at a height <= (e_2 + 1) P - 1, is neither a placeholder nor a
  candidate published strictly before tau_2 (its creation would be earlier), so it differs from the P_{rho_2} view:
  Fork_P(rho_2).
- **B1.** If `C_inf` agrees with the P_{rho_g} view at h_r, its block there is P_{rho_g}(h_r); the commitment R that tx's
  pointer names sits at an ordinal below 6,553 in that block (the record-size rule R_max of 1.2, which reads no oracle,
  holds for the blocks of `C_inf` in every game), so R is in T_P(X).
- **B2.** If they differ at h_r, that is Fork_P(rho_g) by definition.
The target count stays 64 N_e, so every term and figure is unchanged (F6 recomputes N_e = 943,632 < 2^19.85 and the two
record terms, 2^-166.15 classical and 2^-35.15 quantum at 2^128 calls). In this form the theorems need **no ledger
premise**:

    Pr[BAD and not Fork_P] <= B(Q),

with B(Q) = eps_cl + Adv_fb (Theorem 1) or the displays of Theorems 1-Q and 1-Q'. By Lemma FP, not Fork and not Fork_P
coincide on LP, so BAD and not Fork and LP lies in BAD and not Fork_P, run by run, and

    Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q).

When LP (or only LP0) holds on every execution this is revision 14's conditional statement Pr[BAD and not Fork] <= B(Q).
The oracle is never conditioned on CB, TD or AV: the premises enter only through the run-by-run equality of Lemma FP.

*The charge.* Pr[BAD] <= Pr[BAD and not Fork_P] + Pr[Fork_P], and Fork_P lies in Fork or not LP0 (on LP0 the two events are
equal), so Pr[BAD] <= B(Q) + Pr[Fork or not LP0]. With Fork inside CPF or not AV or not CB, and not LP0 inside not TD and
inside not TV or not CB (local CB follows from CB), the excluded event lies in CPF or not AV or not CB or not TD, and in
CPF or not AV or not CB or not TV: the two target forms of this section, read as unions of events. The
stopped-experiment proof that revision 14 left open is not needed for this charge. **Ledger failure stays a separate
obligation**: nothing here bounds Pr[CPF or not AV or not CB or not LP0] (open, section 12).

*Scope of the restatement.* Theorems 1, 1-Q and 1-Q' are restated in this form in section 4 and in `PROOF-E2-QROM.md`
(sections 0, 5 and 9). Every other sentence of these notes that says a statement holds "under premise TD, or TV with CB"
reads, since revision 15, in the same form: the bound is on BAD and not Fork_P with no premise, and on BAD and not Fork
and LP. Revision 15's first part did not edit `PROOF-E2-E2E.md`; that note's revision 9, made afterwards, restates its
displays (3.3, Lemma BB, RC(ii), 5.7, 6.1, the composed bound, section 7) for Fork_P, with Lemma W's composition
carrying Fork_P, which is decided by classical registers in both the ideal and the real seed experiments; its second
part lists in 3.1 what Fork_P reads (internal check 11, findings 4 and 6).

Every sentence of these notes that states a security level refers to the joint form. "Freeze, not theft" (section 6)
and the intent-safety statements of sections 0 and 7 are event inclusions (BAD and not Fork_P is inside the hash
events and a forgery; on LP0, BAD and not Fork is the same event), which is the same statement. `PROOF-E2-E2E.md` 6.1 had a sentence that read as a bound on
Pr[BAD | not Fork]; its revision 6 replaces it. Revision 14 made each of them also assume premise TD, or TV with CB,
on every execution (second part of revision 14, check 10 finding 3). Since revision 15 each reads in the Fork_P form
(second part of revision 15, internal check 11 finding 1): with no ledger premise it excludes Fork_P, and in the Fork
form it holds jointly with LP0 (Lemma FP). Theorem 2's conclusion without L5b, which uses Theorem 1, is therefore a
bound on an unauthorised consumption together with LP0 (section 6); its first conclusion uses no probability.

### 2.3 Adversary

The adversary breaks discrete logarithms, sees every broadcast at once (mempool), learns every release at its
time (it may be the signer's host), front-runs, orders and censors transactions without limit, mines with any
share of the hash rate, and creates any blocks and forks the ledger lets it create. It may choose fields of the
owner's transactions that a payee chooses (its own output scripts and amounts). Theorem 1 puts no limit on
censorship or reorganisation: chain behaviour enters only through the event Fork.

### 2.4 Authorised intents and the bad event

An **owner record keyed for (alpha, e)** is a commitment the owner computed whose member list contains
(kappa_{alpha,e}, sigma_alpha, e, op). For an owner coin op at address alpha, the pair (I, j) is **authorised**
if some owner record keyed for (alpha, e) contains op with intent I, and the owner released (alpha, e) at a
level >= j.

**BAD:** `C_inf` contains a transaction tx spending an owner coin op such that
(i) tx uses the hash path and (I(tx), j(tx)) is not authorised for op; or
(ii) (I(tx), j(tx)) is authorised for op but tx differs from tx_o(I(tx), j(tx)) outside the witness; or
(iii) tx spends op through a leaf under B without a valid owner signature, or through any tree other than the
owner's.

Here tx_o(I, j) is defined through the owner's stored template T_o(I) (1.4); BAD(ii) compares tx with the owner
transaction of the record that authorises (I, j).

**"Without a valid owner signature" (revision 13, external review round 12).** In BAD(iii) the phrase means **intent
authorization at acceptance**: tx spends op through a leaf under B, and at the time tx is first accepted by a
validator during the run (in a mempool or in a block; each transaction of `C_inf` is accepted at the latest when
honest validators judge its block, 2.2), the owner has not released a signature over tx's intent
I(tx) with a key of that leaf. Signatures released after that acceptance do not authorise tx. **Only the first
disjunct of BAD(iii), a spend through the committed fallback leaf** under B without a valid owner signature, **is
contained in Forge^acc** of `PROOF-E2-E2E.md` 4.7 for the F3 leaf (revision 14, external review round 13; revision 15,
external review round 14, restricts the sentence to this disjunct): tx's first acceptance is an acceptance at which its
intent is fresh for the leaf, which is what Forge^acc asks. The inclusion is strict: Forge^acc also counts
**mempool-only acceptances** and acceptances in blocks later disconnected, which never reach `C_inf`. Revision 13 said
BAD(iii) "is" Forge^acc; its toy (`proof_e2_r13.out` R3) put every accepted spend in the final chain, so it could not
see the difference (`proof_e2_r14.out` D5: inclusion on 37,448 of 37,448 event sequences; 10,268 sequences in
Forge^acc and not in BAD(iii), 992 of them with mempool acceptances only). **The second disjunct, a spend through a
tree other than the owner's, is not in Forge^acc** (no leaf under B is opened) and is charged to the **tree-opening
events**: Lemma M outside B_tree in the classical proof (4.3 step 1), events (d) and B_treeown (B_treeown+ under birth
binding) in the quantum proofs (`PROOF-E2-QROM.md` 5.3 step 1 and 9.5). Revision 14 wrote the inclusion for BAD(iii)
as a whole; 4.3 here and `PROOF-E2-E2E.md` 4.7 already split the two disjuncts this way, so no term changes
(`proof_e2_r15.out` F5). Adv_fb (Adv_fb^Q) denotes the probability of Forge^acc for the leaves under B, so it bounds
the probability of the first disjunct from above. It is a statement about **intents**, not about signature bytes: a spend whose intent the owner had already
signed for that leaf is not BAD(iii), even if its signature bytes differ from the owner's (re-randomised, re-encoded
or produced by the adversary). Theorem F proves freshness of an intent (no accepted spend with an intent the owner had
not signed); it does not prove that an already signed intent has no second valid signature (strong unforgeability),
and BAD(iii) does not need it, because the intent covers the whole transaction except the witnesses (1.4), so a
second signature over a signed intent moves the coin exactly as the owner signed (two owner templates sharing an
intent are the intent event B_I).

A third party's rebuild of the owner's transaction at a released lower level is tx_o(I, j') for an authorised
(I, j'): not BAD, as intended (it only lowers the fee).

## 3. Lemmas

All hidden values (chain values, epoch keys, address secrets) have n = 8 n_v bits.

### Lemma K (key schedule). Status: (a), (b), (c) proved.

(a) *Computable set.* After releases at indices (i_1, j_1), ..., let i_min be the least released epoch index
and q_max the largest released g-position. The values obtainable by hashing from the anchors and the releases are
f_i for i >= i_min and g_q for q <= q_max, so (alpha, i, j) is **computable** iff i >= i_min and
Lambda i + j + 1 <= q_max. Single-chain variant: iff Lambda i + j + 1 <= q_max. In both, (alpha, e) computable at
time t implies that some release of an epoch >= e happened at or before t.

(b) *Single-release isolation, two chains only (qualified in revision 12, external review round 11).* With two
chains, after one release (i_0, j_0) the computable set is {(i_0, j) : j <= j_0}: no other epoch. After two releases at
one address the epochs between them are computable; their safety comes from Lemma T (their windows are closed), not
from the key schedule. **In the single-chain variant there is no single-release isolation:** one release (i_0, j_0)
makes every (i, j) with Lambda i + j + 1 <= Lambda i_0 + j_0 + 1 computable, that is every earlier epoch at every level
and epoch i_0 at levels <= j_0 (K(a), single-chain clause). Single-chain safety therefore rests on **K(a)** (an epoch
is computable only after a release of that epoch or a later one) **and the closed window** (Lemma T: every epoch below
the released one has its spend window closed before the release, so a spend for it in a block created after the
release is Fork). Theorem 1's proof uses exactly these two facts for both variants (4.3, cases A2 and B2); it never uses
(b). Revision 11 and earlier stated (b) without the restriction to two chains.

(c) *Chain verification, given authenticated anchors (revision 3).* Suppose the salt sigma and the anchors (F, G)
the validator compares against are alpha's own. (In format O they are read from the literal S and the path node,
in format D from the reconstructed S' and the path node; section 4.3, step 1 shows they are alpha's outside the
tree event B_tree. A tree collision is a tree event, not a chain-hiding failure.) If (f', g') passes V5 for
(alpha, i, j), then f' = f_i and g' = g_{q(i,j)}, unless B_out or B_coll happened (section 4.2).

*Proof.* (a) and (b) are reachability in two one-directional chains, or in one for the single-chain clauses (checked
exhaustively in `proof_e2_lemmas.py` K1). (c) The validator's last f-step is an evaluation Step_f(y, sigma, L - 1) whose output is F = f_L. If
y != f_{L-1}, the point (y, sigma, L - 1) is either another owner's chain point at that tweak, whose output equals
f_L (B_coll: two owner chain values at one tweak are equal), or not an owner point, and then its answer equals an
owner chain value at its tweak (B_out). So y = f_{L-1}; by induction down to position i, f' = f_i. The g-walk is the
same from G = g_0 upward to position q(i, j). QED.

Revision 2 also stated classical hiding bounds here (E_K, E_k, E_pre, E_s), each by a marginal argument: "the hidden
value is uniform given the view". That argument is invalid once another event has happened (review item 4; example
in section 4.2). Revision 3 replaces them by the events of section 4.2, all bounded in one experiment.

**Assumption on secrets.** The proof takes the address secrets t_alpha as independent and uniform n-bit
strings. Deriving them from a wallet seed adds the wallet's own seed-guessing advantage (excluded here, W6; treated
end to end under W6' in `PROOF-E2-E2E.md`).
That term is multi-target over wallets when the derivation is untweaked (a seed guess can be tested against every
revealed leaf), about Q^2 N_W 2^-256 for N_W wallets in the quantum case. It is excluded from the theorems, and it
caps the n_v = 40 profile's address secrets at the seed's strength (section 9). (Revision 7, round-8 item 11: revision
6 said every hierarchical wallet has this term; that is too broad, since a common-function attack needs a candidate
testable against many targets and wallet-specific public tweaks change that. The seed analysis, including the 320-bit
recommendation, is in `PROOF-E2-E2E.md`.) The salt bound (4.2 item 1) also takes as given that different addresses
have distinct candidate root inputs (premise R there); its discharge for seed-derived wallets is proved in draft in
`PROOF-E2-E2E.md` (section 3.4, through Lemma W), and revision 9 states in 4.2 item 1 the independence that discharge
actually uses for the concrete fallback leaf.

**Premise DESC (one creation descriptor per derivation label; revision 9, reworded in revision 11, round 10).** **No
derivation label is reassigned to a different address or creation descriptor.** A derivation label
(`PROOF-E2-E2E.md` 2.3) names the secret values of one address: t_alpha and the leaf data of B_alpha. Once a label's
values have been used in a program, every program for which the owner registers, releases or signs with those values
is that same program: the same birth epoch e_0, the same pcode (hence the same epoch period P_alpha, Lambda and the
tier) and the same chain variant. **Recomputing** a label's values, as every restore does, is allowed; giving them a second
descriptor ("rebasing") or a second address is not. Revision 9 wrote "(ii) no derivation label is reused across a
recovery", which read literally forbids the recomputation a restore performs (round-10 reviewer, recovery item (c)).
In the model DESC is the statement that each address secret is created once, with one descriptor; the theorems assume
it.

*Where it must be discharged.* By the wallet's recovery procedure, in the **recovery theorem** of `PROOF-E2-E2E.md`
section 5, not here. Revision 5 of that note states and proves in draft **Theorem RC**: under its birth binding RC0,
RC1 (one birth per label), RC3 (a restored root never creates; recognition by recomputation) and RC4 (ambiguity fails
closed), RecoveredDesc = OriginallyIssuedDesc for every label the scan binds, except on an event Spoof. That note's
revision 6 (after external review round 11, which held the quantitative part) charged the exceptional events the proof stops on;
external review round 12 found revision 6's mass step wrong (after an issuance it treated the unissued slot values as
independent of the adversary, which fails on a pool collision) and specified a correction. **Its revision 7** makes
that correction (Lemma H projected on Gamma = Good' and not B_salt and not B_treeown+; the masses and the Spoof term
bounded through an unhalted issued-only reference run with two branch tables; the tree exception charged once outside
the hybrid; in its third part, the analysis cap TB charged), and with it Spoof's bound is about 2^-161 (I) / 2^-137
(II) at Q = 1 (the salt allowance: proof costs, not spoofing estimates) and ≈ 2^-30 / 2^-22 at Q = 2^128, max
log2(Pr/Q) -158.0 / -137.0 (criterion met). Revision 7 was checked once internally (`PROOF-E2-CHECK9.md`: no break,
every digit reproduced); its third part, and revision 7 as a whole by any external reviewer, by no one. Revision 5's
2^-222.54 / 2^-214.54 at Q = 1 is withdrawn as an unconditional bound. Its section 5.7 shows,
under A_dev and a network premise NV(W), that the recovery trace satisfies this note's premises, DESC included. Its
draft was checked once by an AI agent (`PROOF-E2-CHECK7B.md`: no break against nine programs built from public fields;
gaps in the masked set's definition, the restore scan's tree targets and the recovery window, closed in its final
pass). This note uses Theorem RC only as the discharge of DESC and does not re-prove it. Its scope is limited: a
restore recovers only coins of addresses still inside their delayed-path window (42.6 days from birth at Lambda = 1,
P = 6; 10.6 days at Lambda = 4, P = 6), since a restored wallet may not use the fallback. **Scope wording (revision 13,
external review round 12):** the spend window is a **necessary** age condition (for a coin outside it, judged from the current restore tip, the restore leaves no eligible epoch for this restore; external review round 13 replaced "frozen for good"),
not a sufficient one: liveness after a restore is open. The sweep rule RC8's half window applies only to coins that
met RC8's age invariant at the loss (funded address younger than L P_alpha / 2); a late deposit to an old address, or
a sweep that a reorganisation removed, can leave a coin that violates it (`PROOF-E2-E2E.md` 5.4). Revision 10 pointed to
revision 4's policy
(RC1 to RC6: descriptors in durable device storage, **the backup holds no descriptors**, a restore rebuilds them by
scanning and never creates, ambiguous labels freeze). The round-10 reviewer showed that this does **not** discharge DESC: anyone can build,
from an address's public B and G, the program of the same secret chain with another eligible birth epoch. Single
chain, Lambda = 1, P = 6, M_T = 3: the original device issues A with e_0 = 100, unfunded; the attacker funds A' with
e_0' = 90; the original device is lost; the restored device scans, sees only A', adopts it, registers a spend of A' in
epoch 101 and releases g_12 (12 = 101 - 90 + 1) at height 614; the payer funds A at 615; the attacker registers a theft
intent for A in epoch 102 at 616 and spends at 621, since epoch 102 of A needs g_3, computed from g_12. No clone,
rollback, one-time-signature reuse, fork or hash event is involved, and a later detection of the second birth cannot
take back released values. The reviewer's repair: the recovered descriptor must be authenticated as equal to the
originally issued one (for example a trusted descriptor record made before the loss), and the restore fails closed
when that is not available; otherwise the claim "a root-only backup plus a scan restores delayed-path spending" is
withdrawn. This note makes no recovery claim. That a lost or cloned device does not act again is a device assumption
there, A_dev, not a rule (and RC2's disjoint label ranges do not give A_dev's one active device per root, round 10).

*Why it is needed (the round-9 reviewer's attack).* Single chain: an old address with (t, B, sigma, G) has released
some epoch, so g_1 is public (every g_q with q <= the released position is). A restored wallet that reuses the same
labels rebuilds t, B, sigma and G, but picks a new e_0'. The new program differs (its leaf holds le24(e_0')), yet the
key of its first epoch, kappa_new = SH("SE2/key", sigma || le24(e_0') || g_1, n_v), is computable from public data: an
attacker registers its own intent while that epoch is open and then spends normally through V1 to V8. (With two
chains the same happens through an exposed f_i and g_{q(i,0)}.) In the model this is two addresses with
t_alpha = t_beta, which the bounds count as B_coll; for such a wallet that event has probability one, so the bound
says nothing. It is not a counterexample to the theorems, whose hypothesis (independent t_alpha, one creation each)
it violates, but the specification must forbid it. `proof_e2_r9.out` N7 runs the attack with real hashes.

**Birth binding (revision 11, round 10: what changes in the theorems' experiments).** Two designs are treated.
**Design A** (secret chain values and salt both birth-bound): derive t_alpha **and** the leaf data of B_alpha (hence
sigma_alpha, F, G and every chain value) under a label that includes the **birth descriptor** d = (e_0, pcode, chain
variant), pcode holding P, Lambda and the tier. **Design B** (the one `PROOF-E2-E2E.md` revision 5 adopts, its rule
RC0, written while this revision was being made): only t_alpha is birth-bound; the fallback subtree, hence the salt,
stays per index, and each wallet fixes at setup a birth space of N_beta <= 2^20 x 44 = 2^25.46 births per label. Most
of what follows is stated for design A; design B is treated at the end. Call a **creation slot** a pair (wallet index, occurrence): the k-th distinct descriptor that a
wallet creates under one index is its k-th occurrence (a rebase is a new occurrence). Size of the descriptor space: 11
allowed (P, tier) pairs, 22 pcodes, 4 shapes (Lambda, variant) and 2^24 birth epochs, so 2^29.459 descriptors per
index (`proof_e2_r11.out` B1). Three conditions:

- **BB1 (independent labels).** Values derived under distinct labels are independent, uniform and independent of the
  oracle. This is the assumption on secrets above, over the larger label set. End to end it is what Lemma W of
  `PROOF-E2-E2E.md` gives: its ideal experiment draws one independent value per (wallet, domain, label), and its
  guessing term counts wallets, not labels (our reading of its 3.1, to be confirmed by that note's author).
- **BB2 (no grinding over descriptors).** Whether a slot is created, and with which descriptor, is decided without
  reading any value derived under that slot's labels: at creation the wallet derives the values of one descriptor,
  after choosing it. This is W10 for the new choice. A restore scan that derives many descriptors' values only to
  compare their programs with programs already on chain does not create anything; it satisfies BB2 outside the event
  that a chain program equals the program of a descriptor the original device never created (the event Spoof of
  `PROOF-E2-E2E.md` revision 5, Theorem RC), because outside it the comparison returns the descriptor already
  created; Spoof is then charged additively, or inside the pre-sampled re-count (design B below). A wallet that derives several descriptors and keeps one by their bits breaks it (`proof_e2_r11.out` B3:
  7/8 instead of 1/2 on a toy). It is the same phenomenon as the round-10 reviewer's counterexample to F3's Lemma F-L
  under a broad W9 (keep the first of two candidates whose first chain value starts with bit 0: hit probability
  3/(2N) instead of 1/N), reproduced in B3.
- **BB-W9 (no duplicate-salt rejection across slots).** W9 without its rejection of a candidate whose salt repeats an
  earlier address's salt: a slot accepts the first candidate that passes its self-test. Under birth binding a wallet
  can compare only with the slots it has created, which makes a slot's accepted salt depend on adaptive creation
  decisions (`proof_e2_r11.out` B4), and the coupling below does not cover that. The salt bound does not need the
  rejection: with independent uniform salts, three equal salts have probability at most C(N_A, 3) 2^-256
  < N_A^3 2^-257, the displayed term (4.2 item 1; B4). A restored device cannot know the salts of slots created before
  the loss in any case.

N_A is then the sum over wallets of setup caps on **creation slots**, rebases included; N_T' and N_I count as before.

- *SP: unchanged.* Every address, descriptor included, is fixed before the first call, and the derivation is not
  modelled; by BB1 each slot is one address with independent values. A rebase under birth binding is a new slot, which
  SP counts at setup like any other address. Every term and every figure is unchanged.
- *Classical Theorem 1: unchanged,* with N_A the number of slots. Its proof already covers values fixed at creation
  (4.1: a value fixed after a call is fresh when fixed). Birth binding enters only the salt law of 4.2 item 1, where
  the accepted salt now depends on the descriptor chosen at creation; Lemma BCP below gives it the law of a salt fixed
  at setup.
- *AC (Theorem 1-Q' of `PROOF-E2-QROM.md`, section 9.7 there).* AC fixes t_alpha and B_alpha at setup and chooses e_0,
  P and the tier at creation; under birth binding t_alpha and B_alpha exist only once d is chosen.

**Lemma BCP (coupling). Status: proved in draft (exact toy B2); new in revision 11, unchecked.** Assume BB1, BB2 and
BB-W9, with Lambda and the chain variant fixed per wallet index at setup (AC already fixes Lambda at setup). Compare the
birth-bound experiment with the AC experiment in which each slot's candidate values are drawn at setup and given, at
creation, to whatever descriptor the slot is created with. The two have the same joint law of the oracle, the
transcript (the adversary's registers included), the owner's choices and the values used. *Proof.* By BB1, a slot's
label values are independent of the oracle, the adversary's coins, the owner's random bits and every other slot's
values. Before the slot's creation nothing is computed from them (BB2: the owner derives them only after choosing d),
so the whole state of the experiment up to the creation, and with it d, is a function of quantities independent of
them. Hence (d, the values under d) has the law of (d, u) with u drawn at setup independently of everything else, and
by BB-W9 the accepted candidate is a function of u alone. Apply this slot by slot in creation order. The AC adversary
also receives every B_alpha at time 0; a birth-bound adversary is an AC adversary that ignores it. QED.
(`proof_e2_r11.out` B2: one index, three descriptors, a first creation and a rebase chosen after a public function of
the first tuple is shown; for all 1,296 policy pairs the two laws are equal.)

So **Theorem 1-Q' applies as printed**: its candidate set (every e' < 2^24 and i < L), the factor L in eps_S', Lemma D
with D1 to D5, J <= N_A 2^24 L + N_A K and every count are unchanged, with N_A the number of slots, and **every
displayed figure is unchanged** (`proof_e2_r11.out` B5 recomputes the six D40 rows at n_v = 40: crossovers 2^140.4993 /
2^136.5000 SP, 2^140.4980 / 2^136.4999 AC two chains, 2^140.2646 / 2^136.2652 AC one chain; -24.529242 / -16.530315 at
Q = 2^128 for AC one chain; criterion met).

*Lambda or the variant chosen at creation: corrected counts.* Draw at setup one candidate tuple per slot and per shape
(sh = 2 shapes for Lambda alone, sh = 4 with the variant) and give the chosen shape's tuple at creation; Lemma BCP's
proof is unchanged. The coupled experiment is AC with sh N_A potential addresses, at most one of each group of sh
created, so N_A, N_T' and J are multiplied by sh (one-chain eps_S' for a mixed population). Because the shapes' tuples
are independent, the obstacle of `PROOF-E2-QROM.md` 9.6 (the two Lambda choices sharing one g-chain top) does not arise.
Status: proved in draft, as a corollary of Lemma BCP and Theorem 1-Q'; unchecked. Corrected figures, D40, n_v = 40
(`proof_e2_r11.out` B6, where sh is written s; crossover of the displayed bound; bound at Q = 2^128; max over
1 <= Q <= 2^128 of log2 B(Q)/Q):

| AC row | sh = 2, budget I | sh = 2, budget II | sh = 4, budget I | sh = 4, budget II |
|---|---|---|---|---|
| two chains | 2^139.9987; 2^-23.9974; -151.997 | 2^135.9999; 2^-15.9999; -134.000 | 2^139.4991; 2^-22.9983; -150.998 | 2^135.5000; 2^-14.9999; -131.000 |
| one chain | 2^139.7649; 2^-23.5298; -151.530 | 2^135.7652; 2^-15.5303; -134.000 | 2^139.2650; 2^-22.5300; -150.530 | 2^135.2652; 2^-14.5303; -131.000 |

The per-query criterion is met in every cell, also after composition with Lemma W (B6). At budget II the salt
constant (sh N_A)^3 2^-257 becomes the largest term at small Q: 2^-134 (sh = 2) and 2^-131 (sh = 4), below 2^-128 but
with less margin than revision 10's 2^-137.

*Why not pre-sample every descriptor.* Pre-sampling a tuple per full descriptor at setup, as AC does for candidate keys,
would put 2^29.459 potential addresses behind each index; the salt constant alone would be 2^-72.6 (budget I) and
2^-48.6 (budget II), failing the criterion at Q = 1 (`proof_e2_r11.out` B7). The coupling avoids that: only the
descriptor actually chosen ever receives values.

*Design B (`PROOF-E2-E2E.md` revision 5, RC0: only t_alpha birth-bound, salt per index).* Here B_alpha and sigma_alpha
are setup values of the index, as AC already has them, and BB-W9 is not needed (W9 runs at setup as before). Three
cases (`proof_e2_r11.out` B8):

- *Lambda and the variant fixed per label at setup, and no restore scan.* Lemma BCP's proof applies to t_alpha alone:
  with c the largest number of births a wallet ever creates under one index (fixed at setup), the c slots of an index
  share its salt and subtree, so in Theorem 1-Q' the per-tweak count m becomes m c (in eps_S', r_max and term (b)), J is
  multiplied by c, N_T' grows by the 2 (c - 1) N_A extra leaf and root evaluations, and B_salt stays a count over
  indices. With **c = 1** (one birth per label, RC1 of that note) **nothing moves**: Theorem 1-Q' as printed,
  -24.529242 (I) / -16.530315 (II) at Q = 2^128 for AC one chain. For c = 2 and c = 4, which RC1 forbids, one chain,
  2^-24.218501 / 2^-16.219409 and 2^-23.779484 / 2^-15.780190 at Q = 2^128 (budgets I / II), max log2 B(Q)/Q
  -152.219 / -137.000 and -151.779 / -137.000: met.
- *The same with a restore scan.* The scan reads the values of births never created. It changes nothing until the
  event Spoof of `PROOF-E2-E2E.md` Theorem RC (an on-chain program equal to the program of a birth the original device
  never created): before Spoof its output is the set of issued programs, which a run without the scan can supply. So
  the coupling gives Theorem 1-Q' as printed **plus Pr[Spoof]**, charged additively (identical until Spoof):
  2^-24.497071 (I) / 2^-16.498120 (II) at Q = 2^128, composed with Lemma W 2^-23.947031 / 2^-15.947898, met; that
  note's 5.6 gives the same figures for this route. Charging Spoof *inside* eps_G' with the coupling, which revision
  11 first wrote, is **withdrawn**: before a label's creation a leaf input naming a birth can match the slot's anchor or
  the separately drawn anchor of that birth, so the leaf mass is 2 N_A 2^-n, not N_A 2^-n (the correction is that
  note's author's).
- *Lambda and the variant inside the birth, as RC0 is written* (every valid pcode, 22 values, and both variants in the
  birth space, so both are chosen at creation). Here the coupling does not reach AC's setup at all: AC programs the
  chain values from (t_alpha, sigma_alpha, Lambda_alpha) at setup, and one slot value whose Lambda is chosen later is
  the case `PROOF-E2-QROM.md` 9.6 leaves uncovered.

What covers every case, restores and Lambda inside the birth included, is the **pre-sampled re-count**, which
`PROOF-E2-E2E.md` 5.6 adopts as its **Lemma BB**: every pair (label, birth) of the setup birth space is a potential AC
address with its own independent t, its own Lambda and its own e_0, fixed at setup (exact under BB1: the values under
distinct labels are independent), sharing the label's salt and subtree; at most one pair per label is created (RC1),
by a choice that reads no hidden value (W10, BB2). `PROOF-E2-QROM.md` 9.7 checks its counts item by item: J <=
N_A N_beta (L + K), chain targets per tweak m N_beta in term (b), eps_S' = max(64 m L N_PV, N_A, m N_beta) 2^-n with
N_PV = 44, still N_A 2^-n (one chain), and Spoof as N_X N_A N_beta 2^-n inside eps_G'. Figures (B8): **2^-24.527598
(I) / 2^-16.530308 (II)** at Q = 2^128, 2^-161 / 2^-137 at Q = 1, crossovers 2^140.2638 / 2^136.2652, max
log2 B(Q)/Q -152.528 / -137.000: **met**; composed with Lemma W (v1, s = k_in = 320, delta_R) **2^-23.972237 /
2^-15.974472**, the figures of that note's 5.6 and V5 (Theorem F at Q + V_F moves no printed digit there). Status:
proved in draft as a re-count; unchecked. On this the two notes agree. It is the figure to quote for RC0; it is
0.0016 bit (I) above the printed one.

*What birth binding does to the two recovery attacks.* A rebase becomes a new slot with independent values. The
round-9 attack (kappa_new from an old public g_1) and the round-10 example (an attacker-built program with an earlier
birth epoch, built from public B and G) both need one label's values under a second descriptor, which no honest
derivation produces under birth binding (`proof_e2_r9.out` N7, its birth-epoch control). DESC then reduces to: the
owner registers, releases and signs only for programs it re-derives exactly under one of its labels. That a recovery
scan enforces this, except on Spoof, is Theorem RC of `PROOF-E2-E2E.md` (5.5; scan cost in its 5.4, about 49 s per
label-year at 10^6 Keccak-f per second); proved in draft there, not here.

### Lemma T (timing). Status: proved.

Let rho release (alpha, e_2, j_2) at tau under W2, with view tip t >= (e_2 + 1) P + M_T - 1. For every e <= e_2:
(i) every height of epoch e is <= (e_2 + 1) P - 1 <= t - M_T;
(ii) if e < e_2, every height at which V4 allows a spend for a record of epoch e is <= (e + 2) P - 1
     <= (e_2 + 1) P - 1.
Hence by F1, a block of `C_inf` at any such height created after tau implies Fork(rho).

*Proof.* (i) h <= (e + 1) P - 1 <= (e_2 + 1) P - 1. (ii) V4 forces floor(s / P) = e + 1 <= e_2. QED.
(`proof_e2_lemmas.py` T: 39,468 cases, no exception; with a two-epoch window it fails. The check restates the
inequality; it is arithmetic, not independent evidence.)

This is the only place D = 1 is used, and it is what makes the theorem hold with several releases at one
address (re-registration after a withheld attempt, or reuse). It needs V4 evaluated at the inclusion height on each
branch, with no extension after a reorganisation (1.8, R1 and R4; revision 12).

### Lemma C (record targets). Status: proved in draft (rewritten in revision 9).

For an owner key of (alpha, e), let **rho_g(alpha, e)** be the earliest release at alpha of an epoch e_2 >= e,
at time tau_g. By Lemma K(a), (alpha, e) is not computable before tau_g. For a member field of an Hc input X that
equals (kappa_{alpha,e}, sigma_alpha, e), its **target set** (revision 9, round 9) is

    T*_field = { the commitment with ordinal o in body*(h) : h a height of epoch e (of P_alpha), 0 <= o < 6,553 },

where body*(h) is the creation body of the header that V(tau_g) holds at height h (2.2; nothing for a placeholder).
It has at most N_e = P_alpha * 6,553 <= 943,632 < 2^19.85 elements: at most P_alpha heights, at most 6,553 ordinals
each, whatever the bodies contain, valid or not. **T*(X)** is the union over X's fields that equal an owner key.
Outside B_coll a field equals at most one owner key, so |T*(X)| <= 64 N_e; on a B_coll branch a field can equal the
equal keys of the m addresses sharing its salt, and only |T*(X)| <= 64 m N_e holds (revision 6, check-4 finding 9 (c);
4.2 item 6 bounds B_rec on unflagged runs only, which is all the proof uses). **Under premise TD (2.2, revision 14),
T*(X) is fixed once every owner key in X is exposed**: every tau_g of those fields is then in the past, the headers of
V(tau_g) were accepted before tau_g, and each creation body is the body of a valid block published before tau_g (or
nothing), **established** by the transcript before tau_g as TD(rho_g) requires (a positive verdict on it and negative
verdicts on every earlier candidate, on the established prefix). It is then a function of the public classical
transcript up to the last of those tau_g (revision 10: "published"; revision 11: "valid", the validators' verdicts
being part of that transcript, 2.2; revision 14: this is where the measurability premise TD is used, and it does not
follow from TV or AVT, external review round 13, `proof_e2_r14.out` D1 to D3), and in particular it does not depend on the oracle's answer at X if X has
not been evaluated by then (an evaluation of X by a validator while a key in X is hidden is B_pre, 4.2 item 4). The probability bound is the event B_rec of section 4.2. (`proof_e2_lemmas.py` C measures the
one-member search rate; `proof_e2_r9.out` N1 recounts the bound, N2 runs the case split of 4.3 step 6 on a toy
ledger.)

**What changed (revision 9).** Revision 8 defined the target set as "the commitments in the blocks of V(tau_g) at
heights of epoch e" and, in 4.3 step 6, used the record R that the checked view holds at h_r. The signer checks headers
and its own record's inclusion, not every record, so that reading quietly assumed the view's record contents were
known and correct. The round-9 reviewer gave the route used here: define the targets from the actual immutable bodies
of the authenticated headers at the release, which are fixed before it whether or not anyone checked them. The count is
the same, so no bound moves. The **requirement** this adds is explicit: at every release rho_g that the proof uses,
every header of V(tau_g) at a height of the epoch is paired with the body of a valid block published before tau_g (this
is premise AV of 2.2 at those heights; revision 11); a header with no such body, or a final-chain body different from
it, is Fork(rho_g) by 2.2. (Lemma IA of `PROOF-E2-E2E.md`
revision 2 was the sketch of this; its "only freezes" is intent safety, see 4.3.)

**What the proofs use since revision 15 (external review round 14).** The theorems now read the frozen targets
**T_P(X)** of 2.2 (the commitments below ordinal 6,553 in the release-frozen bodies P_{rho_g}(h), stored at each
tau_g and united at the opening), not T*(X). T_P(X) is a function of the header views and of the classical transcript
strictly before the last tau_g of X's fields on every run of every game, with no premise, and |T_P(X)| <= 64 N_e
outside B_coll (64 m N_e on B_coll) on every transcript, because the truncation is part of its definition. On real
traces in LP0 (Lemma FP of 2.2), T_P(X) = T*(X). The statement above about T*(X) under TD stays true; the theorems no
longer use it.

### Lemma M (tree binding) and Lemma I (intent uniqueness). Status: proved (deterministic, outside the events).

M: Outside B_tree (section 4.2), every opening that a validator accepts for an owner program is an opening of the
owner's tree: a hash-path spend uses S_alpha and B (hence alpha's salt and anchors), and any other spend uses a leaf
under B through its true path. *Proof:* walk from the program down; at each node, the validator's evaluation has
output equal to an owner node value, so its input is the owner's input at that node, or the two form a pair of
distinct inputs with one owner output (B_tree). The tree-hash family includes the leaf and branch hashes, so a leaf
hash equal to an owner branch value is also B_tree. QED. **This term is inherited from the output type**: every
256-bit script-committed output (P2TR, P2WSH, P2MR) has it, since its nodes carry no per-output tweak.

I: Outside B_I, each intent value the owner computed has exactly one template among all evaluated templates, so
tx_o(I, j) (1.4) is well defined and a transaction whose level-j template hashes to an owner intent I is
tx_o(I, j).

### Lemma Ret (retention is harmless). Status: proved.

(a) Removing valid spends cannot create a BAD spend: BAD asks for a valid spend in `C_inf`, and no step of
Theorem 1 uses the existence of a valid spend. (b) V4 already forces s - h_r <= 2P - 1 <= 287 for P <= 144, so
the retention rule never removes a spend the epoch rule allows (no liveness cost). (c) If a future table made
P > 144, an authorisation older than 288 blocks would die and the owner would register again in a later epoch,
whose key no earlier release reveals (Lemma K): a freeze, covered by Theorem 2. (d) Nodes need record bytes of
the last 288 blocks only. (`proof_e2_lemmas.py` RET, `proof_e2_bounds.py` 1.)

## 4. Theorem 1 (intent safety, classical random oracle model)

**Theorem 1. Status: proved in draft** (revision 15 states it for the internal event Fork_P, 2.2; that restatement
is unchecked). The proof was rewritten in revision 5 (section 4.1) after the round-7 review
showed revision 4's sampling fact (Fact G) false as stated; `PROOF-E2-CHECK4.md` (an AI agent) checked revision 5 and
found no break but three definitional holes and one inconsistent assumption, fixed in revision 6; the round-8 review
of revision 6 found the salt count used outside the stop set, fixed in revision 7 by a causal salt stop (4.1, 4.2;
unchecked). For
every adversary of section 2.3 and an owner following Pi (W0 to W10), in format O, D32 or D40, both value profiles
and both chain variants, addresses created before or after the adversary starts,

    Pr[BAD and not Fork_P] <= eps_cl + Adv_fb,   hence   Pr[BAD and not Fork and LP] <= eps_cl + Adv_fb,

    eps_cl = m (q_s + 2 q_F + q_k + 64 q_c) 2^-n + 64 q_c N_e 2^-320
             + q_T N_T' 2^-b + N_T'^2 2^-(b+1) + (q_I + N_I)^2 2^-513
             + N_A^3 2^-257 + (N_A K)^2 2^-(n+1),

with Fork_P the internal fork event of the release-frozen P views and LP the ledger premise set of 2.2 (revision 15,
external review round 14; the second inequality is the first with Lemma FP); where m = 2; q_s, q_F, q_k, q_c, q_T, q_I count non-owner evaluations (adversary, relays, validators) of the
chain tops, the chain steps (f and g together), the key map, the record map, the tree hashes and the intent map;
N_A is the number of owner addresses (for the salt term: the sum of the per-wallet address caps fixed at setup, W9),
N_T' the number of owner tree-hash evaluations including discarded
generation candidates, N_I the number of owner intent evaluations; K = 2L + Lambda L + 3 <= 3,072 bounds the owner's
hidden values per address; b is the tree width (256 in formats O and D32, 320 in D40); Adv_fb is the forgery
advantage against the post-quantum leaves under B. No condition on censorship. Excluded: Fork_P, for every release
(2.2, revision 15; on real traces in LP it is Fork, Lemma FP). Out of scope: trees with a classical leaf (W7), seed guessing (W6; end to end, W6'), address secrets paired with a
second creation descriptor (premise DESC, section 3: no rebasing after a restore), wallets that do not follow
the salt policy W9 (for them the salt term must be taken over candidates, 4.2 item 1), wallets whose choices read
hidden values (W10). **No ledger premise is assumed for the first inequality** (revision 15). The second holds on the
event LP: at every release and height, premise TD's condition, or TV with local CB (Lemma FP uses only these), together
with AV. When LP holds on every execution it is revision 14's statement, which assumed **premise TD at every release**
(2.2, revision 14), or in its place **TV with CB** (2.2, second part of revision 14). Assumed here:
premise R of 4.2 item 1 (pairwise distinct candidate root inputs, chosen on the
owner side); for seed-derived wallets with the F3 fallback leaf its discharge is proved in draft in `PROOF-E2-E2E.md`
3.4, through the root-domain independence stated in 4.2 item 1 (revision 9).

**Per address (revision 4; leading statement in the Fork_P form since revision 16, external review round 15).** The
proof (4.3) uses only the releases rho_2 (case A2) and rho_g (case B2), both at the spent coin's address. So for every
owner address alpha, **Pr[BAD at a coin of alpha and not Fork_P,alpha] <= eps_cl + Adv_fb**, with no ledger premise.
More precisely, and this is the form Theorem 2 uses (revision 5): the union over all addresses alpha of the events
"BAD at a coin of alpha and not Fork_P,alpha" is contained in the union of the events of 4.2 and a forgery, which are
events of the one experiment; so its probability is at most eps_cl + Adv_fb, with no factor for the number of
addresses. On real traces in LP0, Fork_P,alpha = Fork_alpha (Lemma FP), so the same holds for the union of the events
"BAD at a coin of alpha and not Fork_alpha and LP0"; without LP0 the Fork_alpha form is not bounded (2.2, "The
conditional form"). (Revisions 4 to 15 led with "not Fork_alpha"; revision 15 added the Fork_P,alpha form only in a
closing parenthesis, and on LP where LP0 suffices.)

**Addresses created at any time.** The owner may create an address (fix e_0 and pcode, compute its chains, keys and
tree) after the adversary has started. Section 4.1 handles this through its programming-overlap rule: an owner point
that comes into existence where a non-owner party evaluated earlier raises B_hit at that moment, and the run stops
there. The bound is the same as for addresses fixed in advance. (Revision 5 multiplied the single-chain key term by L
here; under W10 that factor is not needed, 4.2 item 3.)

### 4.1 One experiment, stopped at the first flag (rewritten in revision 5)

**Why revision 4's argument is withdrawn (round-7 review, items 4 and 5).** Revision 4 used a lazy experiment G' with
two changes to the real one: (1) a non-owner evaluation at an owner point unexposed at that time was answered from a
separate table; (2) every owner evaluation got a fresh value, even a repeat. Its **Fact G** said that the hidden
components are independent of the whole transcript at every time. The reviewer's two-query counterexample shows this
is false:

- The adversary evaluates Hc at a well-formed record input X_z, with its own guess z in a member key field and every
  other field equal to those of a record the owner will make (outpoint, salt, epoch, intent).
- The owner then creates its record X_K, with key K hidden.
- The adversary evaluates X_z again.

In G' the first call is answered from the true table (X_z is not an owner point yet). The second is answered from the
separate table if z = K (X_z is now an unexposed owner point) and from the true table otherwise. The two answers
differ with probability 2^-n (1 - 2^-320), and only if z = K, so a difference reveals the hidden key. The run lies
inside revision 4's B_hit (its definition included calls at points that become owner points later), so no
probability was missing from eps_cl; but the sampling fact every bound relied on was false, and the proof did not
say what happens to the experiment after such a call. The reviewer also observed (item 5) that change (2) gives two
identical owner evaluations two different values, which the real experiment never does and which no flag covers.
`proof_e2_r5.out` F1 and F3 reproduce both on exhaustive toys (F1: Pr[K = z | the answers differ] = 1; F3: a repeated
owner evaluation differs from the real experiment in 12 of 16 assignments, with no flag raised). **Fact G and both
changes are withdrawn.** The replacement below never masks an earlier call because its point will later become an
owner point (that would need a causal construction, as the reviewer notes); it answers that call honestly and charges
it when the owner point comes into existence.

**Owner labels and owner points.** Each owner value has a **label**, and each label a **point** (its oracle input):

| Label | Value | Point |
|---|---|---|
| (ftop, alpha), (gtop, alpha) | f_0, g_N | (t_alpha \|\| sigma_alpha) under the "SE2/ftop" or "SE2/gtop" oracle |
| (f, alpha, i), i < L | f_{i+1} | (f_i, sigma_alpha, i) under Step_f |
| (g, alpha, q), 1 <= q <= N | g_{q-1} | (g_q, sigma_alpha, q) under Step_g |
| (key, alpha, i), i < L | kappa_{alpha,i} | (sigma_alpha \|\| le24(e_0 + i) \|\| f_i \|\| g_{q(i,0)}) under Hk |
| (rec, d) | the commitment c_d | the record input X_d under Hc, for the owner record with description d = ((alpha_k, e_k, op_k) for k = 1..n, I) |

t_alpha is an owner value without a label (assumption on secrets). A label's point **exists** from the time every
value in it is fixed: top points at setup; chain points when the owner computes the chains (at the latest at the
address's creation, and before any release at it); key points at creation (when e_0 is fixed); record points when the owner forms
the record. At time tau a component of a point is **hidden** if it is t_alpha, a chain value not computable at tau
(Lemma K(a); F and G are public from creation), or a key whose pair (alpha, i) is not computable at tau; otherwise it is
**exposed**. An existing owner point with a hidden component is **unexposed**. By W1 every owner point is unexposed
when it comes into existence (chains and keys exist before any release at the address, and records are keyed only
above the released counter). Tree and intent inputs have no hidden component and are not owner points.

**The real experiment, with an explicit coupling.** Every oracle is a table filled lazily: a point gets its value the
first time anyone, owner or not, evaluates it. Fix two independent tables of uniform values: V, indexed by labels, and
H, indexed by oracle inputs. The value given to a point x at its first evaluation is V(l) if x is at that time the
point of an existing owner label l, and H(x) otherwise. **Tie rule (revision 6, check-4 finding 9 (a)):** if x is
at that time the point of two or more existing labels (aliasing, possible only on a B_coll branch), l is the first of
them in a fixed public order of label names (address index, then the label types in the order of the table above,
then position), the order `PROOF-E2-QROM.md` uses for coordinates. Each fresh value is an entry not used before,
chosen by the history, so the real experiment's law is unchanged.

**The detached experiment G_det.** Same tables H and V, same coins for every party.

- **Owner evaluations.** The owner's evaluation under label l returns V(l). A repeat under the same label returns the
  same value (**repetition is memoised**).
- **Non-owner evaluations** (adversary, relays, validators) at x: V(l) if x is the point of an existing owner label l
  that is exposed at that time; H(x) otherwise, that is at a point that is not an owner point, at an unexposed owner
  point, and at a point that is not an owner point yet. If x is the point of several existing exposed labels, l is the
  first of them in the same public order. If x is the point of an exposed and of an unexposed label (possible only on
  a B_coll branch), the answer is still V(l) for that exposed l, so the answer never depends on whether x is also an
  unexposed point (this is what keeps Fact D true on every branch; the call raises the current B_hit, so the run is
  stopped there anyway).
- **Tree and intent oracles:** H for everyone, the owner included.

G_det is defined on every branch: it never stops, and it never reads a hidden value to answer anyone.

**Flags and the programming-overlap rule.**

- **B_hit, current:** a non-owner evaluation at the point of an existing owner label that is unexposed at that time.
- **B_hit, overlap:** an owner label's point comes into existence at a point that some non-owner party evaluated
  earlier. The earlier call is **charged at the moment the owner point comes into existence** (for the reviewer's
  example: when the owner creates its record X_K), not at the time of the call.
- **B_coll:** two of the owner's values of type t, chain value or key (over all addresses, at most K per address) are
  equal; raised when the second of them is fixed.
- **B_pre** (4.2 item 4; revision 6, check-4 finding 9 (b), raising times stated): for a field of a non-owner Hc call
  that equals a key **hidden** at the time of the call, raised at the call; for a field that equals a key **not yet
  fixed** at the time of the call, raised at the moment that key is fixed (its key point comes into existence), the
  same convention as the overlap part of B_hit. Both times are decided by the common history.
- **B_salt** (revision 7, round-8 item 3; a **causal salt stop**): raised at the moment the owner accepts, under W9,
  an address whose salt equals the salts of two addresses it accepted earlier; T_salt is that time (infinite if it
  never happens). Salts are tree-oracle outputs, from the one table H that both experiments share, and acceptances
  are owner choices, so T_salt is decided by the common history. An address is accepted before any of its chain
  values or keys is fixed, so no owner point of the third address exists before T_salt.

Let T_stop be the first time a flag is raised.

**Coupling claim.** Before T_stop, every evaluation by every party gets the same answer in the real experiment and in
G_det; so the transcripts, the chain, the owner's choices and the owner's values coincide, and whether T_stop has
occurred by time tau is decided by the common history. *Proof,* by cases on an evaluation at x before T_stop.

- The owner, under label l. If x has never been evaluated, both give V(l). If the owner evaluated it before under l,
  both give the memoised V(l). If the owner evaluated it before under a label l' != l, then l and l' have the same
  point (**aliasing**); this implies B_coll (next paragraph), already raised when the values making the two points
  were fixed, a contradiction. If only non-owner parties evaluated x before, the overlap flag was raised when x became
  an owner point, a contradiction.
- A non-owner party. If x is the point of an existing exposed owner label l: the first evaluation of x came after x
  existed (otherwise overlap), so the real table holds V(l), as G_det answers. If x is the point of an existing
  unexposed owner label, this evaluation raises the current B_hit (at T_stop itself the answers may differ). Otherwise
  x is not an owner point now: both answer H(x) (a later change of status raises the overlap flag then).
Before T_stop no point belongs to two labels (that is aliasing, inside B_coll), so the tie rules never act on an
unflagged prefix; they only make both experiments defined on every branch. QED.

**Repetition and aliasing (round-7 item 5).** Repetition is one label evaluated twice: the real experiment returns the
stored value and G_det the memoised one, so no flag is needed. Aliasing is two distinct labels with one point: the
real experiment gives them one value, G_det two independent ones, so it must be a flag. It is inside B_coll: points of
different oracles or tweaks differ, so aliasing needs one oracle and one tweak. Two top points (t_alpha || sigma) and
(t_beta || sigma) are equal only if t_alpha = t_beta; two chain points at one tweak only if two chain values are equal;
two key points only if two f values (two chains) or two g values (single chain) are equal, the epoch field being
the same; two record inputs X_d, X_d' with d != d' only if some member field has the same (kappa, sigma, e, op) for
two different addresses, that is two equal keys, since op and I are in the input. Each is an equality of two owner
values, which is B_coll. (`proof_e2_r5.out` F3.)

**Stopping and the fundamental lemma.** Let Flag = B_hit or B_coll or B_pre or B_salt (B_pre, defined in 4.2 item 4,
contains the Hc part of B_hit, and like the others it is decided by the common history; adding it to the stop set lets
the case analysis assume that the first evaluation of every record input came after its owner keys were exposed;
B_salt is in the stop set since revision 7, so that items 3 to 5 of 4.2 may count m = 2 addresses per tweak on the
prefix before it). The real
experiment is **stopped** at T_stop: a run in which a flag is raised counts as a failure, whatever happens after, and
nothing is concluded about it. By the coupling claim and the fundamental lemma of game playing (Bellare and Rogaway
2006), for every event X,

    Pr_real[X] <= Pr_det[X and not Flag] + Pr_det[Flag],

and the events of 4.2 that are not flags have the same probability on unflagged runs in both experiments. Revision 4
used a stopping of this kind without defining it (round-7 item 4). (Revision 5 called this "the classical form of the
stopping used in `PROOF-E2-QROM.md` section 8"; that sentence of the quantum file had been deleted, and the quantum
proof uses its own coupling on the event Good, Lemma A there, not this stopped experiment.)

**Fact D (detachment). Status: proved (revision 5).** In G_det, at every time tau and on every branch (with or without
an earlier flag), the non-owner view up to tau (every answer given to a non-owner party, the chain, every published
value, every release) is a function of H, of the V entries of labels exposed at tau, of the commitments V(rec, d) the
owner has published, and of the parties' coins. Hence every owner value hidden at tau, or not yet fixed, is uniform
and independent of that view, and of any point a non-owner party chooses at tau.

*Proof.* A non-owner answer is H(x), except at an exposed owner point, where it is a value that is itself exposed:
an exposed chain point (f_i, sigma, i) returns f_{i+1}, computable from f_i; an exposed point (g_q, sigma, q) returns
g_{q-1}; an exposed key point returns its key, exposed with it; a record point returns its published commitment.
Top points are never exposed. Whether x is an exposed owner point is decided by exposed values and the owner's own
choices (salts, e_0, the outpoints and intents of its records), none of which is a hidden value. The owner publishes F and G (exposed by definition), commitments
(record labels, independent of every chain value and key), tree roots and intents (from H). The owner's choices
(creation times, e_0, records, releases, which tree candidates it keeps) depend on the chain, its schedule and its
coins, and the chain is part of the view; by W10 no choice depends on the bits of a hidden value (revision 5 assumed
this without naming it as a rule). A release exposes some entries of an independent family and leaves the
others uniform and independent. QED.

Unlike Fact G, Fact D is a statement about G_det, which answers honestly at points that later become owner points,
so it holds on every branch and needs no conditioning on the absence of earlier events. `proof_e2_r5.out` F2 checks it
exhaustively on the reviewer's two-query example: in G_det the two calls at X_z always agree, the hidden key is
uniform given the view for every first call and every adaptive second call, the real experiment and G_det agree on
every assignment without a flag, and Pr[flag] is at most 2^-n per call. In the real experiment the overlap does leak
(the owner's commitment equals the adversary's earlier answer), but only on the flagged branch, paid for once by B_hit.

### 4.2 Bad events and their bounds (all in G_det, by Fact D)

Every bound below except items 3 to 6 is computed in G_det over the whole run, without conditioning on the absence of
another event; item 6 bounds Pr_det[B_rec and not Flag], which is all the stopping inequality of 4.1 uses (revision 6,
check-4 finding 9 (c)); items 3, 4 and 5 bound their events **on the prefix before T_salt** (next paragraph).

**Prefix counting before the salt stop (revision 7, round-8 item 3).** Items 3, 4 and 5 use "a tweak (sigma, pos) or
(sigma, e) names at most m = 2 owner addresses". Revision 6 took that from "outside B_salt", but B_salt was not in the
stop set, so the per-call bounds were in effect conditioned on a future event (the reviewer's point; the quantum proof
avoids this by halting at setup, since salts are fixed there). Revision 7 instead puts B_salt in the stop set (4.1) and
bounds, for items 3 to 5, the probability that the event happens **at a time before T_salt**, which is decided by the
history up to that time. For a salt value sigma, call the first two addresses the owner accepts with salt sigma its
**leading addresses** (fewer if fewer exist). Before T_salt every accepted address with salt sigma is a leading
address. Whether alpha is a leading address of its salt is decided at alpha's acceptance, from the tree table H, the
wallet's random bits and its earlier choices; none of these reads alpha's chain values or keys (they are not yet fixed, and
W10 holds afterwards). So for a call whose tweak names sigma, and each address alpha, the match of the call with a
hidden or not-yet-fixed value of alpha is independent of the indicator "alpha is a leading address of sigma" (by Fact
D at the time of the call, or by freshness of a value fixed later), and has probability at most 2^-n given it. Summing
over alpha, the probability that the call is charged before T_salt is at most 2^-n times the expected number of
leading addresses of sigma, which is at most m = 2. The same sum gives item 4's m per field and item 5's m per call.
The stopping inequality of 4.1 then reads

    Pr_real[X] <= Pr_det[X and not Flag] + Pr_det[Flag],
    Pr_det[Flag] <= Pr_det[B_salt] + Pr_det[B_coll] + Pr_det[B_hit or B_pre raised before T_salt],

and on a run with no flag, T_salt is infinite, so item 5's event, if it happens, happens before T_salt. Nothing is
conditioned on B_salt not happening later. `proof_e2_r7.out` Z3 checks the leading-address count on an exact toy. A per-call bound uses Fact D at the time of the call (the hidden value is independent of the
call's point), or the freshness of a value fixed after the call. An owner value of a later-created address is, at any earlier call, either
not yet fixed (then fresh when fixed) or hidden (then independent of the call by Fact D), so the overlap part of B_hit
has the same per-call bound as the current part. This uses W10 for the creation choices (e_0 in particular): they
are made without reading the new address's values, so the index i = e' - e_0 that a given earlier call would have to
match is independent of those values.

1. **B_salt** (a flag since revision 7, raised at T_salt, 4.1): three owner addresses share a salt (the first 16 bytes
   of B). **Premise R (revision 8; restated in revision 9).** (R-a) The candidate root inputs of all wallets are
   pairwise distinct. (R-c) Each wallet takes its candidates in a fixed order of derivation indices; each candidate's
   root input is fixed by the wallet's own leaf data, without reading the root-domain oracle at any candidate input;
   and a discard that does not read B reads only the candidate's own leaf data (a failed self-test). Revision 9 drops
   "and the wallet's own coins" from what a discard may read. Its stated reason, "coins can be influenced by the
   adversary", read "coins" as UTXOs, while the notes elsewhere (W10, the QROM note's section 3) use the word for random
   bits, which the adversary cannot influence (check 6, finding 13). Revision 10's reason: the independence below
   conditions only on leaf data and the oracle outside the root domain, so a discard reading the wallet's UTXOs
   (adversary-influenced) or its random bits would need a further argument, and reading neither is stricter. R fails only if two wallets have equal root inputs (equal
   post-quantum leaf data). R is an assumption on the wallets' leaf data, stated with the assumption on secrets
   (section 3). The entropy minimum of W6 alone does not prove it (round-8 item 5: it does not show that different
   wallets cannot generate identical fallback data); its discharge for seed-derived wallets is proved in draft in
   `PROOF-E2-E2E.md` 3.4 (failure at most N_T'^2 2^-257, through Lemma W).
   *What revision 8 removed.* Revision 7's premise R also asked (R-b) that no non-owner party evaluate a root input
   before the owner. That clause entered no bound; charged as a term it would be q_T N_T' 2^-256, which is 2^-84 at
   q = 2^128 and budget II, far above the rest of eps_cl (2^-137; check 5, finding 5, its script C4). It is dropped,
   and two things replace it: the conditional law below, which does not involve the adversary's view, and **N_A in this
   item is the sum of per-wallet address caps fixed at setup**, N_A = sum_w N_w, with the sum running over potential
   addresses (index below the cap), created or not. The cap is needed because an adversary that knew future salts
   (which (R-b) excluded) could otherwise choose which wallets create addresses and concentrate salts:
   `proof_e2_r8.out` R4 gives an exact toy (salt space 8, six wallets, three addresses created, the adversary knowing
   every salt) where the triple probability is 473/2048 against the bound 1/64, while with caps fixed at setup the
   bound holds exactly even against that adversary.
   **The root-domain independence the bound uses (revision 9, round 9).** Revision 8 justified the law below by a
   general sentence: each candidate root is the tree oracle at an input "fixed by w's secrets" and distinct from all
   others, hence uniform "whoever has evaluated it". That sentence is **not claimed** for arbitrary subtrees: with
   shared or nested subtrees a candidate root input can contain an earlier root output (which reveals an earlier salt),
   so the inputs are not fixed before the root domain is read and the conditioning would need a sequential argument
   that is not written. Revision 9 states the independence for the construction actually specified, the F3 fallback
   leaf of `PROOF-E2-E2E.md` 4.4: the subtree is one leaf, **B = Leaf40(0xC8, P || R_fb)**, so a candidate's root input
   is (0xC8, P || R_fb), a Leaf40 input with leaf version 0xC8 and a 72-byte script. P is a Der output (in the ideal
   experiment of Lemma W, an independent uniform 32-byte string), and R_fb is computed from P and the wallet's other
   Der outputs by the WOTS computations, SH evaluations in the domains QFB/chain, QFB/pk and QFB/node. Condition on
   every Der output and on the oracle in every domain other than SE2D/leaf (the SH framings are prefix-free, so the
   domains are disjoint parts of one oracle; `proof_e2_r9.out` N4). Then:
   - every candidate root input of every wallet is fixed, and so is every self-test result (it reads leaf data only);
   - under (R-a) these inputs are pairwise distinct, so the Leaf40 values at them are independent uniform 320-bit
     strings, independent of everything conditioned on; none of them is an owner hash-path leaf input (leaf version
     0xC6), and no Branch40 input is a Leaf40 input;
   - each wallet walks its candidates in order, skips failed self-tests and rejects a candidate whose salt repeats one
     of its own earlier accepted salts: this is **sampling without replacement** from the 2^128 salt values, so the
     k-th accepted salt of a wallet is uniform on the values outside its first k - 1, whatever the self-test results,
     and the accepted salts of different wallets are independent.
   The adversary does not enter: the oracle's values at these points are what they are whoever evaluates them, and
   acceptance reads only the wallet's own salts and leaf data. The **owner-side history** used below is this
   conditioning together with the wallet's own earlier accepted salts. (R-a) fails only if two candidates have equal
   (P, R_fb), which needs two equal 32-byte P values: at most N_T'^2 2^-257 in the ideal experiment. For any other
   post-quantum leaf construction under B, these three facts must be shown for it before this item applies.
   **The next accepted salt (revision 7, round-8 item 5; revision 8 conditions on the owner side; revision 9 derives it
   from the facts above).** Fix a wallet w and its k-th potential address, k <= N_w, with N_w <= 2^64 the wallet's cap
   fixed at setup. Let S_w be the salts w would accept for its first k - 1 addresses (|S_w| = k - 1). By the three facts,
   given the owner-side history the k-th accepted salt is uniform on the 2^128 - (k - 1) values outside S_w:

       Pr[ k-th accepted salt of w = v | owner-side history ] = 1 / (2^128 - (k - 1)) <= 2^-128 / (1 - N_w 2^-128)
                                                               <= 2^-128 (1 + 2^-63)        for v not in S_w; 0 for v in S_w.

   The duplicate rejection only adds the normalisation 1 / (1 - N_w 2^-128) (and, by symmetry, the unconditional law
   of each accepted salt is exactly uniform). The k-th accepted salt of w is thereby a fixed function of the Leaf40
   values at w's own candidate inputs and of w's leaf data; when, or whether, the address is created is decided later
   and does not change it.
   **Triples.** Two addresses of one wallet never share a salt, so a triple with one salt spans three wallets.
   (Under birth binding without the rejection, BB-W9 of section 3, the accepted salts of all slots are independent and
   uniform, so each of the C(N_A, 3) triples of slots, within a wallet or not, has probability 2^-256, and the same
   bound C(N_A, 3) 2^-256 < N_A^3 2^-257 holds; revision 11, `proof_e2_r11.out` B4.) Fix
   three potential addresses a, b, c of three wallets. Their accepted salts are independent, and each has every value
   with probability at most p = 2^-128 (1 + 2^-63), so Pr[sigma_a = sigma_b = sigma_c] <= p^2. Summing over the
   C(N_A, 3) triples of potential addresses, with N_A the sum of the setup caps, Pr <= C(N_A, 3) p^2 <= N_A^3 2^-257
   (2^-161 at N_A = 2^32, 2^-137 at N_A = 2^40; neither shrinks with q). Every triple of created addresses is one of
   these, so Pr_det[B_salt] obeys the same bound, with no condition on what the adversary did. Status: proved in draft
   under W9 and premise R, for the F3 leaf (`proof_e2_r7.out` Z4 checks the conditional law exactly on a small salt
   space; `proof_e2_r8.out` R4 checks the cap count; `proof_e2_r9.out` N3 checks sampling without replacement with
   self-test discards and the triple bound over capped potential addresses). Before T_salt a tweak (sigma, pos) or
   (sigma, e) names at most m = 2 owner addresses, its leading addresses (preamble), and items 3 to 5 use that.
   **Why the policy is needed (round-7 item 8).** Revision 4 bounded this term as if accepted salts were uniform, while
   item 7 allows the owner to "choose, regenerate or discard candidates". Without a policy the only safe count is
   over all candidates: N_T'^3 2^-257, which is 2^-149 at N_T' = 2^36 and **2^-125 at N_T' = 2^44**, above the 2^-128
   residual criterion. W9 avoids it because a discarded candidate's salt never becomes an address's salt, and
   acceptance does not select on the root's bits; the duplicate rejection only removes coincidences. A wallet that
   grinds its root (for example a vanity prefix) concentrates salts and gets no such bound: in the toy of
   `proof_e2_r5.out` F4 (24 addresses, 8-bit salts) W9 gives a triple rate of 0.023 against the per-address bound
   0.031, while grinding to a 4-bit prefix gives 0.997. **Alternative, not adopted:** the whole of B as the salt
   (`PROOF-E2-QROM.md` section 7) makes equal salts a tree collision and removes this term at n_v = 40, but does not
   fit one SHA-256 compression at n_v = 32; the reviewer's further simplification (whole-B salt plus an explicit
   relative index in the key and record tweaks) needs a new proof.
2. **B_coll** (a flag): two of the owner's values (t_alpha, chain values, keys) are equal. In G_det they are
   independent uniform entries, at most K = 1 + (L + 1) + (Lambda L + 1) + L per address:
   Pr <= (N_A K)^2 2^-(n+1). Outside it, owner points are distinct (no aliasing) and the owner's chain values at one
   tweak are distinct.
3. **B_hit at chain tops, chain steps and keys** (a flag, current and overlap together, counted when raised before
   T_salt). A non-owner evaluation at x is charged before T_salt only if x equals an owner point of one of the at most
   m leading addresses of its tweak's salt (preamble) through a component that is hidden at the time of the call, or
   not yet fixed. By Fact D that component is uniform
   and independent of x, and a value fixed later is fresh: at most m 2^-n per evaluation, whether the owner point
   already exists (current) or comes into existence later (overlap). Chain tops: m q_s 2^-n (t_alpha is never
   exposed). Chain steps: m q_F 2^-n. Keys: m q_k 2^-n (a key point is unexposed only if f_i or g_{q(i,0)} is hidden;
   the match of that component alone has probability 2^-n). **Keys of addresses created later:** an evaluation at
   (sigma, e', f, g) made before alpha's creation becomes alpha's key point only if (f, g) = (f_i, g_{q(i,0)}) with
   i = e' - e_0 for the e_0 chosen later. By W10, e_0 is a function of the view and the wallet's random bits, so it is
   independent of alpha's chain values (V entries in G_det); for each value of e_0 the match has probability at most
   2^-n, hence m 2^-n per call in both chain variants: the term stays **m q_k 2^-n**. (Revision 6, check-4 finding 11.
   Revisions 4 and 5 took a union over the L possible i instead, giving m L q_k 2^-n for single-chain wallets, while
   item 4 below and Fact D used W10; the two items now rest on the same assumption. If e_0 alone were allowed to read
   the new chain values, both items would need the union: m L q_k 2^-n here and 64 m L q_c 2^-n in item 4, 2^-111.0
   for the hiding group at n_v = 32 and q = 2^128 and 2^-175.0 at n_v = 40 (`proof_e2_r6.out` Y1); and a wallet that
   does read them can reach the factor L, as the toy in Y1 shows.)
4. **B_pre** (in the stop set; contains the Hc part of B_hit, current and overlap): some non-owner evaluation of Hc at
   a well-formed input (1.4) has a member field (kappa', sigma', e') equal to (kappa_{alpha,e'}, sigma_alpha, e') with
   that key hidden at the time of the call or not yet fixed (its address or its key point created later). An owner
   record input contains only keys hidden at its creation (W1), so a non-owner call at it before its creation, or
   after it but before every key in it is exposed, is in B_pre. Before T_salt, per field, at most m addresses have salt sigma', each
   with one key for epoch e' (i = e' - e_0, with e_0 chosen under W10). That key is hidden and independent of the field
   by Fact D, or it is a V entry fixed after the call (a key value is fixed only once its key point exists, at or after
   creation; the flag is then raised at that moment, 4.1): at most m 2^-n per field and, with at most 64 fields,
   Pr <= 64 m q_c 2^-n for B_pre raised before T_salt (the at most m addresses are the leading addresses of sigma',
   preamble). An input that is not well-formed has no member
   fields; it is never an owner record input and never evaluated by validators.
5. **B_out**: a non-owner Step evaluation at a point that is never an owner point (otherwise overlap) returns an owner
   chain value at the same tweak (for Step_f at (x, sigma, pos): f_{pos+1} of an address with salt sigma; for Step_g:
   g_{pos-1}). In G_det the answer is H(x), fixed at the first non-owner evaluation of x; each of the at most m owner
   values it is compared with is either fixed before (then H(x) is fresh) or after (then the owner value is fresh):
   Pr <= m q_F 2^-n for B_out happening before T_salt (the at most m compared values belong to the leading addresses
   of sigma, preamble), which contains B_out on every run without a flag. This is the classical form of the
   second-preimage search after a release (section 7), and it covers exposed and hidden owner values alike.
6. **B_rec**: the first evaluation of Hc at a well-formed point X that is never an owner record input, made at a time
   when X has at least one field equal to an owner key and every such key is exposed, returns an element of T_P(X)
   (revision 15: the release-frozen targets of 2.2, truncated to 6,553 ordinals per height; revisions 9 to 14 used
   T*(X), read from the creation bodies of the view's headers). In G_det the answer is H(X), fixed at that evaluation;
   T_P(X) was fixed before it, by the header views and G_det's classical history strictly before the last tau_g of X's
   fields, in which H(X) has not been read (a validator's evaluation of X while a key in X is hidden is B_pre). This
   holds on every run, with no premise (revision 14 needed TD here for T*(X)). On a run without B_coll,
   |T_P(X)| <= 64 N_e on every transcript (2.2), so
   Pr_det[B_rec and not Flag] <= 64 q_c N_e 2^-320, the revision-8 term. (A body may contain any 40-byte strings,
   including values an adversary chose after seeing other oracle answers; that does not matter, because H(X) is fresh
   at the first evaluation and T_P(X) is fixed before it; revisions 9 to 15's first part wrote T*(X) here.) (Unconditionally only 64 m q_c N_e
   2^-320 holds, because a field can equal the equal keys of two addresses; revision 5 claimed the smaller figure
   without the condition.)
7. **B_tree**: two distinct (oracle, input) pairs of the tree-hash family, at least one evaluated by the owner (kept
   or discarded), have equal outputs. The tree oracle is one table H for everyone in both experiments, so it raises no
   flag; each output is fresh when first fixed, whoever evaluates it, whatever the order and however the owner's
   generation adapts (W9 restricts only how the root is used for the salt). Pairs: owner with non-owner at most
   q_T N_T', owner with owner at most N_T'^2 / 2: Pr <= q_T N_T' 2^-b + N_T'^2 2^-(b+1).
8. **B_I**: two distinct templates evaluated under HI by anyone have equal intents: Pr <= (q_I + N_I)^2 2^-513,
   owner-owner pairs and pairs chosen by a payee included.

The sum of 1 to 8 is eps_cl. By the stopping inequality of 4.1 in the form of the preamble, Pr_real[some event of 4.2]
<= Pr_det[Flag] + Pr_det[some other event of 4.2 and not Flag] <= eps_cl: Pr_det[Flag] is at most items 1 and 2 plus
items 3 and 4 counted before T_salt, and items 5 to 8 are counted on runs without a flag (item 5 before T_salt).
Revision 7's causal stop changes no term. The terms are those of revision 4, except that the
single-chain key term is m q_k 2^-n again under W10 (revision 6). The table of 4.3 is unchanged (`proof_e2_r5.out` F7
reproduces it; `proof_e2_r6.out` Y1 recomputes its hiding group), and under W10 it now covers single-chain wallets
that create addresses late as well, which revision 5 had put 4 bits lower at n_v = 32 (2^-116.9 instead of 2^-120.9).

**The round-6 example (review item 4 of `REVIEW-R6.md`), in G_det.** An epoch-0 release makes f_0 public; the
adversary tests candidate secrets t through Hs("SE2/ftop", t || sigma). The call at the true t_alpha is a current
B_hit (term m q_s 2^-n): in G_det it gets H(t_alpha || sigma), not f_0, so the adversary cannot recognise t_alpha
there, and a later Step_g call at the hidden g_N is a second B_hit, bounded by Fact D. In the real experiment the
second call follows the first with certainty, but only in runs already stopped at the first; those runs are paid for
once.

**The round-7 example, in G_det.** The adversary's first call at X_z gets H(X_z); if z = K, B_pre is raised and the run
stops (term 64 m q_c 2^-n): at the first call itself if K was already fixed and hidden then, otherwise when K is
fixed, and in either case no later than the owner's creation of X_K, where the overlap part of B_hit would also be
raised (revision 6 states these raising times, 4.1). The second call gets H(X_z) again in
G_det whatever K is. Nothing about K is visible in G_det, and the real run's leak (c = H(X_z) when z = K) is on the
stopped branch.

### 4.3 Proof of Theorem 1

The argument runs in the real experiment, on a run that is not stopped (no flag of 4.1) and has none of the other
events of 4.2. Assume BAD, not Fork_P (2.2, revision 15), and none of the events of 4.2; we show a forgery against a leaf under B. Take the BAD spend tx
in `C_inf`, at height s, spending owner coin op at address alpha, in a block created at tau_b.

1. **Tree.** By Lemma M (outside B_tree), the opening is one of the owner's tree. If it is a leaf under B, BAD(iii)
   needs a spend accepted while its intent was not authorised for that leaf (2.4, revision 13): a forgery (Adv_fb). Otherwise it is the hash-path leaf with
   S_alpha and B: in format O the literal S equals S_alpha, in format D the reconstructed S' does; either way the
   salt is sigma_alpha and the anchors are alpha's F and G (the premise of Lemma K(c)).
2. **Chains.** By Lemma K(c) (outside B_out, B_coll), the witness values are f_i and g_{q(i,j)}, with
   e = floor(h_r / P), i = e - e_0 and level j.
3. **Exposure at output time.** By the convention of 2.1 the first non-owner party to output these values evaluated
   Step at (f_i, sigma, i) and (g_{q(i,j)}, sigma, q(i,j)) at that time tau_w < tau_b. Outside B_hit those owner points
   were exposed, so (alpha, i, j) was computable at tau_w.
4. **Key.** The validator's Hk evaluation is at alpha's key point, exposed, so it returns kappa_{alpha,e}. The record
   input X it computes (V7) contains (kappa_{alpha,e}, sigma_alpha, e, op) and I(tx).
5. **Case A: X is the input of an owner record**, intent I_o. Then I(tx) = I_o.
   - A1: (alpha, e) was released at a level >= j. Then (I_o, j) is authorised, and by Lemma I (outside B_I)
     tx = tx_o(I_o, j). Not BAD.
   - A2: otherwise. g-position q(i, j) was computable at tau_w, so a release rho_2 with tau_2 <= tau_w reached a
     position >= q(i, j). It is not a release of epoch e (none reaches level j), nor of an epoch below e (those reach
     only positions < q(i, 0)), so e_2 > e. The spend is at height s with floor(s / P) = e + 1 <= e_2, in a block
     created after tau_w >= tau_2. Lemma T(ii) and F1 give Fork(rho_2), and the same argument gives Fork_P(rho_2)
     (revision 15): that block is neither a placeholder nor a candidate published strictly before tau_2, so it
     differs from the P_{rho_2} view (2.2, A2).
6. **Case B: X is not the input of any owner record.** Let rho_g = rho_g(alpha, e), a release of an epoch e_2 >= e (it
   exists by step 3 and Lemma K(a)). Outside B_pre, the first evaluation of Hc at X happened when every owner key in X
   was exposed, so it is the evaluation of B_rec's definition, and its answer is R, the commitment that tx's pointer
   (h_r, ord) names in the block of `C_inf` at h_r (V3, V7). The height h_r is in epoch e, so
   h_r <= (e_2 + 1) P - 1 <= tip(V(tau_g)) - M_T.
   - B1: `C_inf` and the P_{rho_g} view agree at h_r (revision 15; revisions 9 to 14: V(tau_g), with body*(h_r)). Then
     R is the commitment with ordinal ord in P_{rho_g}(h_r), and ord < 6,553 because the block of `C_inf` there obeys
     the record-size rule R_max, which reads no oracle; so R is in T_P(X) (2.2): this is B_rec.
   - B2: they differ at h_r: another header, the same header with another body, or a placeholder. That is
     Fork_P(rho_g) by definition (2.2, revision 15).

Every case contradicts the assumption, so BAD and not Fork_P imply an event of 4.2 or a forgery:
Pr[BAD and not Fork_P] <= eps_cl + Adv_fb, on every run and with no ledger premise. By Lemma FP (2.2), BAD and not
Fork and LP lies in BAD and not Fork_P, so Pr[BAD and not Fork and LP] <= eps_cl + Adv_fb. QED. (Revisions 11 to 14 ran
B1 and B2 with V(tau_g) and the first valid published body; the steps are the same, and on real traces in LP0 the two
views are equal.)

**What the proof takes from the signer's view (revision 9, round 9; this replaces Lemma IA's sketch for Theorem 1).**
Re-checked step by step:

- Lemma T and F1 (cases A2 and B2) use the view's **tip** at the release and the creation times of its blocks, not
  record contents.
- Case B uses V(tau_g) only through its headers, through T_P(X), read from the release-frozen bodies (2.2, revision 15:
  fixed before the opening on every run; revision 14 used T*(X) under premise TD), and through "agree at h_r" with the
  P_{rho_g} view.
- No step uses the signer's inclusion proof, or the owner record's presence in any block. Authorisation (2.4) is a
  property of the owner's own records and releases, wherever, or whether, they were included.

Hence a **false claimed owner inclusion** (the signer accepts a proof that the owner's record c_o is at (h_r, ord)
while the selected body P_{rho_g}(h_r) holds something else there) changes no step of the proof: the bound
eps_cl + Adv_fb on BAD and not Fork_P stands, and so on BAD and not Fork and LP, where P_{rho_g}(h_r) = body*(h_r)
(Lemma FP). Its only effect is on the owner's own spend: if `C_inf` agrees with the P_{rho_g} view at h_r, the
commitment at (h_r, ord) in `C_inf` is P_{rho_g}(h_r)'s, not c_o, so the owner's pointer fails V7 and the spend is
invalid; if they disagree, that is Fork_P(rho_g). (Revisions 9 to 15's first part wrote body*(h_r), V(tau) and Fork
here; second part of revision 15, internal check 11 finding 5.) **This is intent safety, not "only a freeze" in every sense:** the release still exposes the
epoch's key (with one chain also every lower epoch's, Lemma K), so the attempt dies, the epoch is burnt, a repeated false proof burns
one of the address's L epochs each time, and once they are gone only the fallback leaves remain. Theorem 2 needs the
proof to be true (its hypothesis L3, section 6). Nothing here narrows Fork (2.2).

**Values** (`proof_e2_r3.out` 4), log2, at two population budgets. Budget I: N_A = 2^32 addresses, N_T' = 2^36 owner
tree-hash evaluations (16 per address, discarded candidates included), N_I = 2^40 intents. Budget II: N_A = 2^40,
N_T' = 2^44, N_I = 2^44. (Revision 2 combined N_A = 2^40 with N_T = 2^32 tree nodes, which is inconsistent: every
address has at least three tree nodes.)

| profile, tree width | q | budget I: E2's own terms | budget I: total | budget II: E2's own | budget II: total |
|---|---|---|---|---|---|
| n_v = 32, b = 256 (O, D32) | 2^64 | -161.0 | -156.0 | -137.0 | -137.0 |
| n_v = 32, b = 256 | 2^128 | -120.9 | -92.0 | -120.9 | -84.0 |
| n_v = 40, b = 256 (O, D32) | 2^64 | -161.0 | -156.0 | -137.0 | -137.0 |
| n_v = 40, b = 256 | 2^128 | -161.0 | -92.0 | -137.0 | -84.0 |
| n_v = 40, b = 320 (D40) | 2^64 | -161.0 | -161.0 | -137.0 | -137.0 |
| n_v = 40, b = 320 | 2^128 | -161.0 | -156.0 | -137.0 | -137.0 |

"E2's own terms" are every term except the tree terms; they include the constant salt and owner-collision terms,
which set the floor (-161 and -137) wherever the query-dependent terms are smaller. Query-dependent terms alone at
q = 2^128: hiding 2^-120.9 (n = 256) or 2^-184.9 (n = 320), records 2^-166.2, intents 2^-257, tree 2^-92 (b = 256,
N_T' = 2^36) or 2^-156 (b = 320). These are classical figures; they say nothing about quantum adversaries (section 5).

**Fee ladder.** A spend at a level above the released one is a case-A2 spend (higher g-position): theft of fee by a
miner needs Fork or an event of 4.2. Anyone may rebuild lower levels; those are tx_o(I, j') at a lower fee.

## 5. Quantum random oracle model

**Status (revision 11): proved in draft in `PROOF-E2-QROM.md` (revision 9), checked by an AI agent (`PROOF-E2-CHECK4.md`,
revision 3, no break), by the round-8 external reviewer (revision 4, "GO after local corrections"), by the round-9
external reviewer (revision 6, "GO" for the theorem's own terms, no new blocking defect), by an AI agent (revision 7,
`PROOF-E2-CHECK6.md`, no break) and by the round-10 external reviewer (revision 8, conditional GO retained); revision
9's changes (the valid published body, section 9.7 on birth binding) are unchecked; not reviewed by a human.**
**Revision 14 (external review round 13): Theorems 1-Q and 1-Q' are conditional on premise TD (2.2)**, which the record
search of `PROOF-E2-QROM.md` 5.2 (c) uses for its hypothesis S4' (T*(X) computed at the opening from the transcript
and rho); that file's 5.2 (c) now points to TD. Second part of revision 14 (check 10): they hold equally under TV
with CB (2.2), and the QROM theorem statements and status rows now carry the condition. **Revision 15 (round 14):**
`PROOF-E2-QROM.md` revision 13 carries Fork_P and T_P(X) through Lemma A, the hybrid and the masked case analysis
(its 5.1, 5.2 (c), 5.3, 9.4, 9.5 and 9.7) and states Theorems 1-Q and 1-Q' as bounds on Pr[BAD and not Fork_P], with
no ledger premise, and hence on Pr[BAD and not Fork and LP] (Lemma FP, 2.2). Revision 2's Theorem 1-Q rested
on Claim
Q2.1, which is false (5.1); revision 3 withdrew it. `PROOF-E2-QROM.md` revision 2 replaced it by Theorem 1-Q (under
SP, every address fixed before the adversary's first call) and Theorem 1-Q' (under AC, addresses created adaptively),
with the bound (revisions 2 to 15's first part printed it for "BAD and not Fork"; `PROOF-E2-QROM.md` revision 13
proves it for BAD and not Fork_P with no ledger premise, which gives BAD and not Fork and LP by Lemma FP)

  Pr[BAD and not Fork_P] <= (sqrt(eps_G) + 2 Q sqrt(eps_S))^2 + Adv_fb^Q + N_A^3 2^-257 + (N_A K)^2 2^-(n+1)
  + N_T'^2 2^-(b+1), eps_S = 64 m 2^-n, eps_G = 64 m Q 2^-n + 8 (Q + 1)^2 (m 2^-n + 64 N_e 2^-320 + N_T' 2^-b)
  + 216 (Q + N_I + 2)^3 2^-512 (under AC: eps_S' = max(64 m L 2^-n, N_A 2^-2n), one chain N_A 2^-n; since
  `PROOF-E2-QROM.md` revision 3 the AC constant is Pr[not Good'] < J^2 2^-(n+1) with J <= N_A 2^24 L + N_A K). Since
  `PROOF-E2-QROM.md` revision 5 the intent term is 632 (Q + N_I + 1)^3 2^-512 (64 pi^2 = 631.65 < 632, from the
  general-domain argument of the arXiv v3 preprint of Zhandry's collision paper; section 5.2 of that file), and no
  displayed figure moves at four decimals. **Revision 9 corrects the explanation** (round 9): the published 2015
  version (QIC 15, Theorem 7 and its section 3.2, as the round-9 reviewer reads it) handles a general domain by
  enlarging the range to K N, simulating the projection to [N] with one query and a uniform ancilla, and letting K
  cancel, so it keeps 27 (q + 2)^3 / N for every domain. "27 (q + 2)^3 only for a domain at most twice the range",
  which revisions 7 and 8 said, is wrong for the published version. 632 (q + 1)^3 is kept as a conservative bound: it
  is valid by the arXiv v3 argument, which we read, and it exceeds 216 (q + 1)^3 >= 27 (q + 2)^3, so it is also implied
  by the published theorem. We could not read the published version (the publisher's page is for subscribers only),
  so its theorem number and argument are the reviewer's reading, not checked by us.

The round-7 review (`REVIEW-R7.md`) found that both proofs rest on exact-independence lemmas that are false as stated:

- **Lemma L (SP), item 1:** two addresses with the same salt and chain position, f^A_{L-1} = x exposed, f^B_{L-1} = z
  hidden; a call Step_f(x, sigma, L - 1) gets F_A if z != x and a mask value if z = x, so an answer other than F_A
  reveals z = x. This is inside B_coll (no missing probability), but the lemma's unconditional claim is false.
- **Lemma L' (AC), item 2:** one address, single chain, Lambda = 1, a chosen key a and an unchosen candidate b masked
  from setup; after the release of index L - 2 the adversary rebuilds the owner's record input X_a, and a record-oracle
  answer different from the published c reveals b = a. AC's B_coll covered t and chain values, not equalities between
  candidate outputs U(alpha, e', i). This refutes the lemma, not necessarily the inequality (the 64 m L 2^-n term has
  slack).
- **Item 3:** under AC the counters count candidate identities, so r(x), s(x) can exceed 64 (up to 64 m L).
- **Item 9:** Lemma S1' needs w(x) < t(x), while AC withdraws the chosen leaf at creation, which is also its opening.

The repair is written in `PROOF-E2-QROM.md` revision 3: conditional exchangeability on a Good event (the owner-value
table injective, every candidate output included under AC), sampling without replacement, a Good-projected hybrid with
p_Good = (N)_Z / N^Z, the simulator defined on bad branches too, the candidate-collision term J^2 / 2^321
(J <= N_A 2^24 L + N_A K; below 2^-173 at budget II), the constant 216 (cited, not derived; replaced in revision 5 of
that file, see above), and w <= t in Lemma S1'. `PROOF-E2-CHECK4.md` (an AI agent) checked it,
found no break and reproduced the reviewer's six D40 rows to four decimals; revision 4 of that file only synchronises
references and adds an exact argument for the per-query criterion. The crossovers quoted in sections 0, 5.5 and 12 are
those of the displayed bound (two chains: 2^140.50 / 2^136.50 at budgets I / II for D40; AC single chain: 2^140.26 /
2^136.27). The reviewer accepted, under their hypotheses, the counter mask's mechanism, Lemma A / A', Lemma H, Lemma
S' with 8 lambda q^2, the one-call phase construction, Lemma D under explicit disjointness, and the constant 216. The
round-8 reviewer accepted conditional exchangeability on Good, the induction behind it, the Good-projected hybrid,
Good' with the candidate-collision term, Lemmas S' and D, and the figures, and asked for ten local corrections, of
which five concern the quantum file (round-8 items 1, 2, 8, 9 and 10; `PROOF-E2-QROM.md` section 16).

Lemmas H and S below are those the new proof uses (`PROOF-E2-QROM.md` uses H in averaged form and S as Lemma S',
with segments and withdrawals). Revision 2's text is in `PROOF-E2-r2.md` section 5.

### 5.1 Why revision 2's argument was withdrawn (kept for the record)

**Claim Q2.1 is false (review item 2).** Revision 2 claimed that, in its hybrid run (G-run), the state before each
call is independent of the values hidden at that time, so that each call's hit probability is at most 64 m 2^-n.
Counterexample: take two hidden owner keys a and b of two addresses with different salts, and non-owner two-member
record inputs (x, y) with x in a's member field and y in b's, correct salts, epochs and outpoints, and two fixed
intents (t in {0, 1}). Revision 2's G-run answers an input with the independent function R while one of its fields
holds a hidden owner key, and with H otherwise. Before a's release, (x, y, t) gets R if x = a or y = b; after it,
with a computable and b still hidden, it gets R only if y = b. Query every (x, y, t) before the release and every
(a, y, t) after it. For y != b both answers at (a, y, t) change from R to H, and both agree with the earlier ones only
with probability 2^-640; for y = b both stay R and agree. So the column y = b is identified while b is still hidden, and the
next query can contain b: the hidden-set mass of one call is about one, not 64 m 2^-n. The attack needs about
2^(2n+1) queries, so it is not an efficient attack on E2 and does not by itself refute the final inequality; it
refutes the claim and the proof that uses it, and Q3(a)'s blind-output argument, which relied on it. Root cause:
one record input can hold several owner keys, and exposing one changes the masking pattern of the others. Domain
separation or one fixed R does not fix it, and a permanent mask is not an immediate fix either (later verification
against H-generated commitments must still be simulated).

**Other gaps the review found in the quantum proof**, all left to the repair:
- **Q1** needs an unconditioned coupling: an auxiliary experiment with an independently sampled owner-value table,
  programmed consistently and coupled to the real one until a defined bad event, accounting for the adversary's
  quantum queries made before the owner programs its values. (Section 4.1 is the classical form of this.)
- **Q3(c), Q3(d)**: Lemma S's hypotheses (5.3) were not proved for the actual simulator: honest owner calls, the
  owner/non-owner split of record inputs, adaptive disclosure; and the owner's tree targets were said to be "fixed
  by Q1", which Q1 does not establish once tree generation is adaptive (section 4.2, event 7).
- **Constants.** Zhandry's quantum collision theorem gives C (q + 2)^3 / N; the review gives the explicit
  conservative form 216 (q + 1)^3 / N, which a repair should use instead of an untracked C_Z. *(Revision 7 used 632:
  24 C' (q + 1)^3 / N = 64 pi^2 (q + 1)^3 / N < 632 (q + 1)^3 / N, the general-domain step of the arXiv v3 preprint,
  with C' = 8 pi^2 / 3. Revision 9: revision 7's reason, "C' (q + 2)^3 / N only for a domain of at most twice the
  range", is wrong for the published 2015 version, which keeps 27 (q + 2)^3 / N for general domains by a range
  enlargement (round-9 reviewer); 632 is kept as conservative, see above.)*
- **Salt residual.** At N_A = 2^40 the constant salt term is 2^-137, larger than the advertised n_v = 40 "E2 total"
  of 2^-163.1, which therefore was a figure for query-dependent terms only. Any future table must include the
  constants or say "query-dependent terms only", with the population budget stated.

A repair had to give a simulator, or a compressed-oracle argument, that tracks the correlation created when one member
of a multi-key record input is exposed, and prove Lemma S's hypotheses for each search it uses. `PROOF-E2-QROM.md`
revision 2 attempted both: a different simulator (route (a), per-key counter), the unconditioned coupling (Lemma A),
Lemma S's hypotheses for the chain, record and tree searches, the explicit constant, and the salt residual in every
total. The round-7 review accepted the counter mask's mechanism but refuted the exact-independence Lemmas L and L'
(section 5, status); `PROOF-E2-QROM.md` revision 3 replaced them by conditional exchangeability on Good and Good'.

### 5.2 Lemma H (adaptive hybrid). Status: proved, under hypotheses H1 to H3.

Hypotheses (from the review): **H1** the registers that determine S_k are computational-basis registers used only
as read-only controls during call k; **H2** the projector Pi_k depends only on call k's input register and those
control registers, not on the response register the call modifies; **H3** adaptivity is implemented by the same
controlled circuits in every hybrid (S_k and G_k are computed by the same unitaries whichever oracle earlier calls
used). Under H1 to H3:

Consider an experiment with Q oracle calls interleaved with arbitrary unitaries. For call k, let S_k be a set of
oracle inputs that is a function of computational-basis registers at that point (environment records and
secret registers), let Pi_k project onto "call k's input register holds an element of S_k", and let G_k be an
oracle with G_k(x) = H(x) for every x not in S_k (G_k may depend on the same registers and on extra
randomness). Let phi_k be the joint state just before call k in the run where calls 1 .. k-1 use G_1 .. G_{k-1}.
Then for every event E decided by a final measurement,

    | sqrt(Pr_H[E]) - sqrt(Pr_G[E]) |  <=  2 sum_k || Pi_k phi_k ||  <=  2 sqrt( Q sum_k || Pi_k phi_k ||^2 ),

where Pr_G uses G_k at every call k, and ||Pi_k phi_k||^2 is the probability that measuring call k's input in the
G-run gives an element of S_k.

*Proof.* Let psi^(k) be the final state when calls 1 .. k use G and calls k+1 .. Q use H; psi^(0) is the H-run
and psi^(Q) the G-run. psi^(k-1) and psi^(k) share calls 1 .. k-1 (state phi_k) and calls k+1 .. Q, so
psi^(k-1) - psi^(k) = V_k (O_H - O_{G_k}) phi_k with V_k unitary. Pi_k is diagonal in the basis of the input and
the registers that fix S_k, so it commutes with both oracle unitaries, and O_H - O_{G_k} vanishes on the range of
1 - Pi_k. Hence ||psi^(k-1) - psi^(k)|| = ||(O_H - O_{G_k}) Pi_k phi_k|| <= 2 ||Pi_k phi_k||. Telescope, use the
triangle inequality, then | ||P_E psi_H|| - ||P_E psi_G|| | <= ||psi_H - psi_G|| and Cauchy-Schwarz. QED.

This is the hybrid argument of Bennett, Bernstein, Brassard and Vazirani (1997) in the form of Unruh's
one-way-to-hiding lemma (2014), written for a set that may change from call to call. Nothing in it needs S_k to
be fixed in advance: the semi-classical version of Ambainis, Hamburg and Unruh (CRYPTO 2019), which revision 1
tried to use, has a better dependence on the guessing probability but is stated for a fixed set; for our
purpose (a per-call guessing probability bounded by eps) the plain hybrid gives 2 Q sqrt(eps), a smaller
constant than the 4 (Q + 1) sqrt(eps) revision 1 used. (`proof_e2_lemmas.py` HYB checks the inequality on a
64-dimensional statevector with a set that shrinks at two release times.)

The review judged this lemma substantially correct under H1 to H3: revision 2's failure was its estimate of
sum_k ||Pi_k phi_k||^2 (Claim Q2.1), not the lemma.

### 5.3 Lemma S (staged marked search). Status: proved from Zhandry's bound, under hypotheses S1 to S5.

Hypotheses (from the review): **S1** the partition {D_u} is fixed, disjoint, and chosen independently of the
unopened values; **S2** no advice given to the algorithm exposes an unopened restriction F|D_u; **S3** before
opening, calls at D_u are answered from an independent function; **S4** the target family T(x) of each x in D_u is
fixed when D_u opens, from information independent of F|D_u, and never changed afterwards; **S5** the rest of the
experiment is simulated coherently (as unitaries, without measurements that depend on F|D_u). Under S1 to S5:

Let F: D -> {0,1}^l be uniform, with D split into parts D_u that **open** at times t_u fixed by the classical
transcript. Before t_u, calls at points of D_u are answered by an independent uniform function; from t_u on, by
F. For x in D_u let T(x) be a set of size at most lambda 2^l (lambda 2^l an integer), determined at time t_u by
the transcript and by randomness independent of F restricted to D_u. Then a Q-call quantum algorithm (some calls
may be classical) makes a classical call at, or outputs, an open x with F(x) in T(x) with probability at most

    8 (Q + 1)^2 lambda.

*Proof.* Reduce to distinguishing a function b: D -> {0,1} with independent Bernoulli(lambda) values from the
zero function, which needs advantage at most 8 lambda q^2 with q calls (Zhandry, "Secure identity-based encryption
in the quantum random oracle model", CRYPTO 2012; restated as Theorem 7.2 of Zhandry, "How to Construct Quantum
Random Functions", ECCC TR12-140, as 2 lambda d^2 with d = 2q; the bound Hulsing, Rijneveld and Song use in PKC
2016). The distinguisher runs the whole experiment, sampling every other
oracle and secret itself (it need not be efficient), and answers a call at an open x with F(x) built from b(x)
and its own independent randomness r1(x) uniform in [0, lambda 2^l), r2(x), r3(x): F(x) is element r2(x) of T(x)
if b(x) = 1 and r1(x) < |T(x)|, and element r3(x) of the complement of T(x) otherwise. Each y in T(x) then has
probability lambda (|T(x)| / (lambda 2^l)) / |T(x)| = 2^-l and each y outside has (1 - |T(x)| 2^-l) /
(2^l - |T(x)|) = 2^-l, independently over x; T(x) is known when x opens and calls before that are answered by the
distinguisher's own function, so the simulation is exact. With b = 0 no open x is ever marked. The
distinguisher outputs 1 when a classical call or the final output is a marked open x (one more call to b for
the output). Its advantage is at least the success probability, with Q + 1 calls. QED.
(`proof_e2_lemmas.py` SRCH runs Grover's algorithm, the best generic search, with half of the domain opened
half-way: success stays below the bound at every Q, at most 0.18 of it.)

**Factor.** The proof counts one call to b per call to F. Implemented naively (compute b(x), use it, uncompute it) a
call to F costs two calls to b, which gives 32 (Q + 1)^2 lambda; the review notes that a one-call phase-query
construction exists, so the factor two is not mandatory. `PROOF-E2-QROM.md` section 4 writes it out (one call to b
per call to F, checked exhaustively in its check T4; accepted by the round-7 review), and argues the hypotheses for
E2's chain, record and tree searches (its 5.2 and 9.4); those arguments depend on Lemmas L and L' in their revision-3
form (conditional on Good and Good').

### 5.4 Attack estimates (status: estimates, not bounds)

The best quantum attacks we know on each part, at about the cost of a Grover or multi-target Grover search:

| Target | Cost (oracle calls) | Note |
|---|---|---|
| preimage of a released chain value at the next position | 2^(n/2): 2^128 (n_v = 32), 2^160 (n_v = 40) | opens the next, still open epoch; no reorg, no intent guess |
| epoch key against a published record, guessable intent | about 2^(n/2) | same orders |
| record search, 64 N_e targets per query | about sqrt(2^320 / 2^25.85) = 2^147.1 | 40-byte commitments |
| tree node, N_T owner nodes | about sqrt(2^b / N_T): 2^110 (b = 256, N_T = 2^36), 2^142 (b = 320) | inherited, section 5.5 |
| intent collision (payee-chosen templates) | about 2^(512/3) = 2^170.7 | |
| wallet seed, 256 bits, N_W wallets | about sqrt(2^256 / N_W): 2^112 at N_W = 2^32 | outside E2, section 9 |

These are costs of attacks we know, not lower bounds on all attacks. The intended security claims are the bounds of
`PROOF-E2-QROM.md`, proved in draft and checked by an AI agent and one external reviewer, never by a human. Each of its
terms has an attack of the same shape in this table except the hiding term, whose constant (2 sqrt(64 m)) is a proof
artefact; for the record and tree terms the attack's target set is smaller than the bound's union (64 N_e per query,
and N_T' including discarded candidates), so the attack costs more than the displayed crossover.

### 5.5 Tree width and the 128-bit target (review item 9)

The tree term has the shape 8 (Q + 1)^2 N_T 2^-b in the quantum proof (`PROOF-E2-QROM.md` 5.2 (d) under SP, 9.4 (d)
under AC). A generic attack of the same shape exists: a multi-target quantum search over attacker-chosen openings
against the owner nodes an attacker can actually target, about sqrt(2^b / N_T) queries for N_T such nodes. The
displayed term counts N_T' tree-hash evaluations, discarded generation candidates included, which are not targets,
so the crossovers below are crossovers of the bound and the attack does not match them exactly (revision 7, round-8
item 9; revision 6 said "matches"). P2MR's depth-one rule
for the hash path makes the opening search direct. Crossovers (log2 Q* = (b - log2 N_T - 3) / 2; `proof_e2_r3.out` 3):

| b (bytes) | N_T = 2^32 | N_T = 2^36 | N_T = 2^44 |
|---|---|---|---|
| 256 (32) | 2^110.5 | 2^108.5 | 2^104.5 |
| 296 (37) | 2^130.5 | 2^128.5 | 2^124.5 |
| 320 (40) | 2^142.5 | 2^140.5 | 2^136.5 |
| 384 (48) | 2^174.5 | 2^172.5 | 2^168.5 |

- **Inside ordinary P2MR (format O, 32-byte programs, 256-bit TapLeaf and TapBranch), 128 bits is out of reach
  whatever E2 does**: the attack costs about 2^110 at 2^36 owner nodes, and every 32-byte script-committed output
  has the same term.
- **48 bytes is not needed and does not fit**: SegWit witness programs are 2 to 40 bytes (revision 2's suggestion of
  48-byte programs was wrong). 37 bytes is the minimum at N_T = 2^32 but fails at 2^44 (2^124.5); 40 bytes holds up
  to N_T = 2^61.
- **Widening only the outer root is insufficient**: with 256-bit inner nodes the attacker searches for a second
  opening of an inner node (the leaf hash or B), multi-target over all owner inner nodes. Every tree hash must be
  40 bytes wide, as in format D40.
- **Fallback key commitments** (the WOTS+ and Anchor leaves under B, and their key hashes) have their own widths and
  multi-target terms; under Leaf40 they are not specified or analysed here.

**Which deployment could reach 128 bits end to end.** Only format D40 with n_v = 40 and 40-byte record commitments.
For it, the displayed bound of Theorem 1-Q (SP) and Theorem 1-Q' (AC, two chains) reaches order one at 2^140.50
(budget I) and 2^136.50 (budget II); with one chain under AC the reviewer recomputes 2^140.26 and 2^136.27. These are
**crossovers of the displayed upper bound**, below Q 2^-128 for every 1 <= Q <= 2^128 (at Q = 2^128 the bound is
about 2^-25 and 2^-17, and 2^-24.5 and 2^-16.5 with one chain), so the criterion is **met for the theorem's own terms**,
on drafts that only AI agents have checked (section 5). End to end it is **not established**: Adv_fb^Q of the
post-quantum leaves under a 40-byte tree is unspecified, Fork is excluded and not bounded, format D needs a new witness version, and a 256-bit wallet seed keeps a multi-target search of about 2^112 at 2^32 wallets,
which only a change outside E2 removes (a per-wallet public tweak in the seed derivation, or a longer seed). Format O,
the BIP-360-compatible one, cannot reach it: 2^108.50 / 2^104.50 whatever n_v.

## 6. Theorem 2 (liveness: withholding and censorship only freeze)

Revision 2's Theorem 2 was false as written (review item 3): its proof used the earliest release, which its
hypotheses did not require. With P = 6, M = 3, C = 3 and a record of epoch e, the spend is valid at heights
6e + 9 .. 6e + 11, W2 allows a release at any tip 6e + 8 .. 6e + 10, and a release at 6e + 10 leaves only block
6e + 11: an adversary that omits the spend there makes it expire, while L1 and L3 hold and L2 never applies
(`proof_e2_r3.py` 5: revision 2's statement fails in 33,403 of 80,946 (P, tier, C, tip) cases; sim S10 shows the same
with the real validator). It also needed conditions on earlier releases (review item 7) and on conflicting spends
(review item 8).

**Theorem 2. Status: proved in draft, under hypotheses one of which (L3) no wallet can verify.** Restated in revision 5 (L2,
L3 on the inclusion chain; L5 split); `PROOF-E2-CHECK4.md` (an AI agent) recomputed it over 22.8 million cases and
found the arithmetic right but L3 unobservable (finding 13); revision 6 says so and adds an observable form that
implies L3 under a stated network assumption. The round-8 reviewer accepted the unobservable L3 as the honest form
and found two statement defects, corrected in revision 7 (unchecked): "valid at every height" in L1, L2 and the proof
fails once the transaction has confirmed (item 6), and L5a did not require the inputs' funding outputs to exist in the
final chain (item 7). Revision 3's statement was checked by
`PROOF-E2-CHECK3.md`; the round-7 review found two defects that revision 4 kept (items 6 and 7), shown below as
negative tests. Fix one attempt: an owner transaction tx* whose
hash-path inputs form one address or a V7 group (one P, tiers M_1 .. M_n, M = max M_k), with a record for epoch e.

**Heights on the inclusion chain (revision 5).** For a time tau, let h(tau) be the height of the last block of
`C_inf` created at or before tau: the final chain's height at tau. A transaction is **valid at height s** if it would
be valid in a block of `C_inf` at height s, given the blocks of `C_inf` below s. Revision 4 wrote "a tip t" in L1 and
L2 without saying which chain, and L3 used the signer's checked view; the two can differ (item 7).

Assume:

**Eligible until first inclusion (revision 7, round-8 item 6).** A transaction tx is **eligible at height s** if
either tx is already in `C_inf` at a height < s, or tx is valid at s and pays a fee competitive for inclusion at s.
Revision 6 asked for "valid at every height" of an interval. That fails after an ordinary early confirmation: once tx
is in `C_inf` at s_0, it is invalid at every s > s_0 (its own inputs are spent, by itself), so the premise of L1 and L2
was false exactly when things go well, and the proof's claim "tx* is valid at every height of (h*, h* + C]" was false
whenever tx* confirmed before h* + C (`proof_e2_r7.out` Z5).

- **L1 (record):** an honest broadcaster (the owner or any honest relay) broadcasts the carrier transaction holding
  the record at a time tau_0 with h_0 = h(tau_0), h_0 + 1 >= eP and h_0 + C <= (e + 1) P - 1, and the carrier is
  eligible at every height of (h_0, h_0 + C] (until its first inclusion: its own inputs exist and are unspent, fee
  competitive, record space available).
- **L2 (inclusion, on `C_inf`):** if an honest party broadcasts a transaction at time tau and, for some
  h' >= h(tau), the transaction is eligible at every height of (h', h' + C], then it is in `C_inf` at a height
  <= h' + C. (Revision 6 named the fee premise, check-4 finding 12; revision 7 replaces "valid and fee-competitive at
  every height" by eligibility, which includes it until first inclusion.)
- **L3 (release, and a broadcast deadline on the inclusion chain):** the signer releases every member at one tip
  t_rel of its checked view V with (e + 1) P + M - 1 <= t_rel (W2), the record being in V at a height h_r of epoch e
  (revision 9: in the creation body body*(h_r) of V's header there, at the claimed ordinal, so the signer's inclusion
  proof is true; with a false proof L3 fails and the attempt freezes, section 4.3); an
  honest party broadcasts the spend at a time tau_b at or after the release, with h_b = h(tau_b), and

      h* + C <= (e + 2) P - 1,   where h* = max(h_b, (e + 1) P + M - 1).

  **L3 is not observable (revision 6, check-4 finding 13).** h(tau) is the height of the last block of `C_inf` created
  by tau, and that count includes blocks that exist at tau but that no honest party has seen: blocks an attacker
  mines privately and publishes later, or blocks still propagating. So no wallet can measure h_b, and checking "the
  network's height" (revision 5's advice in W2) does not establish L3. L3 is kept as a hypothesis; the theorem is
  "proved in draft under an unverified network assumption" in the following observable form.

  **Observable form.** Let h_view be the height of the best chain the broadcaster's node sees at tau_b, and let W be a
  stated bound on how far the final chain can be above it at that time: **h_b <= h_view + W** (an assumption about
  withheld and unpropagated blocks, not verifiable by the wallet and not proved here). If the wallet broadcasts only
  when

      max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1,

  then L3 holds, because h* = max(h_b, (e + 1) P + M - 1) <= max(h_view + W, (e + 1) P + M - 1). With W = 0 this is
  the "check the network's height" rule, and it can fail as soon as one block of the final chain is unseen
  (`proof_e2_r6.out` Y2, 223,020 cases: the W = 0 rule is wrong in some case for every withholding from 1 to 7 blocks;
  the rule with margin W, for W = 0 to 5, is never wrong while at most W blocks are unseen and wrong in some case with
  W + 1; this restates the validity rules as arithmetic). A miner that withholds more than W blocks of the
  final chain makes the attempt expire: a freeze, not a theft (Theorem 1 has no such condition: its bound on BAD and
  not Fork_P needs no ledger premise, and in the Fork form it holds on LP0).

  **Latency budget at the earliest release (revision 7, round-8 remark).** If the broadcaster sees the signer's tip,
  h_view = t_rel = (e + 1) P + M - 1, the observable condition reads (e + 1) P + M - 1 + W + C <= (e + 2) P - 1, that is

      W + C <= P - M.

  Largest margin W = P - M - C for the epoch lengths with the shortest windows (`proof_e2_r7.out` Z9 checks every row
  against the validity rules):

  | P | M_T | C = 1 | C = 2 | C = 3 | C = 6 |
  |---|---|---|---|---|---|
  | 6 | 3 | 2 | 1 | **0** | none |
  | 12 | 3 | 8 | 7 | **6** | 3 |
  | 12 | 6 | 5 | 4 | 3 | 0 |

  ("none": C > P - M, the condition fails even with W = 0.) At P = 6 the epoch has no room for unseen blocks when
  C = 3; a positive margin needs a larger epoch, a stronger inclusion assumption than L2, or a probabilistic network
  theorem of the form Pr[h_b > h_view + W] <= eps_lead, none of which this note provides.

  **No assumption-free observable deadline (revision 7; status: proved; the round-8 reviewer's observation).** Let
  any broadcast rule depend only on what the broadcaster sees (its view of the chain, the mempool and the messages it
  received). Then for every execution in which the rule broadcasts, there is an execution with the same visible
  history in which L1, L2, L4, L5a and L5b hold and the spend expires. *Proof.* The model's adversary mines with any
  share of the hash rate and may withhold blocks (2.3). Let it have mined privately, before tau_b, blocks of what
  becomes the final chain, on top of the visible tip (so the final chain extends the signer's view and there is no
  Fork), up to a height h_b >= (e + 2) P - C, and publish them after tau_b. Nothing it withheld is
  visible, so the visible history and the rule's decision are the same as without withholding. Blocks of `C_inf` at
  heights <= h_b were created by tau_b (a block is created after its parent), so they cannot contain the spend
  broadcast at tau_b unless the adversary chose to include it, and it does not. For every h' >= h_b the interval
  (h', h' + C] contains a height above (e + 2) P - 1, where V4 makes the spend invalid, so L2's premise fails for
  every h' >= h_b and L2 puts no obligation on inclusion: the adversary omits the spend at every remaining valid
  height and it expires. QED. So some unobservable assumption, such as h_b <= h_view + W, is necessary, not an
  artefact of the proof. The expiry is a freeze, not a theft. (`proof_e2_r7.out` Z9 runs the two executions.)

  **Signer-lag form.** If the spend is broadcast at the release and the signer's view lags the final chain by at most
  Delta blocks (h_b <= t_rel + Delta; a stated assumption on the signer's connectivity and on withholding, not proved
  and not verifiable), then t_rel + Delta + C <= (e + 2) P - 1 implies L3, because h* <= t_rel + Delta. With Delta = 0
  at the earliest release this is C <= P - M.
- **L4 (no Fork at the members):** no Fork_alpha (2.2) for every member address alpha: no release at alpha, the
  group release included, is followed by a final chain that differs from the signer's view at a height inside or
  before that release's epoch, each at the depth of alpha's own tier. CP(M_k) at every release at member k implies
  it; CP(M) alone does not (review item 7 of round 6; `proof_e2_r3.py` 6). Restricting to fresh addresses (no earlier
  release at any member) leaves only the group release in this condition.
- **L5a (validity apart from conflicts):** (i) **funding exists (revision 7, round-8 item 7):** every input of tx*,
  owner coin or other, is an output of a transaction that is in `C_inf` at a height <= h*; (ii) at every height of
  (h*, h* + C], tx* is valid apart from its hash-path rules and apart from the unspentness of its inputs: its nLockTime
  and sequence locks are satisfied, the scripts of its other inputs are valid, its weight and amounts are valid, and
  its fee meets L2's inclusion premise (competitive at those heights). Like L3, (i) is a statement about the final
  chain, which no wallet observes; a wallet makes it likely by registering only coins whose funding is deep enough
  in its view, which is a common-prefix assumption, not a proof.
- **L5b (no conflict):** no input of tx*, owner coin or other, is consumed in `C_inf` by another transaction at a
  height <= h* + C.

Theorem 2 has two conclusions of different kinds (revision 16, external review round 15): a **deterministic
inclusion**, which holds on every execution that satisfies its hypotheses, and an **authorization bound**, which is
a probability of an intersection with those hypotheses and with LP0, not a statement that holds on every execution.

**Conclusion (deterministic inclusion).** On every execution that satisfies L1 to L5b, tx* is in `C_inf` at a height
<= h* + C <= (e + 2) P - 1. This part uses no probability and no ledger premise beyond L1 to L5b themselves (L4
included): the owner's own values pass V1 to V8.

**Conclusion without L5b.** (a) *Deterministic part.* On every execution that satisfies L1 to L5a (L4 included): by
height h* + C, tx* is in `C_inf`, or some input of tx* is consumed in `C_inf` by another transaction at a height
<= h* + C. (b) *Authorization, a joint bound.* Such a consumption of an owner coin at a member address is authorised
(a hash-path spend with a released intent, for example a third party's rebuild of tx* at a lower released level, or a
fallback spend with a valid owner signature) except on an event whose intersection with the hypotheses and with LP0
(2.2) has probability at most eps_cl + Adv_fb:

    Pr[an unauthorised consumption of an owner coin at a member address, and L1 to L5a (L4 included), and LP0]
        <= Pr[an unauthorised consumption of an owner coin at a member address, and L4, and LP0] <= eps_cl + Adv_fb.

The hypotheses here are properties of the execution (L3, L4 and L5a are statements about the final chain), so they
enter as events of the intersection, not as conditions: this is not a bound on a probability conditioned on L4 or on
LP0 (2.2, "The conditional form"), and the authorization step uses only L4 and LP0 among them. With no ledger premise
the same bound holds for the union over the member addresses alpha of "an unauthorised consumption at alpha and not
Fork_P,alpha"; L4 (no Fork_alpha) gives no Fork_P,alpha only on LP0, by Lemma FP (`proof_e2_r15b.out` G2: on
revision 15's toy, 62,752 pairs outside LP0 have no Fork and Fork_P, and none inside LP0). Revisions 5 to 15's first
part wrote "except with probability eps_cl + Adv_fb" without LP0; revision 14's assumption of TD on every execution
covered that, and revision 15's restatement did not. The second part of revision 15 wrote the joint bound "under L1 to
L5a and L4", which read as a condition; revision 16 writes L4 inside the event and states the deterministic parts
separately. For a group this is **one** bound, not one per member: the per-address form of Theorem 1 (section 4) puts
the union over all member addresses inside the union of the events of 4.2 and a forgery, which are events of the one
experiment. L5a cannot be dropped (next paragraph).

**Negative tests: two for revision 4's statement (round-7 items 6 and 7), one for revision 6's (round-8 item 7).**

- **nLockTime (item 6).** P = 6, M = 3, C = 3, record in epoch e: give tx* a height nLockTime of (e + 2) P - 1, the last
  height of its window. L1 to L4 hold, no input is consumed by anyone, and the hash-path rules hold at every height of
  the window, yet tx* is valid at no height of it, so nothing confirms. Revision 4's conclusion without L5 ("tx* is in
  `C_inf`, or some input is consumed") is false; here L5a fails, so revision 5's theorem does not apply. Sim S11 runs
  it with the real validator; `proof_e2_r5.out` F5 counts it over every locktime.
- **Stale signer tip (item 7).** P = 6, M = 3, C = 3, e = 0: the spend is valid at heights 9 .. 11. The signer's
  checked view has tip 8, the earliest W2 tip, and 8 + 3 = 11 <= (e + 2) P - 1, so revision 4's L3 holds; the view
  is a prefix of the final chain (no Fork), but the final chain is at height 20 when the spend is broadcast. The spend
  is valid at no height above 20 and expires. Here h* = 20 and h* + C = 23 > 11, so revision 5's L3 fails. Sim S12
  runs it with the real validator; `proof_e2_r5.out` F6 shows over 2,548,882 (P, tier, C, t_rel, h_b) cases that
  revision 4's condition is wrong in 184,585 and revision 5's in none, and that the signer-lag form is sufficient (it
  restates the rules as arithmetic, so it shows the counterexample is real, not that the proof is right).
- **Shallow fork removes the funding (round-8 item 7, the reviewer's counterexample).** P = 6, M = 3, C = 3, record
  of epoch e = 3 confirmed at height 18. The transaction that creates the owner coin op is first seen in epoch e + 1,
  at height 24, in the chain the signer checks and the broadcaster sees; the signer releases at the earliest tip 26.
  A fork of the final chain from height 24 (above (e + 1) P - 1 = 23, so no Fork_alpha: the final chain and the
  signer's view agree at every height of epoch e and below) drops the funding transaction, and nobody re-mines it.
  Nobody consumes op (L5b holds), and L1 to L4 and revision 6's L5a (locks, other scripts, weight, fee) hold; yet the
  spend's input does not exist in the final chain, so it is valid at no height. Revision 7's L5a (i) fails here, so
  the theorem does not apply. Control: with the funding transaction at height 17 (below the record and the fork point),
  the spend is valid at every one of the C heights after the release. Sim S13 runs both with the real validator.

*Proof.* L1 and L2 are what make L3's premise reachable: the carrier is eligible on (h_0, h_0 + C], so by L2 it is in
`C_inf` by height h_0 + C <= (e + 1) P - 1, inside epoch e, where the signer can see it. The record's place in the final
chain comes from L3 and L4, not from L2. By L3 the record is in V(t_rel) at a height h_r of epoch e, with
h_r <= (e + 1) P - 1 <= t_rel - M. By L4 there is no Fork_alpha for the group release at any member alpha, so `C_inf`
agrees with V(t_rel) at every height <= (e + 1) P - 1, and holds the same record at the same (h_r, ord). W2 holds for
every member (M_k <= M). By V4 for every member, tx* passes its hash-path rules at every height of
[(e + 1) P + M, (e + 2) P - 1], which contains (h*, h* + C] because h* >= (e + 1) P + M - 1 and h* + C <= (e + 2) P - 1
(L3). Take s in (h*, h* + C]. If tx* is in `C_inf` below s, it is eligible at s by definition. Otherwise its inputs
exist below s (L5a (i), since s > h*), none is consumed below s (L5b, and tx* itself is not there), its other rules
hold (L5a (ii)), and it passes its hash-path rules at s, so it is valid and fee-competitive at s: eligible. So tx* is
eligible at every height of (h*, h* + C] (revision 6 claimed "valid at every height", false once tx* has
confirmed); since h* >= h_b = h(tau_b), L2 applies with h' = h* and puts tx* in `C_inf` by h* + C. Without L5b: if no input of tx* is consumed in `C_inf` by another
transaction at a height <= h* + C, the same argument applies; otherwise some input is consumed there. If that input
is an owner coin at a member address alpha, L4 gives no Fork_alpha, which on LP0 is no Fork_P,alpha (Lemma FP); Theorem
1 in its per-address form (section 4: BAD at a coin of alpha and not Fork_P,alpha lies in the events of 4.2 and a
forgery) then says that, on LP0, the consuming transaction is not BAD outside those events, i.e. it is an authorised
hash-path spend or a fallback spend with the owner's signature. Those events have total probability at most
eps_cl + Adv_fb whatever the number of members, so an unauthorised consumption at a member address together with L4
and LP0 has probability at most eps_cl + Adv_fb (an intersection of events; revision 16 names L4 in it). The inclusion
part above used L1 to L5b, or L1 to L5a for the dichotomy, on each execution and no probability. QED.

Checks: `proof_e2_r6.py` Y2 (revision 6: the observable form with margin W against withheld blocks);
`proof_e2_r3.py` 5 (every allowed P, tier, C and release tip, with the inclusion chain at the signer's tip:
the spend survives an omitting adversary iff t_rel + C <= (e + 2) P - 1, 0 mismatches in 80,946 cases; at the earliest
release the condition is C <= P - M); `proof_e2_r5.py` F5 and F6 (revision 5: nLockTime, and the inclusion height h_b
free); `proof_e2_sim.py` S8 (one address), S9 (a same-P group with mixed tiers: valid exactly from (e + 1) P + max M_T
to (e + 2) P - 1), S10 (late release), S11 (nLockTime beyond the window), S12 (stale signer tip), all with the real
validator; S13 (revision 7: a shallow fork above the released epoch removes the funding transaction; negative test for
revision 6's L5a); `proof_e2_r7.py` Z5 (eligibility after an early confirmation) and Z9 (latency table and the two
executions with one visible history).

**Why one P per group.** With different P the members' windows intersect only for records in the last P_small
blocks of a P_big epoch, and for 21 of the 41 allowed mixed pairs never (`proof_e2_lemmas.py` GRP,
`proof_e2_check.py` X4). Such a record would usually be a dead attempt from the start, so V7 forbids it.

**Freeze only, and its limits (revision 3, review item 12).** Without L1 to L5b (a host that withholds, censorship
longer than the window, the record pushed into the next epoch, a late release), Theorem 1 still holds (under premise TD,
or TV with CB; 2.2) with no
condition on censorship: the coin stays unspent, or is spent with an authorised intent. That is a freeze, with
these limits:
- **Attempts expire.** An attempt dies at (e + 2) P - 1 (W5), whatever the reason. The 288-block retention is
  compatible with the window (2P - 1 <= 287 for P <= 144, Lemma Ret) but does not extend it.
- **Retries are finite.** A later attempt in an epoch above the released counter uses a key that no earlier release
  reveals (Lemma K(a), in both variants: an epoch is computable only after a release of that epoch or a later one), so
  the host's knowledge gives nothing, and it succeeds once L1 to L5b hold for it. But an
  address has L epochs (from e_0 to e_0 + L - 1: 43 days at P = 6, Lambda = 1, to 1,023 days at P = 144); once they
  are used up, or if the experiment's horizon ends first, only the fallback leaves remain. A censor that outlasts the
  hash path's lifetime forces the fallback leaf.
- **A censoring majority is not only a censor.** With a majority of the hash rate it can also reorganise: a fork of
  depth >= M_T + 1 into a released epoch is the excluded event Fork, under which Theorem 1 says nothing. "Freeze, not
  theft" holds only while Fork_P does not occur; in the Fork form, only while Fork does not occur and LP0 holds (TD's
  condition or TV with local CB, height by height; 2.2, Lemma FP), which concerns when honest verdicts become public,
  and so what a censor acts on.
- With signatures a censoring majority also freezes, so E2 matches signatures for censorship without reorganisation.
- **Record space as a censorship vector:** R_max makes record bytes scarce, so a fee-paying spammer without hash power
  can delay records by filling R_max in every block of an epoch, about 65.5 kvB of witness-weight record bytes per
  block. That is a freeze, priced at those fees; L1 and L2 absorb it.

Windows of P - M heights at the earliest release (`proof_e2_bounds.out` 8): 3 blocks at P = 6, M = 3; 124 at P = 144,
M = 20; 44 at P = 144, M = 100. A short window means more re-registrations under fee spikes (the ladder helps), and
a release later than the earliest tip shortens it further, as does a broadcast made when the final chain is
already above the signer's tip (L3 counts from h* = max(h_b, (e + 1) P + M - 1)), and a margin W for unseen blocks
shortens it by W more (W + C <= P - M at the earliest release, the table above).

**Estimate of the excluded event, not a theorem.** An attacker that learns the key at release must mine, after
the release, a block at a height of epoch e and then outrun the honest chain from at least M_T + 1 blocks
behind; pre-mining stops at height (e + 1) P - 2, because every later block of its fork must come after its
record. With Nakamoto's idealised race (no selfish mining, ties to the attacker) the success probability is about
(a / (1 - a))^(M_T + 1) for hash share a: 2.7e-3 at M_T = 6, a = 0.30; 1.5e-2 at M_T = 20, a = 0.45;
1.6e-9 at M_T = 100, a = 0.45 (`proof_e2_bounds.out` 7). **This estimate covers reorganisation only.** For an
eclipse, W2's header rule makes the attacker show the signer at least M_T + 1 blocks past the record that meet the
consensus targets; it does not prove that the attacker is M_T blocks ahead of the honest network: the shown branch
may fork before the record, a retarget boundary between the checkpoint and the tip lets chosen timestamps lower the
targets, and the honest chain's progress during the eclipse is invisible to the signer. The price of an eclipse
under the rule is not computed. Without the rule an eclipse would be almost free.
Whether that price is acceptable is the economic question of `vault_record_fixes.md` 4.1, outside this note.

## 7. Specific threats (corollaries of Theorems 1 and 2)

Every "no theft" below rests on Theorem 1 in its revision-15 form: with no ledger premise it excludes Fork_P, and
with Fork excluded it holds on the event LP0 (TD's condition or TV with local CB, height by height; Lemma FP, 2.2).
LP0 concerns when honest verdicts become public, which is exactly what a withholding or delaying adversary acts on; its
failure is charged with Fork (Pr[BAD] <= B(Q) + Pr[Fork or not LP0], not bounded). The "freeze" halves rest on
Theorem 2's first conclusion, which uses no probability; its conclusion without L5b uses Theorem 1 and holds jointly
with LP0 (section 6). (Revision 14's second part said the no-theft statements assume TD or TV with CB on every
execution; second part of revision 15, internal check 11 finding 5.)

- **Copied records.** A copy in the same epoch has the same commitment, hence the same intent: harmless. A copy
  in another epoch is checked with that epoch's key and epoch field, so it opens only through B_rec. Front-running a
  record or delaying it into the next epoch is a freeze (W2 checks the epoch). Sim S6.
- **Withholding host.** The host is an adversary that learns the release: Theorem 1 applies (no theft outside Fork_P; outside
  Fork on LP0), Theorem 2
  (freeze until the owner re-registers with another broadcaster). Sim S2 (two releases, every fork depth), S8.
- **Preimage of a released value.** After a release, a second preimage of the released g at the next position
  opens the next epoch while it is open (no reorg). Classically it is the event B_out (m q_F 2^-n); quantumly it is a
  Grover search at one tweak, about 2^(n/2) (section 5.4), bounded by the term 8 (Q + 1)^2 m 2^-n of
  `PROOF-E2-QROM.md` (event (b); proved in draft, AI-checked once).
- **Address reuse.** Keys are separated by address and epoch, not by coin: coins at one address share keys and
  tier, the address is the disclosure unit, and the outpoint is bound only in the record. A coin arriving after a release has records only in
  computable epochs, all of them sealed at the release (they are <= the released epoch), or in later epochs,
  whose keys are not computable: Theorem 1 covers it, with no maturity rule and no sweep window. The cost is W4:
  a release opens every owner record of that (address, epoch). Shared keys with per-coin waits would be unsafe
  (sim S5: depth 2 instead of 4); the tier rule fixes it.
- **Epoch-boundary races.** A record mined outside its keyed epoch is inert, because both kappa and e enter the
  commitment (sim S6). A reorg that moves the owner's record across the boundary invalidates the owner's spend
  (liveness only); an attacker record in epoch e after a release needs Fork. A spend outside
  [(e + 1) P + M_T, (e + 2) P - 1] is invalid. Releases at the window's edges are covered by Lemma T for every
  tip allowed by W2.
- **Multi-target over all coins.** Chain steps, keys and record members are tweaked by salt, position and
  epoch, so the hiding terms carry m <= 2, not N_A (`proof_e2_lemmas.py` K2 for chains, K3 for keys). Records
  carry 64 N_e per query (40 bytes absorb it). The tree term carries N_T and is inherited.
- **Groups.** One P per group (V7); each member is protected by its own tier; theft of a member needs a fork
  into its released epoch (sim S9). For liveness, an earlier lower-tier release at a member address is protected
  only by its own tier, not by the group's maximum (Theorem 2, L4), and an authorised conflicting spend of one input
  stops the group transaction without a theft (Theorem 2 without L5b; one global bound, not one per member).
- **Late release.** A release at a tip later than the earliest W2 allows is safe but can expire (section 6, sim S10).
- **Stale signer, nLockTime.** A signer whose view lags the network can release in time on its own tip after the
  window has passed on the network; the spend then expires (a freeze, sim S12). A transaction whose nLockTime or
  sequence locks fall outside the window never confirms, with no input consumed (sim S11); Theorem 2 excludes it by
  L5a.
- **Self-carry.** Binding the carried record in the annex defeats stripping but makes it a forward dependency (W8).
- **Classical leaf in the tree.** Excluded by W7; with one, a discrete-log adversary spends the coin as soon as
  the leaf's key is exposed, whatever E2 does.
- **Eclipse.** With cheap headers it would be the cheapest theft; W2's header rule excludes that. With
  real-difficulty headers it is part of Fork, and its price is not computed (section 2.2, section 6).
- **Record-space spam.** A freeze (section 6).
- **False inclusion proof (revision 9).** A signer shown a valid header chain with a false proof of its own record's
  inclusion releases anyway. No theft follows (Theorem 1 never uses the proof; the targets of Lemma C come from the
  creation bodies); the owner's spend fails its pointer, the epoch is burnt, and repeated, such proofs can use up the
  address's L epochs and force the fallback. A content-binding failure under a checked header is part of Fork.
- **Recovery rebasing (revision 9, round 9).** A restored wallet that rebuilds an old address's t, B, sigma and chains
  and gives them a new birth epoch e_0' publishes a key that an earlier release already exposed
  (kappa_new = SH("SE2/key", sigma || le24(e_0') || g_1, n_v) in the single-chain variant): theft with no reorg.
  Excluded by premise DESC (section 3). **Round 10:** a restored wallet that adopts an attacker-funded program built
  from its public B and G with an earlier birth epoch is the same failure, and the scan of `PROOF-E2-E2E.md` revision
  4 does not prevent it; DESC must be discharged by that note's recovery theorem. Birth binding (section 3) makes
  both programs underivable by an honest wallet, and that note proves in draft (Theorem RC, revision 7, after round 12 found revision 6's mass step wrong) that its scan
  binds only issued descriptors, except on an event Spoof whose bound is about 2^-161 (I) / 2^-137 (II) at Q = 1 and
  ≈ 2^-30 / 2^-22 at Q = 2^128 (revision 5's 2^-222.5 / 2^-214.5 at Q = 1 is withdrawn as an unconditional bound).
- **Pointer.** Absolute: one witness is valid at all P - M_T heights of the window (124 at P = 144, M_T = 20);
  the relative pointer of E2 was valid at one height (sim S7).

## 8. Parameter conditions

| Condition | Where used | Holds (`proof_e2_bounds.out` 1; `proof_e2_r3.out`) |
|---|---|---|
| Spend window inside epoch e + 1 (D = 1) | Lemma T, case A2 | by V4 |
| M_T <= P - 3 | non-empty window, Theorem 2 | 11 allowed (P, T) pairs |
| M(val) <= M_T | Fork depth >= M(val) + 1 | V2 |
| one P per group; window P - max M_T >= 3 | Theorem 2 for groups | V7; 3 to 44 blocks at the largest tier |
| 2P - 1 <= 288 | Lemma Ret | max 287 |
| (L - i) + q(i, j) <= S_max = 1,024 | validation budget | 1,024 and 1,021 |
| chain step: one SHA-256 compression (n_v = 32) or one Keccak-f (n_v = 40) | E2-D | 52 bytes <= 55; 66 bytes < 136 |
| 6,553 records per block < 2^16 | 2-byte ordinal | yes |
| commitment 40 bytes, 64 N_e <= 2^25.85 | Lemma C, B_rec | 64 q_c N_e 2^-320 |
| every header of V(tau_g) at a height of the epoch paired with the body of a valid block published before tau_g (premise AV at those heights; otherwise Fork) | Lemma C's T*(X), 4.3 step 6 (revision 9; revision 11) | not observable by the signer; part of the excluded event Fork (2.2) |
| AV (pre-release body availability) and CB (content binding) | Fact F2 only: under both, Fork is a header divergence at depth >= M_T + 1 (reorganisation or eclipse); the theorems do not use them (revision 11) | ledger assumptions, not bounded here; CB rests on Bitcoin's 256-bit Merkle commitment and its consensus rules |
| TD (transcript determination of body*, revision 14): before each relevant opening, a public positive verdict on the selected body and negative verdicts on every earlier published candidate under that header, on the recursively established prefix; deterministic publication order; placeholders established by negative verdicts, by absence of candidates, or above a placeholder | Lemma C's T*(X), 4.2 item 6 (B_rec), 4.3 step 6; `PROOF-E2-QROM.md` 5.2 (c), hypothesis S4'; Theorems 1, 1-Q and 1-Q' are conditional on it | premise on the ledger and the honest validators, not observable by the signer, not bounded; TV and AVT do not imply it (external review round 13; `proof_e2_r14.out` D1 to D3); its charge as an event (a stopped experiment) is open |
| no derivation label reassigned to a different address or creation descriptor (premise DESC, revision 11 wording) | assumption on secrets (section 3), every bound | discharged in draft by Theorem RC of `PROOF-E2-E2E.md` revision 7 (birth binding RC0, RC1, RC3, RC4, A_dev; off Spoof; quantitative part rebuilt after rounds 11 and 12); revision 4's scan does not (round 10); `proof_e2_r9.out` N7 |
| birth binding, if adopted: BB1 (independent labels), BB2 (no grinding over descriptors), BB-W9 (no cross-slot salt rejection), caps on creation slots | Lemma BCP (section 3); every bound with N_A = slots; Lambda or variant at creation: N_A, N_T', J times sh; design B (RC0) with Lambda and variant in the birth: the pre-sampled counts (J <= N_A N_beta (L + K), m N_beta per tweak, Spoof) | wallet rules; `proof_e2_r11.out` B2 to B8 |
| key input tweaked by (sigma, e) | B_hit on keys (4.2) | 1.3, V6 |
| depth exactly 1, post-quantum leaves only under B | salt, Lemma M, BAD(iii) | V1, V5, W7 |
| literal S in the witness (format O) or a dedicated program (format D) | validity under BIP-360; Lemma M | 1.5; `proof_e2_r3.out` 1 |
| salts unique per wallet, m <= 2 per tweak before the causal salt stop | 4.2 (items 3 to 5 on the prefix before T_salt, revision 7) | wallet rule W9 and premise R (revision 8: distinct inputs, owner-side choice; revision 9: shown for the F3 leaf B = Leaf40(0xC8, P \|\| R_fb) from the independence of the root domain); N_A^3 2^-257 with N_A the sum of per-wallet caps fixed at setup |
| W2 release window, checked view, header rule | Fork definition | wallet rule |
| t_alpha independent and uniform (seed guessing excluded) | assumption on secrets | W6; end to end, 320-bit QW1 roots (W6', `PROOF-E2-E2E.md` 2 and Lemma W) |
| max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1 on the inclusion chain (not observable); observable form max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1 under the unverifiable assumption h_b <= h_view + W; or t_rel + Delta + C <= (e + 2) P - 1 with a stated signer lag Delta (C <= P - max M_T at the earliest release, Delta = W = 0) | Theorem 2 only (L3, revisions 5 and 6) | 3 to 141 blocks at the earliest release, less W (W + C <= P - M, revision 7); `proof_e2_r5.out` F6, `proof_e2_r6.out` Y2, `proof_e2_r7.out` Z9 |
| every input's funding output in `C_inf` at a height <= h*; eligibility until first inclusion | Theorem 2 only (L5a (i), L1, L2; revision 7) | not observable (final chain); sim S13, `proof_e2_r7.out` Z5 |
| the wallet's choices read no hidden value | Fact D, every item of 4.2 | wallet rule W10 (revision 6); `proof_e2_r6.out` Y1 |
| tx* valid apart from conflicts on (h*, h* + C] (nLockTime, sequence locks, fee) | Theorem 2 only (L5a, revision 5) | wallet; `proof_e2_r5.out` F5, sim S11 |
| salt generation policy W9 | 4.2 item 1 (N_A^3 2^-257, not N_T'^3) | wallet rule; `proof_e2_r5.out` F4 |
| no Fork at every release at a member address | Theorem 2 only (L4) | CP(M_T) per release, not CP(max M_T) |
| tree width b = 320 (format D40) | any 128-bit post-quantum claim (5.5) | 2^136.5 at N_T = 2^44 (bound crossover) |
| n_v = 40 | any 128-bit post-quantum claim (5.4) | chain preimage about 2^160 |

**Costs** (`proof_e2_r3.out` 2, 2b; table in 1.5.4). At n_v = 40, per hash-path input: format O 92.50 vB (two chains)
or 72.50 (single chain), D32 72.25 or 62.25, D40 74.25 or 64.25; ladder +1.5 vB per transaction. With batch-100
registration, 1 input and 2 outputs: O 203.07 vB (+31.9 % over P2TR's 154) or 183.07 (+18.9 %); D40 200.82 (+30.4 %)
or 190.82 (+23.9 %), 201.07 and 191.07 after whole-vB rounding. At n_v = 32: O 84.50 or 68.50 per input, 195.07 or
179.07 per payment. Revision 2's figures (68.25 and 72.25 per input) are the D32 rows. Worst-case block, two chains:
format O, n_v = 32: 11,834 hash-path inputs, 12.2 M SHA-256 compressions (0.61 s at 50 ns, 2.4 s at 200 ns per
compression); format O, n_v = 40: 10,810 inputs, 11.1 M Keccak-f permutations (1.1 s at 100 ns, 4.4 s at 400 ns);
D40, n_v = 40: 13,468 inputs, 13.8 M permutations (1.4 s to 5.5 s). All per-call costs assumed, not measured.
Hash-path lifetime: 43 days at P = 6 to 1,023 days at P = 144 (Lambda = 1).

## 9. What this does and does not say

- It is a statement about the final chain under an explicit excluded event. Since revision 15 (external review round
  14) that event is the internal Fork_P (2.2): the theorems bound Pr[BAD and not Fork_P] with no ledger premise, and
  so Pr[BAD and not Fork and LP], where LP is the ledger premise set (TD, or TV with CB, height by height, with AV;
  Lemma FP). They do not bound Pr[BAD | not Fork] or Pr[BAD] (2.2, revision 12); for positive Pr[not Fork] they give
  only Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork] (2.2, revision 16), because not Fork,
  even with perfect agreement of the final chain, can coexist with a late verdict. Revision 14 assumed a premise that
  fixes body* from the pre-opening transcript (TD, or TV with CB) on every execution; that is the case LP always
  holds. It does not bound the probability of Fork; that depends on
  hash-rate distribution, the signer's header checks and incentives. An unconditional form would use Fork contained
  in the listed ledger failures (common prefix per tier, eclipse, AV, CB) and a term for that premise:
  Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TD], or the same with Pr[not TV] in place of Pr[not TD]
  (2.2, revision 14 and its second part; revision 13's TV and AVT forms rested on a derivation that round 13 showed
  false, and the Pr[not TV] form is valid only because CB is charged with it). None is bounded. Revision 14 said both
  forms need the stopped-experiment proof; since revision 15 they follow by inclusion, as unions of events
  (Pr[BAD] <= B(Q) + Pr[Fork or not LP0], 2.2), and only the ledger bounds themselves are open.
  Reorg theft is inherent to any signature-free reveal (Dryja: "reorgs can steal coins"); E2 moves it to "a fork
  into the closed epoch, at least M_T + 1 blocks deep". The price of an eclipse under W2's header rule is not
  computed, and the rule alone does not show that an eclipsing attacker out-mined the honest network.
- It covers exactly the design of section 1 (formats O, D32 and D40, both value profiles, both chain variants),
  except that format D's post-quantum leaves are not specified. It does not cover E2 as written in
  `vault_record_fixes.md` (relative pointer, D > 1, SHAKE steps of 32 bytes with 2,048 steps, per-coin wait, no salt
  in members, untweaked keys), nor `spec.md`'s optional classical leaf, nor revision 2's reconstruction witness inside
  P2MR, which BIP-360 rejects; sim S3 and S5 and `proof_e2_check.py` X2 show three of the source differences are
  exploitable.
- **Quantum.** Theorem 1 is classical. The quantum statements, Theorem 1-Q (SP) and Theorem 1-Q' (AC) of
  `PROOF-E2-QROM.md`, were rewritten after the round-7 review refuted the exact-independence lemmas they used
  (section 5), and are proved in draft, checked once by an AI agent, not by a human. Their displayed bound, with Fork
  excluded and Adv_fb^Q a parameter, puts format D40 with n_v = 40 below Q 2^-128 for every 1 <= Q <= 2^128; no
  deployment is established at 128 bits end to end; format O cannot reach it because of the 256-bit tree (about 2^110
  at 2^36 nodes) (section 5.5).
- **Liveness timing is measured on the inclusion chain** (revision 5): a stale signer can meet a deadline on its own
  view while the window has already passed on the network (section 6). The inclusion-chain height is not observable
  (revision 6), so Theorem 2 holds under a network assumption that the wallet cannot check: a bound W on the final
  chain's blocks that the broadcaster has not seen.
- Population: every figure states its budget (N_A, N_T', N_I). The salt term assumes the generation policy W9; without
  it the term must be counted over tree candidates (2^-125 at N_T' = 2^44). The constant terms (salt 2^-161 or 2^-137,
  owner-value collisions) are included in totals.
- Seed guessing is excluded: with a 256-bit seed (W6) a single wallet is about as hard as a 2^128 Grover search,
  and with an untweaked derivation the attack is multi-target over wallets (about 2^112 at 2^32 wallets); at
  n_v = 40 it is the weakest point of the key material. In the round-8 reviewer's wording: "Untweaked deterministic
  wallet generation can admit multi-target seed search. We budget that attack for the specified generation function
  rather than relying on a single-wallet estimate." (Revision 6 said every hierarchical wallet has this term; too
  broad, since wallet-specific public tweaks change the target count.) The budget, the 320-bit recommendation (W6')
  and the fallback-key analysis are in `PROOF-E2-E2E.md`: with 256 bits the composed bound fails the criterion even
  with a public tweak; with 320-bit roots it meets it.
- Liveness is conditional: release deadline, no conflicting spend, funding outputs in the final chain, no Fork at
  any member's release; retries are bounded by the address's L epochs and the horizon (section 6). No deadline that a
  wallet can check is sufficient without a network assumption (section 6, revision 7), and at P = 6 with C = 3 the
  observable form leaves no margin for unseen blocks.
- **Record inclusion and recovery (revision 9; revision 11).** Theorem 1 does not use the signer's record-inclusion
  proof, and its record targets come from the valid published bodies of the checked headers; a false proof is a freeze
  that burns epochs. Fork keeps every valid body divergence under a checked header and every checked header whose valid
  body was not published before the release, so Bitcoin's content binding (CB) and body availability (AV) are inside
  the excluded event, not assumed away; only under both is Fork a reorganisation or an eclipse (Fact F2). The theorems
  also assume premise DESC (no derivation label reassigned to a different address or descriptor); without it a
  restored wallet can publish an exposed key (section 3); `PROOF-E2-E2E.md` revision 5 discharges it in draft for
  its recovery procedure (Theorem RC, off Spoof), and that procedure recovers only coins still inside their address's
  delayed-path window (42.6 days at Lambda = 1, P = 6). The window is a necessary age condition only (liveness after a
  restore is open), and RC8's half window holds only for coins that met its age invariant at the loss: late deposits
  and reorganised sweeps can violate it (revision 13).
- Nothing about the fallback leaves beyond their forgery advantage, about relay policy, pinning through children,
  fee markets, privacy (a spend links to its record and carrier), or implementation. Self-carry (W8) and the carrier
  cost model are outside the theorems.
- Not a proof that every constant-success attack needs a given number of operations: the bounds are upper bounds
  on success probability for a given number of oracle calls.

## 10. Prior work and credit

- **TESLA** (Perrig, Canetti, Tygar and Song, IEEE S&P 2000; RFC 4082): one-way key chains, keys tied to time
  intervals and disclosed after a delay, receivers accept only what provably arrived before disclosure. E2 is that
  condition with block height as the clock; the chain itself supplies the "arrived before" proof.
- **Guy Fawkes protocol** (Anderson, Bergadano, Crispo, Lee, Manifavas and Needham, 1998); Lamport hash chains
  (1981); PayWord (Rivest and Shamir, 1996).
- **FawkesCoin** (Bonneau and Miller, SPW 2014): commit-delay-reveal spending, attempt chains, reorg theft.
- **Ruffing** (bitcoin-dev, 2018): commitments keyed by the hidden key. **Dryja**, Lifeboat (2025): the
  commit/reveal index and "reorgs can steal coins". **DropKick** (conduition, 2026), **Wandersleb** (2025),
  **Habovstiak and Nagaev** (2025), **Ilie, Knottenbelt and Stewart** (2019, per-risk delays, close to the tiers).
- **Aronesty / simul** (Delving Bitcoin t/2168, 2025-12, and bitcoindev 2026-02) and **BIP-345** (O'Beirne and
  Sanders): moving the coin instead of recording; relevant to the sponsor question, not used here.
- **Two hash chains in opposite directions** so that a disclosed pair opens exactly one interval: a known
  key-management idea (dual or two-way hash chains for time-bound keys). We have not traced the first source and
  claim nothing for it.
- **Tools:** Bennett, Bernstein, Brassard and Vazirani (1997), the hybrid argument and Grover optimality;
  Unruh (2014, J. ACM 2015), one-way to hiding, whose hybrid form Lemma H follows; Ambainis, Hamburg and Unruh
  (CRYPTO 2019), semi-classical one-way to hiding, used in revision 1 and replaced here; Zhandry, "Secure
  identity-based encryption in the quantum random oracle model" (CRYPTO 2012), the Bernoulli distinguishing bound
  behind Lemma S; Zhandry, "How to Construct Quantum Random Functions" (FOCS 2012; ECCC TR12-140), Theorem 7.3 and
  Corollary 7.5 (small-range distributions); Zhandry, "A note on the quantum collision and set equality problems"
  (QIC 15, 2015; arXiv 1312.1027), Theorem 3.1, the quantum collision bound behind the intent term; Hulsing,
  Rijneveld and Song (PKC 2016), tweaked hashing against multi-target attacks and the marked-search form of
  Zhandry's bound; Zhandry (CRYPTO 2019), compressed oracle, and Chung, Fehr, Huang and Liao (2021), per-query
  progress bounds, an alternative route suggested by the checker and the review for the repair, not used here;
  Garay, Kiayias and Leonardos (EUROCRYPT 2015), common prefix; Bellare and Rogaway (EUROCRYPT 2006), code-based
  game playing and the fundamental lemma used in section 4.1.
- **Bitcoin specifications:** BIP-141 (witness programs of 2 to 40 bytes, unknown versions anyone-can-spend),
  BIP-341 and BIP-342 (leaf hashing, unknown leaf versions), BIP-360 (P2MR: root check over the literal leaf script
  before leaf-version rules), which formats O and D follow (section 1.5).
- **Project sources:** E2 is the design of `vault_record_fixes.md` section 3; E2-P, E2-S, E2-D and self-carry are
  from `vault_redteam.md`; the shared-key point across coin values is an external reviewer's; the findings
  fixed in revision 2 are from `PROOF-E2-CHECK.md`; those fixed in revision 3 are from the round-6 external review
  (`REVIEW-R6.md`), including the BIP-360 incompatibility, the counterexamples to Claim Q2.1 and to revision 2's
  Theorem 2, the cost table, the tree-width analysis and the hypotheses of Lemmas H and S. From the round-9 review
  (`REVIEW-R9.md`), credited to that reviewer: the route that defines record targets from the actual block bodies of
  the authenticated headers (Lemma C, revision 9) and the warning that "only freezes" is intent safety and must not
  narrow Fork; the recovery rebasing attack (premise DESC); the precise root-domain independence for the F3 leaf and
  the warning against the general subtree sentence (4.2 item 1); and the correction of the published form of
  Zhandry's collision bound (section 5).

New here, to our knowledge: the written classical proof for this exact profile, the consensus conditions it needs
(D = 1, the address-bound tier, tweaked keys, one P per group, the literal script in a BIP-360 witness) with
counterexamples or checks showing each is needed, the tweaked record members, and the staged form of the
marked-search bound (Lemma S), a direct consequence of Zhandry's bound.

## 11. Checks run

**Revision 15 (external review round 14).** New: `proof_e2_r15.py`, output `proof_e2_r15.out`, byte-identical on a
second `python3 -I -B` run (F1 to F7): F1 freezing (an exact two-height toy ledger, 247,360 runs and 742,080 run and
final-chain pairs: a TD run where the procedure read at a later opening differs from body*, with Fork and not Fork_U
and an A2 failure; 17,504 TD runs with the unfrozen procedure wrong, none with AV); F2 Lemma FP on the toy (P_rho =
body* on all 67,960 LP0 runs, Fork_P = Fork on every final chain); F3 the two events off LP0 (both directions, round 13's
A/B example); F4 the extraction A2, B1, B2 for Fork_P on every pair, and truncation (|T_P| capped on all 266,256
transcripts of a masked-verdict toy, the untruncated set above the cap on 62,208); F5 the BAD(iii) scope; F6 N_e,
64 N_e, the record terms and the content-binding crossover quoted in section 12; F7 the text of the notes. The toys
show where the arguments hold, not that any ledger satisfies TD, TV, CB or AV. Every earlier `proof_e2_*.py` whose
output is quoted here was re-run after these edits (section 14.16).

**Revision 14, second part (tenth internal check).** New: `proof_e2_r14b.py`, 6 of 6 checks, output
`proof_e2_r14b.out`, byte-identical on a second `python3 -I -B` run: E1 premise TV with CB against TD (procedure P
on the 45,657-run two-height toy ledger and a 493-run three-candidate toy: right on every TD run, every TV-and-CB run
and every height-by-height mixture; with TV, wrong only on CB failures; TD and AV imply TV); E2 the prefix route for a
repeated seed in the uncapped run, and the X1 toy at K = 8 and K = 56; E3 the evaluation point x = 13 against the
minimiser x* = 13.435213074; E4 the domain constants of the mass bound; E5 every figure of the final status; E6 the
text of the three notes (the TD condition where check 10 found it missing, the replaced passages gone, no claim of
human review). The toys show where the arguments hold, not that any ledger satisfies TD, TV or CB. Reruns of every
`proof_e2_*.py` after these edits, and their differences from the saved outputs: `PROOF-E2-E2E.md` section 21.

**Revision 14 (external review round 13).** New: `proof_e2_r14.py`, 7 of 7 checks, output `proof_e2_r14.out`,
byte-identical on a second `python3 -I -B` run: D1 the reviewer's A/B example, exact (TV, AVT and AV true, no Fork,
identical pre-opening transcripts, body* A or B; TD fails; with A's verdict public TD fixes body*); D2 a toy target
search, exhaustive over strategies (with k earlier candidates whose verdicts come after the opening the largest target
probability is (k + 1)/R, at most 1/R on TD runs); D3 TD on a two-height toy ledger (45,657 runs: the transcript-only
procedure is right on every one of the 9,991 TD runs; 681 transcripts with TV and AVT and two values of body*; the
prefix clause and the tie rule each needed; TD and AV imply AVT; placeholders); D4 rule R4's settlement depth; D5
BAD(iii) inside Forge^acc, strictly; D6 the round-13 figures quoted in this revision, recomputed at 100 digits; D7 the
text of this note and the TD pointer in `PROOF-E2-QROM.md` 5.2 (c). D1 to D5 are toys: they show the example is real
and that TD fixes body* on the toy, not that any ledger satisfies TD. `proof_e2_r13.out` R3's "BAD(iii) at acceptance
equals Forge^acc" holds only in its model, where every accepted spend is in the final chain (2.4). Reruns after this
revision: `proof_e2_e2e8.py` 7 of 7 (output unchanged); `proof_e2_r13.py` 7 of 8 and `proof_e2_r13b.py` 5 of 6, each
failing only its text check of revision 13 (R6 asks for the status line "revision 13"; T6 asks the open list for an
external check of `PROOF-E2-E2E.md` revision 7, which round 13 has since examined; the open list now asks for revision
8). Their mathematical checks print the same lines as before. Those scripts are kept unchanged as the record of
revision 13.

**Revision 13, second part (ninth internal check).** New: `proof_e2_r13b.py`, 6 of 6 checks, output
`proof_e2_r13b.out`, byte-identical on a second `python3 -I -B` run: T1 the TB charge (eps_TB, checked against the
exact probability on six small populations); T2 the recovery figures with eps_TB added (no digit moves); T3 Coinc'
inside B_treeown+ or not Good'; T4 an unheld slot uniform for V in Good' only; T5 the N_X rule; T6 the text of the
three notes, including the citations corrected here. Reruns of every `proof_e2_*.py`: `PROOF-E2-E2E.md` section 19.

**Revision 13 (external review round 12).** New: `proof_e2_r13.py`, 8 of 8 checks, output `proof_e2_r13.out`,
byte-identical on a second `python3 -I` run: R1 rule R3 on a toy ledger with two successive reorganisations (an
eviction is not final: 22,902 second reorganisations restore eligibility, 2,310 after a missing record or funding
output and 20,592 after an expiry; no inclusion outside the window; the re-evaluation equals the per-branch verdict;
13,932 inclusions of the old spend after a later epoch's release, all Fork for that release); R2 the ledger wording
(Fork inside CPF or not AV or not CB on 120 runs, the reverse direction false, TV independent of not Fork, AV and CB,
the separate and combined charges, uniform CP(min M_T) strictly stronger in 95 of 1,950 two-release cases); R3 BAD(iii)
equal to Forge^acc on 3,030 event sequences; R4 Theorem F's monotonicity, stopping time and figures; R5 the recovery
margins and RC8's age invariant; R6 the text of the notes. The earlier reorganisation script (`proof_e2_r12.py` H5)
never says "dead", but it tests one reorganisation only, so it could not see a later branch restore eligibility; it is
kept unchanged as the record of revision 12, and R1 extends it.

**Revision 12, second part (eighth internal check).** New: `proof_e2_r12b.py`, 5 of 5 checks, output
`proof_e2_r12b.out`, byte-identical on a second `python3 -I -B` run: P1 exact values behind rounded exponents; P2 the
routes through Lemma BCP with the charged Spoof bound; P3 the classical row under RC0 with a restore scan; P4 the
order of the hybrids on an exact toy; P5 the text of the three notes. Reruns of every `proof_e2_*.py`:
`PROOF-E2-E2E.md` section 16.

**Revision 12 (with the second part of `PROOF-E2-E2E.md` revision 6).** New: `proof_e2_r12.py`, 9 of 9 checks, output
`proof_e2_r12.out`, byte-identical on a second `python3 -I` run: H1 Theorem F's figures after round 11's corrections;
H2 the order of the games (one-qubit toy: programming the digest after a superposition query moves the law by 1/2
unmasked and 0 masked); H3 the hidden-coordinate mass factorization (two exact toys); H4 Forge^end inside Forge^acc;
H5 the reorganisation rule of 1.8 on a toy ledger (10,766 runs at both window edges) and the two rejected
alternatives; H6 the slack W + C <= P - M_T by brute force; H7 Lemma W's v2 wording; H8 the text of this note and of
`PROOF-E2-E2E.md`. Every other `proof_e2_*.py` (26 scripts) was rerun with `python3 -I -B` after the edits, outputs
compared with the saved files and not overwritten: all exit 0; 21 print their saved output byte for byte
(`proof_e2_lemmas.py` has no saved output and prints ALL CHECKS PASS). Four differ, each for a reason stated: in
`proof_e2_r6.out` only the body line counts (18 of 18); `proof_e2_check6.out` 11 of 12, by design since revision 10;
`proof_e2_r11.py` 15 of 16, because its text check looks for this note's revision-11 header (now revision 12) and the
QROM note's revision-9 header (now revision 10); `proof_e2_r11b.py` 6 of 7, because its text check looks for passages
that `PROOF-E2-E2E.md` revision 6's recovery pass replaced ("C_lambda", the revision-5 pointer in the QROM note).
`proof_e2_r10.py` also fell to 4 of 5 after that recovery pass, which replaced the public status line of
`PROOF-E2-E2E.md` section 7 and with it the sentence that the fallback assumes devices cannot be cloned or rolled back
(check 6, finding 4); revision 6's second part restores the sentence, and `proof_e2_r10.py` prints its saved output
again. No figure printed by any script changed.

**Revision 11, final pass (with `PROOF-E2-QROM.md` revision 9 and `PROOF-E2-E2E.md` revision 5, final passes).** Every
`proof_e2_*.py` (24 scripts before this pass, including the two seventh-check scripts `proof_e2_check7.py` and
`proof_e2_check7b.py`) was rerun with `python3 -I -B`, before and after the edits. All exit 0. Before and after, every
saved output is byte-identical except the two explained before: `proof_e2_r6.out` (Y5 prints the body line counts of
this note and of `PROOF-E2-QROM.md`, which grew; 18 of 18) and `proof_e2_check6.out` (11 of 12 by design since
revision 10: its K10 passes only while six passages that revision 10 removed are present). The text checks that read
the notes (`proof_e2_r7` to `proof_e2_r11`, `proof_e2_e2e3`, `proof_e2_e2e5`) still pass with the same output.
`proof_e2_lemmas.py` has no saved output and prints ALL CHECKS PASS. **New:** `proof_e2_r11b.py`, 7 of 7, output
`proof_e2_r11b.out`, byte-identical on a second run: C1 the restore scan's tree values (every potential leaf and root
as a target fails at budget II, -122.54; Lemma D per label with B_treeown over N_T' + 2 N_A N_beta and V_F = 1,237
leaves -23.972237 / -15.974472; the honest-call count gives -151.97 / -136.84); C2 Lemma D's step on an exact toy;
C3 the recovery window (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6) and the restore deadline by brute
force; C4 V_F = 1,237 and the digit order; C5 the version birth window and W9 in index order; C6 the text of the three
notes.

**Revision 11 (with `PROOF-E2-QROM.md` revision 9).** Every `proof_e2_*.py` that existed before this revision was
rerun with `python3 -I`, standard library only, before and after the edits. Before the edits all passed and every saved
output was byte-identical except the two that revision 10 explained (`proof_e2_r6.out`, Y5's line counts;
`proof_e2_check6.out`, K10). After the edits, byte-identical to the saved outputs: `proof_e2_bounds.py`,
`proof_e2_check.py` (5 of 5), `proof_e2_check3.py` (12 of 12), `proof_e2_check4.py` (22 of 22), `proof_e2_check5.py`
(34 of 34), `proof_e2_e2e.py` (25 of 25), `proof_e2_e2e3.py` (20 of 20), `proof_e2_qrom.py` (13 of 13),
`proof_e2_qrom3.py` (26 of 26), `proof_e2_r3.py`, `proof_e2_r4.py` (14 of 14), `proof_e2_r5.py` (21 of 21),
`proof_e2_r7.py` (27 of 27), `proof_e2_r8.py` (17 of 17), `proof_e2_r9.py` (14 of 14), `proof_e2_r10.py` (5 of 5; its T1
still finds every check-6 fix in the bodies) and `proof_e2_sim.py` (34 of 34); `proof_e2_lemmas.py` passes 11 of 11 (no
saved output). The same two outputs differ, for the same reasons: `proof_e2_r6.py` (18 of 18) prints the notes' body
line counts, now 2,421 and 1,259 (they follow every edit); `proof_e2_check6.py` passes 11 of 12 (K10, as since
revision 10). After the second pass of revision 11 (the design-B correction below) every script was rerun again with
the same results.
`PROOF-E2-E2E.md` was replaced by its author's revision 5 during this revision; the scripts that read it
(`proof_e2_e2e.py`, `proof_e2_check5.py`, `proof_e2_r8.py`) still reproduce their saved outputs. `proof_e2_e2e5.py`
appeared with that revision; it belongs to that note, was being edited by its author during this revision (it passed
10 of 10 at our last run, its saved output not yet final) and is not counted here. New: `proof_e2_r11.py`, 16 of 16, output
`proof_e2_r11.out`, byte-identical on a second run: (B1) the birth-descriptor space; (B2) Lemma BCP's coupling, exact
on a toy (1,296 policy pairs, including a rebase chosen after a public function of the first tuple); (B3) the
grinding control and the round-10 reviewer's 3/(2N) selection example; (B4) why BB-W9 drops the cross-slot salt
rejection, and the salt bound without it; (B5) the six D40 rows unchanged; (B6) Lambda or the variant at creation;
(B7) pre-sampling every descriptor fails; (B8) design B of `PROOF-E2-E2E.md` revision 5: through the coupling with c
births per index, with a restore scan as the printed bound plus Pr[Spoof], and the pre-sampled re-count (that note's
Lemma BB), alone and composed with Lemma W, reproducing that note's 5.6 figures; (F1) the Fork definitions of revisions 9, 10 and 11 on an exhaustive toy ledger
(4,700 runs); (T1) the text of both notes.

**Revision 10 (with `PROOF-E2-QROM.md` revision 8 and `PROOF-E2-E2E.md` revision 4).** Every `proof_e2_*.py` was
rerun with `python3 -I`, standard library only, before and after the edits. Before the edits all passed and every saved
output was byte-identical except `proof_e2_r6.out` (Y5's line counts). After the edits, byte-identical to the saved
outputs: `proof_e2_bounds.py`, `proof_e2_check.py` (5 of 5), `proof_e2_check3.py` (12 of 12), `proof_e2_check4.py`
(22 of 22), `proof_e2_check5.py` (34 of 34), `proof_e2_e2e.py` (25 of 25), `proof_e2_e2e3.py` (20 of 20; its
`F3.verify` now has the index rule o < 2^h, which changes no output), `proof_e2_qrom.py` (13 of 13), `proof_e2_qrom3.py`
(26 of 26), `proof_e2_r3.py`, `proof_e2_r4.py` (14 of 14), `proof_e2_r5.py`, `proof_e2_r7.py` (27 of 27),
`proof_e2_r8.py` (17 of 17), `proof_e2_r9.py` (14 of 14) and `proof_e2_sim.py`; `proof_e2_lemmas.py` passes (no saved
output). Two outputs differ, both explained: `proof_e2_r6.py` (18 of 18) prints the notes' body line counts in Y5, now
2,130 and 1,105 lines; and `proof_e2_check6.py` now passes 11 of 12, because its K10 passes only while the six stale or
contradictory passages it lists are present, and revision 10 (with the other two notes) removes all six; its K1 to K9,
which recompute every figure, still pass and print the same values. New: `proof_e2_r10.py`, 5 of 5, output
`proof_e2_r10.out`, byte-identical on a second run (F1, F2 the F3 index rule at full size and on a toy; F3 Theorem F's
figures; W1 the Lemma W coupling, exact; T1 the fixes in the three notes' bodies).

**Revision 9 (with `PROOF-E2-QROM.md` revision 7).** Every `proof_e2_*.py` was rerun with `python3 -I`, standard
library only, before and after the edits. Byte-identical to the saved outputs, before and after: `proof_e2_bounds.py`,
`proof_e2_check.py` (5 of 5), `proof_e2_check3.py` (12 of 12), `proof_e2_check4.py` (22 of 22), `proof_e2_check5.py`
(34 of 34), `proof_e2_e2e.py` (25 of 25), `proof_e2_qrom.py` (13 of 13), `proof_e2_qrom3.py` (26 of 26),
`proof_e2_r3.py`, `proof_e2_r4.py` (14 of 14), `proof_e2_r5.py`, `proof_e2_r7.py` (27 of 27; Z10 reads both notes),
`proof_e2_r8.py` (17 of 17; R9 reads the three notes) and `proof_e2_sim.py` (34 of 34). `proof_e2_lemmas.py` passes 11
of 11 (no saved output). One output differs, for the reason given since revision 7: `proof_e2_r6.py` (18 of 18) prints
the notes' body line counts in Y5, now 2,084 and 1,094 lines; no check result changed. `PROOF-E2-E2E.md` was still its
revision 2 when these runs were made; `proof_e2_e2e.py`, `proof_e2_check5.py` and `proof_e2_r8.py` read or quote it, so
their outputs may change when its author saves the rewrite. New: `proof_e2_r9.py`, 14 of 14, output
`proof_e2_r9.out`, byte-identical on a second run: (N1) T* counts, N_e per field and 64 N_e per input, record terms
unchanged; (N2) 4.3 step 6 on an exhaustive toy ledger with placeholders, invalid bodies and alternative bodies under one
header: no named commitment outside T* without Fork, a false claimed owner inclusion always fails the owner's pointer,
and a body divergence under a checked header is Fork and can put the named commitment outside T*; (N3) the W9 process
over a random root domain: sampling without replacement under any self-test pattern, exact uniform marginals, triples
over capped potential addresses within C(N_A, 3) p^2 (97/784 against 20/49); (N4) the 20 SH framings prefix-free, the
candidate input (0xC8, P || R_fb) distinct from every hash-path leaf input, a SHAKE256 test vector; (N5) the round-9
reviewer's figures to six decimals; (N6) 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3, the rows unchanged with either
constant; (N7) the rebasing attack with real hashes, one and two chains, and the two controls; (N8) the round-9 changes
present in both notes' bodies and the corrected phrases gone.

**Revision 8 (with `PROOF-E2-QROM.md` revision 6 and `PROOF-E2-E2E.md` revision 2).** Every `proof_e2_*.py` was rerun
with `python3 -I`, standard library only, before and after the edits. Byte-identical to the saved outputs, before
and after: `proof_e2_bounds.py`, `proof_e2_check.py` (5 of 5), `proof_e2_check3.py` (12 of 12), `proof_e2_check4.py`
(22 of 22), `proof_e2_check5.py` (the fifth checker's, 34 of 34), `proof_e2_e2e.py` (25 of 25), `proof_e2_qrom.py`
(13 of 13), `proof_e2_qrom3.py` (26 of 26), `proof_e2_r3.py`, `proof_e2_r4.py` (14 of 14), `proof_e2_r5.py`,
`proof_e2_r7.py` (27 of 27, its Z10 reads both notes and still passes) and `proof_e2_sim.py` (34 of 34).
`proof_e2_lemmas.py` passes 11 of 11 (no saved output). One output differs, for the reason already given in
revision 7: `proof_e2_r6.py` (18 of 18) prints the notes' body line counts in Y5, now 1,882 and 1,033 lines against
1,626 and 906 when `proof_e2_r6.out` was saved; no check result changed, and the saved file is kept as revision 6's
record. New: `proof_e2_r8.py`, 17 of 17, output `proof_e2_r8.out`, byte-identical on a second run: (R1) the
single-chain AC rows with the 632 constant; (R2) Lemma W with the root-generation inputs in S; (R3) the classical
total at q = 2^128 (2^-137.0; seed terms 2^-151.0); (R4) premise R without clause (R-b): exact toys showing that the
cap count holds against an adversary that knows every salt and that, without caps, such an adversary breaks the count
(473/2048 against 1/64); (R5) the Grover thresholds for ML-DSA's 32-byte seed; (R6) the F3 hiding term and the
end-to-end composition; (R7) Nakamoto's smallest tiers below 2^-128; (R8) C' from Corollary 7.5 of ECCC TR12-140;
(R9) the check-5 corrections present in the three notes and the corrected phrases gone.

**Revision 7.** All rerun for revision 7 with `python3 -I`, standard library only (before the edits, every saved output reproduced
byte for byte; after them, as follows). Byte-identical: `proof_e2_r5.py` (21 of 21), `proof_e2_qrom3.py` (26 of 26),
`proof_e2_check4.py` (the third checker's, 22 of 22), `proof_e2_r4.py` (14 of 14), `proof_e2_qrom.py` (13 of 13),
`proof_e2_check3.py` (12 of 12), `proof_e2_check.py` (5 of 5), `proof_e2_r3.py` and `proof_e2_bounds.py` (all pass).
`proof_e2_lemmas.py` passes 11 of 11 (no saved output). Two outputs differ, for stated reasons:
`proof_e2_sim.py` now has S13 (34 of 34); its new output is saved as `proof_e2_sim.out` and differs from revision 6's,
kept as `proof_e2_sim_r6.out`, only by the three S13 lines and the count line. `proof_e2_r6.py` (18 of 18) reads both
notes, and its Y5 prints their body line counts, which grew; that one line differs from the saved `proof_e2_r6.out`,
which is kept as revision 6's record. The new `proof_e2_r7.py` passes 27 of 27 (output `proof_e2_r7.out`).

- `proof_e2_r7.py` (new in revision 7), 27 of 27: (Z1) Corollary P' at candidate key points with the omitted case
  f hidden, g exposed, exact Good'-projected masses, all within m (1 + L/N)/N and m L/N; (Z2) the round-8 example: the
  adversary's view is independent of the hidden key while the private table H is not; (Z3) the causal salt stop on an
  exact toy, 11/(8N) <= 2/N before T_salt; (Z4) the conditional law of the next accepted salt under W9, exact, and the
  triple bound; (Z5) "valid at every height" false after an early confirmation, eligibility always true, and L5a (i)
  with L5b implying it; (Z6) the intent constant: 8 pi^2 / 3 < 27, (q + 2)^3 <= 8 (q + 1)^3, 64 pi^2 < 632, and every
  D40 row unchanged to four decimals with 632 (q + 1)^3; (Z7) the prefix-collision leak in the optional variant;
  (Z8) the tree term against the generic search; (Z9) the latency table and the two executions with one visible
  history; (Z10) the corrections named in both notes.

- `proof_e2_r6.py` (new in revision 6), 18 of 18: (Y1) the classical hiding group with W10, 2^-120.9 / 2^-184.9 in
  both chain variants, and without it for e_0 (a union in items 3 and 4), 2^-111.0 / 2^-175.0; an exact toy in which
  every e_0 rule that reads only public data hits an earlier call with probability exactly 1/N, while a wallet that
  reads its new chain values reaches 1 - (1 - 1/N)^L; (Y2) Theorem 2's observable form over 223,020 cases: the margin-W
  rule is never wrong while at most W final-chain blocks are unseen, wrong in some case with W + 1, and the W = 0 rule
  is wrong in some case for every withholding from 1 to 7 blocks (arithmetic restating the validity rules); (Y3) the
  tie rule of G_det on the item-1 pattern (answering the exposed label keeps the view independent of the hidden value;
  answering H does not) and |T(X)| per field (one target set outside B_coll, two on it); (Y4) the quantum bound
  recomputed from the printed formulas, log2(B(Q)/Q) convex in log2 Q on every row, the six D40 rows of the reviewer to
  four decimals, the b = 256 rows per model (n_v = 32, AC one chain: 2^108.27 / 2^104.27); (Y5) the two notes'
  cross-references are in sync.

- `proof_e2_r5.py` (new in revision 5), 21 of 21, output in `proof_e2_r5.out`: (F1) the reviewer's two-query
  counterexample against revision 4's G', exhaustive on a toy (Pr[K = z | the answers differ] = 1; the leak lies
  inside B_hit); (F2) the detached experiment G_det with the programming-overlap rule: the hidden key is uniform given
  the view for every first call and every adaptive second call, the real experiment and G_det agree on every
  assignment without a flag, Pr[flag] at most 2^-n per call, and the real run's leak sits on the flagged branch;
  (F3) repetition (revision 4's change (2) differs from the real experiment with no flag; memoised labels do not) and
  aliasing (differs only on B_coll); (F4) the salt term at both budgets, the naive candidate figure 2^-125, and a
  toy in which W9 stays within the per-address bound while root grinding does not; (F5) the nLockTime negative test;
  (F6) the deadline on the inclusion chain over 2,548,882 cases, the stale-tip case and the signer-lag form;
  (F7) the headline cost with its caption (190.82 / 191.07 vB) and the classical table of 4.3, unchanged.
  F5 and F6 restate rules as arithmetic; S11 and S12 run the same cases with the real validator.

- `proof_e2_r4.py` (new in revision 4), 14 of 14, output in `proof_e2_r4.out`: (R1) the 64 well-formed record-hash
  lengths are distinct, and the rejected 255-field alternative gives 2^122.38 at n_v = 32; (R2) every quantum bound
  under SP and AC, both chain variants, both value profiles, both tree widths, both budgets, constants included;
  (R3) the "met" convention, with the bound at Q = 2^128 for every row; (R4, R5) toys for Lemmas L' and D of
  `PROOF-E2-QROM.md` section 9, with controls that leak; (R6) the classical single-chain key term under adaptive
  creation (4.2 item 3). R4 has no collision between candidate outputs, so it does not exercise the round-7
  counterexample to Lemma L' and is not evidence for that lemma as stated.
- `proof_e2_qrom.py`, 13 of 13, output `proof_e2_qrom.out` (the quantum proof's toys T1 to T4 and its bounds B).
- The checker's `proof_e2_check3.py`, 12 of 12, output `proof_e2_check3.out` (byte-level cost table, quantum and
  classical figures, the 255-field effect, larger Lemma L toys, Theorem 2 recount). Its C7 line still says
  "proof_e2_r3.py uses 3071", which describes the script before revision 4's fix.

- `proof_e2_r3.py`, all checks pass, output in `proof_e2_r3.out` (new in revision 3): (1) witness formats with real
  hashes: revision 2's [W, control] fails a BIP-360 root check, [A, S, control] passes it and the leaf semantics
  catch a wrong chain value, an altered S fails the root check, and the D40 reconstruction gives the 40-byte program;
  (2) byte layouts and the review's cost table, every row reproduced, plus n_v = 32 and whole-vB rounding; (2b)
  worst-case validation work per format; (3) tree-width crossovers and generic search costs; (4) the revision-3
  classical bound under budgets I and II, the salt residual, the owner-owner terms, and the inconsistency of revision
  2's population; (5) Theorem 2: the late-release counterexample as a negative test, the deadline condition over
  80,946 cases with 0 mismatches, revision 2's statement failing in 33,403 of them; (6) CP(max M) against an earlier
  lower-tier release.
- `proof_e2_sim.py`, 28 of 28 (26 of revision 2, plus S10): real hashes at the specified sizes, toy heights, both
  value profiles. S1: one release, 453 cases per key schedule and profile, theft iff the fork reaches the released
  epoch, 0 mismatches. S2: two releases with an abandoned record between, 221 cases each, 0 mismatches. S3: a
  two-epoch window lets a later release revive an abandoned record with no reorg. S4: releasing before the epoch
  closes lets a withholding host steal with no reorg. S5: per-coin waits at a reused address: stolen at fork depth 2
  instead of 4; with the address tier, depth 4. S6: copies, boundary, ladder. S7: pointer. S8: liveness iff the
  spend lands inside the window, re-registration works, a withheld release gives no later key. S9: a same-P group
  with mixed tiers (256 cases) and a mixed-P group rejected. **S10 (revision 3): a release at the latest W2 tip
  leaves one valid height; omitted there, the spend expires (negative test for revision 2's Theorem 2); at the
  earliest tip all C following heights are valid.** The simulated validator compares the leaf directly (the
  reconstruction view); the literal-S format is checked in `proof_e2_r3.py` 1. The simulated adversary uses
  single-member records of its own and the owner's records; it does not attempt hash events or group records of its
  own.
- `proof_e2_lemmas.py`, 11 of 11: K1 (1,356 release sets, closed forms exact), K2 (tweaks remove the N factor
  for chain steps), T (39,468 cases), C (search rate within q N_e 2^-n), RET (287), RUIN (gambler's ruin against
  simulation), K3 (key tweak: 0.985 untweaked against 0.040 tweaked at toy size), PRE (chain second preimage:
  rate about q m 2^-n, every value found verifies for the next, open epoch), HYB (Lemma H on a statevector, 240
  instances; its check of Claim Q2.1's average uses hidden single points, not multi-key record inputs, so it does
  not exercise the counterexample of 5.1), SRCH (Grover under Lemma S's bound), GRP (group windows).
- `proof_e2_bounds.py`: revision 2's numbers, output identical to `proof_e2_bounds.out`. Its sections 1, 3, 4, 7 and
  8 are still used; its sections 2 (costs of the D32 encoding, presented in revision 2 as the P2MR cost), 5
  (revision 2's classical bound) and 6 (the withdrawn quantum bound) are superseded by `proof_e2_r3.out`.
- The checker's `proof_e2_check.py` still passes 5 of 5; its X5 recomputes revision 1's figures.
- `proof_e2_sim.py` and `proof_e2_lemmas.py` were rerun for revision 4: all pass, no failure.

The scripts check toy versions and arithmetic. Sections 5 and 6 of `proof_e2_r3.py` restate the rules (V4, W2, L2)
as arithmetic: they show the counterexamples are real, they are not independent evidence. HYB and SRCH check
instances of Lemmas H and S, not the lemmas themselves; no script checks the probabilistic arguments in general.

## 12. Status per claim

"AI-checked" means checked by an AI agent: `PROOF-E2-CHECK3.md` checked revision 3, and the round-7 external review
(`REVIEW-R7.md`) later found defects that check missed (Fact G, Lemmas L and L'); `PROOF-E2-CHECK4.md` checked
revision 5 and `PROOF-E2-QROM.md` revision 3 and found no break. An earlier AI check also found no break, so
"AI-checked" is weak evidence. The round-8 external review (`REVIEW-R8.md`) examined revision 6 and `PROOF-E2-QROM.md`
revision 4: "GO after the local corrections" for the theorem's own terms, end to end not established. Revision 7's
corrections (section 14.4) were checked once by an AI agent (`PROOF-E2-CHECK5.md`: ten of eleven made correctly, one
gap in premise R); revision 8 was examined by the round-9 external reviewer (`REVIEW-R9.md`: "GO" for the theorem's own
terms, "NO-GO" end to end); revision 9's changes (section 14.6) were checked once by an AI agent
(`PROOF-E2-CHECK6.md`: no break, one gap in this note, finding 11); revision 10 was examined by the round-10 external
reviewer (`REVIEW-R10.md`: conditional GO for the theorem's own terms, corrections owed in the prose relating Fork to
earlier definitions and to a header common prefix); revision 11's draft (section 14.8) was checked once by an AI agent
(`PROOF-E2-CHECK7B.md`: no break, no error in this note; one stale row, the DESC row below), and its final pass (14.9)
is unchecked. No human
has reviewed any of it. "Proved in draft" means a written proof that no human
has read. Statuses: proved, proved in draft, sketch, conjecture, withdrawn, false, not covered.

**Verdicts of external review round 15** (on revision 15 (both parts), `PROOF-E2-QROM.md` revision 13 (both parts)
and `PROOF-E2-E2E.md` revision 9 (both parts); kept close to the reviewer's wording). The reviewer
found "no further blocking mathematical step in the reviewed hash bounds under their stated premises"; the remaining
items were expository, and revision 16 makes them (section 14.18).

| Claim | Round-15 verdict | Where answered |
|---|---|---|
| Main theorem | **GO** under its model for the internal not Fork_P bound and the semantic joint bound with LP0; correct the residual conditional-probability claims before public circulation | revision 16: 2.2 ("The conditional form": Pr[BAD \| not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]) and section 9; section 4's per-address form leads with not Fork_P,alpha; Theorem 2's authorization conclusion a joint bound with L4 and LP0, the deterministic inclusion separate (section 6); `PROOF-E2-QROM.md` 5.2 (c) narrowed; `PROOF-E2-E2E.md` 6.1; unchecked |
| Theorem F | **GO** under its ideal-oracle, population and one-time-state premises, both freshness games | no change |
| Wallet recovery | **GO** for RC provenance and its quantitative Spoof bound; discovery and post-loss spending liveness separate | `PROOF-E2-E2E.md` revision 10 and `PROOF-E2-QROM.md` revision 14: the actual j = j(sigma) in both normalization factors of the common-weight proof, J for the birthday estimate only; 5.5's restore sentence qualified (scan range, uniqueness tests); unchecked |
| End to end | **NO-GO** for an unconditional claim: hash components meet the per-query criterion; ledger, binding and device obligations unpriced | open list below, in round 15's priority order; the content-binding crossovers labelled as those of a fixed-target estimate |

**Verdicts of external review round 14** (on revision 14 (both parts), `PROOF-E2-QROM.md` revision 12 and
`PROOF-E2-E2E.md` revision 8; kept close to the reviewer's wording):

| Claim | Round-14 verdict | Where answered |
|---|---|---|
| Main theorem | **Conditional GO** with the release-frozen P predicate carried through the hybrids; TD and TV with CB each sufficient on real traces; the written proof should make the terminal-event substitution explicit | revision 15: P frozen per release, Fork_P and T_P(X) in every game, Lemma FP, theorems restated as Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q) (2.2, 4, 4.3; `PROOF-E2-QROM.md` revision 13); unchecked |
| Theorem F | **GO** (deterministic Q cap + 1,237 terminal calls; 2^-59.456893394 at Q = 2^128) | 2.4: only the committed-fallback-leaf disjunct of BAD(iii) is in Forge^acc |
| Wallet recovery | **GO for RC(i) and the quantitative RC(ii) bound**; standalone RC does not need TD; BB inherits the main theorem's ledger qualification | `PROOF-E2-E2E.md` revision 9, made after revision 15's first part (common weights, Rep_K as an upper bound, the coupling used directly, the Fork_P form); checked once internally (`PROOF-E2-CHECK11.md`), whose findings its second part answers |
| End to end | **NO-GO** for an unconditional claim: modeled hash components meet the per-query criterion; ledger, content-binding and device risks not bounded together | open list below |

**Verdicts of external review round 13** (on revision 13, `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md`
revision 7; kept close to the reviewer's wording; the figures in the last column are recomputed in
`proof_e2_r14.out` D6):

| Claim | Round-13 verdict | Where answered, figures |
|---|---|---|
| Main theorem | **Conditional GO** under pre-opening transcript determination of body* and the other model premises; TV as quantified does not establish that property | premise TD (2.2, revision 14); Theorems 1, 1-Q and 1-Q' restated as conditional on TD; second part (check 10): they hold equally under TV with CB, and the condition now reaches sections 6, 7, 9, the QROM statements and the E2E bounds (unchecked); the probabilistic charge of either premise open |
| Theorem F | **GO** for both freshness games; final-chain fallback violation contained in Forge^acc, which also counts mempool-only acceptances | 2.4 (revision 14); B_F(Q + 1,237) = 2^-59.456893394 at Q = 2^128 (both budgets), 2^-185 (I) / 2^-169 (II) at Q = 1 |
| Wallet recovery | **GO for RC(i)**; **quantitative GO for RC(ii) and the recovery part of Lemma BB with the local edits**; endpoint figures survive; recovery liveness open | edits in `PROOF-E2-E2E.md` revision 8 and `PROOF-E2-QROM.md` revision 12 (unchecked); RC 2^-160.999999350 / 2^-136.999999997 at Q = 1, 2^-30 / 2^-22 at 2^128; BB 2^-24.527598014 / 2^-16.530308199; composed 2^-23.972236621 / 2^-15.974472112; max log2(B/Q) -151.972236621 (I, at 2^128) / -136.999999997 (II, at Q = 1); budget II at 2^128: -143.974472112 |
| End to end | **NO-GO** for an unconditional 128-bit claim: the composed hash bound meets the per-query criterion under the repaired premises; ledger, Bitcoin binding and device assumptions remain material | open list below, in round 13's priority order |

| Claim | Status |
|---|---|
| Format O ([A, S, control]) valid under BIP-360 as written | proved by inspection of the rules, checked with real hashes; BIP-360's unknown-leaf-version rule to be confirmed against its final text |
| Format D (dedicated witness program, D32 and D40) | specified for the hash path; its post-quantum leaves are not specified; not implemented; needs a new witness version and a full consensus specification |
| Lemma K (a) computable set, (b) single-release isolation, (c) chain verification given authenticated anchors | proved; (b) holds for two chains only (revision 12, round 11): in the single chain one release exposes every earlier epoch, and single-chain safety uses (a) and Lemma T's closed windows, as Theorem 1's proof does for both variants |
| Lemma T (timing, needs D = 1) | proved; necessity shown by counterexample |
| Lemma C (targets) | revision 14: **conditional on premise TD** (2.2) for "T*(X) fixed once every owner key in X is exposed"; revision 13's reliance on TV for it **withdrawn** (round 13's A/B example, D1 to D3); revision 9: **proved in draft**, rewritten with T*(X) from the creation bodies of the view's headers (round 9); count unchanged (N_e per field, 64 N_e per input, 64 m N_e on B_coll); checked once by an AI agent (check 6: counts and case split right); revision 10: a creation body is a **published** body (2.2), so T*(X) is a function of the public transcript (check 6, finding 11); revision 11: the first **valid** published body (round 10, garbage-body example); count unchanged; unchecked; revision 15 (round 14): the theorems read the release-frozen targets T_P(X) instead (2.2), fixed before the opening on every run with no premise, truncated to 6,553 ordinals per height so that |T_P(X)| <= 64 N_e on every transcript; T_P(X) = T*(X) on real traces in LP0 (Lemma FP); **proved in draft**, unchecked |
| Revision 8's Lemma C and 4.3 step 6 (targets and R read from "the blocks of V(tau_g)", i.e. record contents the signer never checked) | **withdrawn as written** (round 9); replaced by T*(X); no figure moves (N1) |
| False claimed owner inclusion (Lemma IA of `PROOF-E2-E2E.md`, the part Theorem 1 needs) | **proved in draft** for intent safety (4.3, revision 9): Theorem 1 never uses the inclusion proof; the owner's pointer fails (N2); a freeze that burns the epoch and may force the fallback; Fork not narrowed |
| Lemmas M (tree binding), I (intent uniqueness), Ret | proved |
| Revision 4's Fact G (hidden values independent of the transcript in G') | **withdrawn**: false as stated (round-7 item 4, two-query counterexample; `proof_e2_r5.out` F1) |
| Revision 4's change (2) (fresh value for every owner evaluation) | **withdrawn**: breaks the coupling on repeats (round-7 item 5; F3); replaced by memoised labels |
| Fact D (detachment in G_det) and the coupling with a programming-overlap rule (4.1) | proved in draft (revision 5; AI-checked once, `PROOF-E2-CHECK4.md` K5: 3,145,728 toy runs); revision 6 adds the tie rule, the raising time of B_pre and W10 (unchecked) |
| Theorem 1, classical ROM, bound eps_cl (section 4), and its per-address form (one global union) | proved in draft, **conditional on premise TD** (revision 14), or on TV with CB (second part of revision 14, unchecked) (stopped experiment G_det, revision 5, AI-checked once; revision 6 reviewed in round 8; revision 7's causal salt stop AI-checked once, check 5, no break; revision 8 examined in round 9, no new blocking defect; revision 9's T*, concrete premise R and premise DESC unchecked); **revision 15 (round 14): restated as Pr[BAD and not Fork_P] <= eps_cl + Adv_fb with no ledger premise, hence Pr[BAD and not Fork and LP] <= eps_cl + Adv_fb** (Lemma FP); the extraction A2, B1, B2 re-run for Fork_P (4.3; `proof_e2_r15.out` F4); proved in draft, unchecked; revision 16 (round 15: **GO** under its model for the internal Fork_P bound and the joint bound with LP0): the per-address form leads with not Fork_P,alpha, and the Fork form is a joint bound with LP0 (LP0 is enough; AV is not used) |
| Premise DESC (revision 11 wording: no derivation label is reassigned to a different address or creation descriptor) | **assumption** of this note's theorems (revision 9, section 3); necessary: the round-9 rebasing attack (N7); round 10 showed that the recovery scan of `PROOF-E2-E2E.md` revision 4 (RC1 to RC6) does not establish it (attacker-funded program with an earlier birth epoch); **discharged in draft by Theorem RC** of `PROOF-E2-E2E.md` (birth binding RC0, RC1, RC3, RC4; recovery trace under A_dev and NV(W); except on Spoof; revision 7 after round 12: about 2^-161 / 2^-137 at Q = 1, ≈ 2^-30 / 2^-22 at 2^128, met; revision 5's 2^-222.54 / 2^-214.54 at Q = 1 withdrawn as an unconditional bound; round 11: GO for provenance, quantitative part held, rebuilt in revision 6 with Lemma DP; round 12: GO for provenance, revision 6's mass step wrong on a pool collision, quantitative GO after a specified correction; revision 7 makes it (masses projected on Gamma through a reference run), checked once internally by check 9 (no break), its third part (TB charged, N_X a rule of every run) unchecked); its draft checked once by an AI agent (check 7B: no break; findings 2 to 7 closed in that note's final pass, unchecked); no human review; recovery limited to addresses inside their delayed-path window (42.6 days at Lambda 1, P 6), a necessary age condition only, RC8's half window only for coins meeting its age invariant at the loss (revision 13); revision 9's clause "no label reused across a recovery" **withdrawn as worded** (it forbade recomputation) |
| Revision 10's statement that published bodies add one case to Fork and narrow nothing | **withdrawn** (round 10: the private-body example is Fork under revision 9 only; F1 (a)); Fork is **redefined** |
| Fork with the first valid published body (revision 11), and Theorems 1, 1-Q, 1-Q' proved directly for it | **proved in draft** (2.2: the proofs use only that body*(h) is published before tau, valid, and a function of the public transcript, the last **under premise TD** since revision 14; eps_cl and every quantum figure unchanged); revision 11's Fork is contained in revision 10's (F1 (c)); unchecked; revision 15: the proofs now exclude the internal event Fork_P and reach Fork through Lemma FP on LP |
| Fact F2: under AV and CB, Fork is exactly a header divergence at depth >= M_T + 1 (reorganisation or eclipse) | **proved in draft** (2.2; F1 (e), 600 toy runs); without AV a Fork with no divergence and no binding failure exists (F1 (d)), so revision 10's "every Fork is a removal of >= M_T + 1 checked blocks or an eclipse" is **withdrawn** as unconditional |
| AV (pre-release body availability), CB (content binding) | **assumptions** on the ledger (revision 11); not used by the theorems, only by Fact F2; not bounded here |
| Fork contained in CPF or not AV or not CB (the inclusion a union bound on Pr[Fork] needs) | **proved in draft** (revision 13, 2.2, from Fact F2 and W2's tip; R2 on a toy ledger); revision 12's reverse statement ("the failures are inside the excluded event") **withdrawn** (false for CB and for CP failures above the released epoch) |
| Premise TD (transcript determination of body*: positive verdict on the selected body and negative verdicts on every earlier candidate, on the recursively established prefix, before each relevant opening; deterministic publication order; placeholders by negative verdicts, by absence, or above a placeholder) | **assumption** (revision 14, external review round 13's repair); Theorems 1, 1-Q, 1-Q' are **conditional on it**; used by Lemma C, 4.2 item 6, 4.3 step 6 and `PROOF-E2-QROM.md` 5.2 (c) (S4'); fixes body* from the transcript on every TD run of the toy (D3); TD and AV imply AVT; its probabilistic charge (the stopped-experiment proof) is **open**; unchecked; revision 15: no longer a premise of the theorems' first inequality; it enters through LP0 (Lemma FP), whose height-wise condition is TD's case (a) or (b) or TV with local CB |
| Premise TV with CB (second part of revision 14, check 10 finding 4): TV at every relevant height together with content binding on the true prefix | **proved in draft** to give property (iii) in place of TD: one transcript-only procedure (the earliest candidate with a public positive verdict on the established prefix) returns body* under TD, under TV with CB, and under a height-by-height mixture (2.2; `proof_e2_r14b.out` E1, toys only); Theorems 1, 1-Q, 1-Q' hold under either premise; the charge may be Pr[not TV] <= Pr[not TD] + Pr[not AV], CB being charged anyway; TD kept for models without CB; the stopped-experiment proof is **open**; unchecked; revision 15: frozen per release (verdicts and publications strictly before tau_rho; revision 14's "before the opening" **withdrawn as worded**, F1) |
| Revision 13's statement that property (iii) of body* "needs TV" (TV as the premise that fixes T*(X) before the opening) | **withdrawn** (external review round 13): TV and AVT hold in the A/B example while the transcript does not determine body* (D1); on a toy target search the gap reaches (k + 1) times the bound (D2); 681 toy transcripts with TV and AVT carry two values of body* (D3) |
| TV (timely validity verdict), AVT (published and judged valid before the release) | **assumptions** (revision 13); superseded as the theorems' premise by TD (revision 14), AVT implied by TD and AV: TV is a modelling premise of property (iii), not implied by not Fork, AV and CB (R2); an unconditional form charges Pr[not TV] separately or Pr[not AVT] in place of Pr[not AV]; the theorems with TV as a charged event (a classical stop at the first failing release) are **open**; revision 15: the charge enters by inclusion (Pr[BAD] <= B(Q) + Pr[Fork or not LP0], 2.2), so no stopped experiment is needed; the probability itself is not bounded |
| Release-frozen procedure P_rho, targets T_P(X) and internal event Fork_P (revision 15, round 14's repair) | **definitions** (2.2): P_rho reads the signer's header view at tau_rho and publications and verdicts strictly before tau_rho; T_P(X) unites the stored field targets at the opening, truncated to 6,553 ordinals per height; Fork_P compares `C_inf` with the P_rho views. Freezing is needed: without it a TD run has the procedure differ from body* and a block created after the release agree with it (F1: 17,504 TD runs, 22,080 A2 failures; 0 on runs with AV) |
| Lemma FP: on real traces in LP0 (at every height of every release, the TD condition or TV with local CB), Fork_P = Fork; so Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] | **proved in draft** (2.2; F2: 0 differences on the 67,960 LP0 runs of the toy, every final chain; F3: off LP0 the events differ both ways, 62,752 and 2,208 pairs); checked once internally (`PROOF-E2-CHECK11.md`: on its own toy, 53,024 LP0 runs, P_rho = body* and Fork_P = Fork on every pair), by no human; second part of revision 15: body* read strictly before tau, as the lemma needs (`proof_e2_r15b.out` G1) |
| Revision 3 to 12's "CP(M_T) at every release, or equivalently CP(min M_T)" | **withdrawn as worded** (revision 13): CP(min M_T) suffices but can be strictly stronger (R2) |
| BAD(iii) as intent authorization at acceptance (2.4) | **definition** (revision 13); **contained in** Forge^acc of `PROOF-E2-E2E.md` 4.7, strictly, since Forge^acc also counts mempool-only acceptances and acceptances in disconnected blocks (revision 14, round 13; D5); revision 13's "matches" / "is" Forge^acc **withdrawn as worded**; Theorem F proves freshness of intents, not strong unforgeability of signature bytes, and BAD(iii) does not need the latter; revision 15 (round 14): **only the committed-fallback-leaf disjunct** lies in Forge^acc (strictly); the other-tree disjunct is charged to the tree-opening events (Lemma M outside B_tree; (d), B_treeown); revision 14's inclusion of BAD(iii) as a whole **withdrawn as worded** (F5); no term changes |
| Rule R4 (1.8): settlement depth counts confirmations on the current active branch, former confirmations kept as history | **specification** (revision 14, round 13's wording); revision 13's "including former confirmations" **withdrawn** (D4: counts a spend as settled with fewer confirmations on the active branch, or none) |
| Reorganisation rule R3 (1.8): re-evaluate inputs, pointer and full window on the active branch; register a later epoch only after expiry on that branch | **specification** (revision 13, round 12's wording); revision 12's "an evicted spend is dead" **withdrawn** (a later tip can restore eligibility; R1); re-eligibility after a later epoch's release is inside Fork for that release (R1) |
| Lemma BCP (birth binding coupled to AC: same joint law under BB1, BB2, BB-W9, Lambda and variant fixed per index) | **proved in draft** (section 3; exact toy B2, 1,296 policy pairs; controls B3); unchecked; consequence: SP, Theorem 1 and Theorem 1-Q' unchanged with N_A the number of creation slots, every displayed figure unchanged (B5) |
| Birth binding, design B of `PROOF-E2-E2E.md` revision 5 (RC0: only t_alpha birth-bound, salt per index), Lambda and variant fixed per label, no restore | **proved in draft** through Lemma BCP (section 3): with c births per index, m -> m c, J -> c J, N_T' + 2 (c - 1) N_A; c = 1 (that note's RC1) leaves Theorem 1-Q' as printed (B8); unchecked |
| The same with a restore scan, through the coupling | **not established for RC0 as written** (Lambda and the variant in the birth: Lemma BCP does not reach it; revision 12, second part, after check 8 finding 4). The route is Theorem 1-Q' as printed plus Pr[Spoof] (identical until Spoof); the figures this row printed, composed 2^-23.947031 / 2^-15.947898 with max -151.947 / -137.000 (B8), used revision 5's Spoof bound, withdrawn as an unconditional bound; with `PROOF-E2-E2E.md` revision 6's charged Spoof bound the 2^128 digits are unchanged and the budget-II maximum is -135.999999998 (`proof_e2_r12b.out` P2). For Lambda and the variant fixed per label the route is a sketch here (not re-examined after round 11); RC0's figure is the pre-sampled re-count below. Revision 11's first wording, Spoof inside eps_G' with no digit moving, **withdrawn** (leaf mass 2 N_A 2^-n before creation) |
| Birth binding, design B with Lambda and the variant inside the birth (RC0 as written: 22 pcodes, 2 variants) | through the coupling: **not established** (one slot value with Lambda chosen at creation is the uncovered case of `PROOF-E2-QROM.md` 9.6) |
| Pre-sampled re-count for RC0 (every case; `PROOF-E2-E2E.md` 5.6's Lemma BB) | **proved in draft** (`PROOF-E2-QROM.md` 9.7, counts item by item): 2^-24.527598 / 2^-16.530308 at Q = 2^128, max log2 B(Q)/Q -152.528 / ≈ -137.0, met; composed with Lemma W 2^-23.972237 / 2^-15.974472 (B8); the two notes agree; unchecked |
| Birth binding with Lambda or the variant chosen at creation | **proved in draft** as a corollary (one setup tuple per shape: N_A, N_T', J times sh); corrected figures in section 3, criterion met for sh = 2 and 4 (B6); unchecked |
| Salt bound without cross-slot duplicate rejection (BB-W9) | **proved in draft**: C(N_A, 3) 2^-256 < N_A^3 2^-257 (4.2 item 1; B4) |
| Pre-sampling one tuple per full birth descriptor | **fails** the criterion (salt constant 2^-72.6 / 2^-48.6; B7); not used |
| Revision 7's premise R clause (R-b), "no non-owner party evaluated the root input first" | **withdrawn** (check-5 finding 5: in no bound; as a term 2^-84 at q = 2^128); replaced by owner-side conditioning and the cap count (R4) |
| Revision 6's use of m = 2 in items 3 to 5 "outside B_salt" with B_salt not in the stop set | **withdrawn** (round-8 item 3: a bound conditioned on a future event); replaced by the causal salt stop and prefix counting before T_salt (4.1, 4.2 preamble; Z3) |
| Theorem 1 with addresses created after the adversary starts | proved in draft under W10 (overlap rule, 4.1; 4.2 items 3 and 4); the same bound as for addresses fixed in advance, both chain variants (revision 6; revision 5 had m L q_k 2^-n for one chain) |
| W10 (the wallet's choices read no hidden value) | assumption on the wallet, stated as a rule in revision 6; without it a wallet that picks e_0 from its chain values gains the factor L (Y1) |
| Salt term N_A^3 2^-257 | revision 9: proved in draft for the F3 leaf (B = Leaf40(0xC8, P \|\| R_fb)) from the independence of the root domain, sampling without replacement under duplicate rejection, union over setup-capped potential addresses, N_A = sum of setup caps (N3); revision 8's general sentence about arbitrary subtrees **withdrawn** (round 9: nested subtrees can feed an earlier root into a candidate input). Before: proved in draft under W9 and premise R, through the conditional law of the next accepted salt given the owner-side history (revision 7, round-8 item 5; revision 8, check-5 finding 5: clause (R-b) dropped, N_A the sum of per-wallet caps; Z4, R4); premise R is an assumption here (W6's entropy minimum does not imply it) and is **proved in draft in `PROOF-E2-E2E.md` 3.4** for seed-derived wallets (failure at most N_T'^2 2^-257, through Lemma W); without W9 only N_T'^3 2^-257 (2^-125 at N_T' = 2^44), which fails the 2^-128 residual criterion |
| W10 wording | revision 7: "still hidden under the formal exposure definition" (round-8 item 4); F and G are allowed inputs to choices |
| Revision 2's classical marginal bounds (E_K, E_k, E_pre, E_s) | withdrawn; replaced by section 4.2 |
| Lemma H (adaptive hybrid) | proved under hypotheses H1 to H3 (averaged form in `PROOF-E2-QROM.md`); accepted by the round-7 review under them |
| Lemma S (staged marked search) | proved from Zhandry 2012 under S1 to S5; Lemma S' in `PROOF-E2-QROM.md` allows w <= t (round-7 item 9), proved in draft there |
| Claim Q2.1 (revision 2) | **false** (counterexample, section 5.1); withdrawn |
| Lemma L (SP) and Lemma L' (AC) of `PROOF-E2-QROM.md` revision 2, exact independence | **false as stated** (round-7 items 1 and 2; counterexamples inside B_coll and the candidate-output collisions); withdrawn |
| Lemma L and L' of `PROOF-E2-QROM.md` revision 3 (conditional exchangeability on Good, Good') | proved in draft; AI-checked once (`PROOF-E2-CHECK4.md` K6, no break); accepted in round 8; revision 5 restricts the statement to the public transcript and the adversary-accessible registers (round-8 item 2: private registers such as H correlate with hidden keys; Z2) |
| Corollary P' at candidate key points (AC) | revision 4's case analysis **incomplete** (round-8 item 1: f hidden, g exposed after a release); revision 5 adds it, bound m (1 + L/N)/N unchanged, coarse m L/N also given; eps_S' unchanged (Z1) |
| Theorem 1-Q (QROM, SP) and Theorem 1-Q' (QROM, AC) | proved in draft, **conditional on premise TD** (revision 14; S4' in 5.2 (c)), or on TV with CB (second part of revision 14, unchecked; the QROM statements and status rows now say so), in `PROOF-E2-QROM.md` (revision 9; revision 8 examined in round 10, conditional GO retained; revision 9 adds the valid published body and section 9.7, birth binding, unchecked); AI-checked (revision 3; revision 5's corrections in check 5), reviewed in round 8 (revision 4, "GO after local corrections") and round 9 (revision 6, "GO" for the theorem's own terms); revision 7 (T* in the record search, concrete premise R, premise DESC, the constant's explanation) is unchecked; **revision 15 / QROM revision 13 (round 14): restated as bounds on Pr[BAD and not Fork_P] with no ledger premise, hence on Pr[BAD and not Fork and LP]**; Fork_P and T_P(X) carried through Lemma A, the hybrid and the masked case analysis (QROM 5.1, 5.2 (c), 5.3, 9.4, 9.5, 9.7); proved in draft, unchecked |
| Intent-collision term | revision 9: 632 (Q + N_I + 1)^3 2^-512 kept as **conservative**; the explanation "27 (q + 2)^3 only for a domain at most twice the range" is **withdrawn** (round 9: the published 2015 version, Theorem 7 and its 3.2, keeps 27 (q + 2)^3 / N for general domains by range enlargement; reviewer's reading, the published version not read by us, paywalled); 632 holds by the arXiv v3 argument and exceeds 216 (q + 1)^3 >= 27 (q + 2)^3 (N6). Before: revision 5: 632 (Q + N_I + 1)^3 2^-512, derived from Zhandry TR12-140 Thm 7.3 / Cor. 7.5 and Zhandry 2015 Thm 3.1 (general domain); revision 4's 216 (Q + N_I + 2)^3 was not implied by that proof for HI's domain; no displayed figure moves (Z6); revision 8: C' = 8 pi^2 / 3 read from Corollary 7.5 in the ECCC PDF (l(q) = pi^2 (2q)^3 / 3 < 27 q^3), and section 3.3 of Zhandry 2015 (arXiv 1312.1027) ends with 24 C' (q + 1)^3 / N, as check 5 extracted (R8) |
| Theorem 1-Q with Lambda chosen at creation, or with t or B chosen after the first call | **not covered** without birth binding; under birth binding, covered by Lemma BCP (t and B fixed at creation) and its corollary (Lambda or variant at creation, revision 11) |
| Theorem 2, liveness (deadline on the inclusion chain, no Fork_alpha at every member, L5a, L5b) | proved in draft (arithmetic AI-checked once, `PROOF-E2-CHECK4.md` K7); **its hypothesis L3 is not observable**; the observable form (margin W, revision 6) is proved in draft under an unverifiable network assumption h_b <= h_view + W; revision 7 (unchecked): eligibility until first inclusion in L1, L2 and the proof, funding outputs in the final chain in L5a (i); second part of revision 15 (check 11, finding 1): the conclusion without L5b uses Theorem 1 and is a bound jointly with LP0, Pr[an unauthorised consumption at a member address, and LP0] <= eps_cl + Adv_fb (unchecked); revision 16 (round 15: "sound as a joint bound with LP0 and its hypotheses incl. L4"): Pr[an unauthorised consumption at a member address, and L4, and LP0] <= eps_cl + Adv_fb, with L4 inside the event, and the deterministic inclusion under L1 to L5b stated separately (both proved in draft; internal check 12 replaced a bare "proved") |
| Revision 6's Theorem 2 ("valid at every height" in L1, L2, the proof; L5a without funding existence) | **false as stated** (round-8 items 6 and 7): the premise fails after an ordinary early confirmation (Z5); a shallow fork above the released epoch removes the funding with L1 to L4, L5b and revision 6's L5a holding (sim S13) |
| No assumption-free observable deadline | **proved** (revision 7, the round-8 reviewer's observation; section 6): two executions with one visible history, one confirming and one expiring (Z9) |
| Latency at the earliest release | W + C <= P - M: P = 6, M = 3, C = 3 leaves W = 0; P = 12, M = 3, C = 3 leaves W = 6 (Z9) |
| Revision 4's Theorem 2 (deadline on the signer's tip; "without L5" conclusion) | **false** as stated: stale signer tip (sim S12, F6) and nLockTime beyond the window (sim S11, F5) |
| Revision 2's Theorem 2 (C <= P - M, any W2 tip) | **false**; counterexample in `proof_e2_r3.py` 5 and sim S10 |
| Freeze-only | conditional: attempts expire, retries bounded by L epochs and the horizon, a stale signer can let an attempt expire, a censoring majority can create Fork |
| Sealing, D = 1, address tier, key tweak, one P per group, literal S, inclusion-chain deadline, salt policy are each necessary | shown by explicit attacks or checks |
| 128 bits, E2's own quantum terms, n_v = 32 | **not met** by the displayed bound: 2^123.27 (SP), 2^118.49 (AC two chains), 2^111.00 / 2^107.00 (AC one chain) |
| 128 bits, E2's own quantum terms, n_v = 40 | **met for the theorem's terms** (per-query criterion): SP 2^145.57; AC two chains 2^145.53; AC one chain 2^142.78 / 2^138.985; proved in draft, AI-checked once |
| 128 bits, ordinary P2MR (format O, 256-bit tree), any n_v | **not reachable**: 2^108.50 (budget I), 2^104.50 (budget II), and 2^108.27 / 2^104.27 at n_v = 32 under AC with one chain; a real multi-target tree search of about 2^110 at 2^36 nodes |
| 128 bits, dedicated 40-byte program (format D40), n_v = 32 | **not met**: 2^123.27 (SP), 2^118.49 (AC two chains), 2^111.00 / 2^107.00 (AC one chain) |
| 128 bits, format D40, n_v = 40, for the terms of Theorem 1-Q / 1-Q' | **met for the theorem's terms** (per-query criterion, exact by log-convexity): crossovers of the displayed bound 2^140.50 (I) / 2^136.50 (II) with two chains, 2^140.26 / 2^136.27 with one chain under AC; bound 2^-25.0 / 2^-17.0 (two chains) and 2^-24.529242 / 2^-16.530315 (one chain, the round-9 reviewer's recomputation; N5) at Q = 2^128, log2 B(1) about -161 / -137; round 9: "GO" for the theorem's own terms (conditional on premise R, the population budgets, the wallet rules, the ROM, Fork excluded, Adv_fb symbolic); no human has checked it |
| 128 bits end to end, any deployment | **not established**. Round 15 (external, on revision 15, `PROOF-E2-QROM.md` revision 13 and `PROOF-E2-E2E.md` revision 9, all with their second parts): **NO-GO** for an unconditional claim; hash components meet the per-query criterion; ledger, binding and device obligations unpriced; no further blocking mathematical step in the hash bounds under their stated premises; its expository items made in revision 16 (unchecked). Check 11 (internal, on revision 15, `PROOF-E2-QROM.md` revision 13 and `PROOF-E2-E2E.md` revision 9): no break; one gap (Theorem 2 without LP0), one unclear definition (strict publication before tau), two errors of stale or contradictory status, residual wording and a nit on the binding limit, answered in the second parts (unchecked). Check 10 (internal, on revision 14, `PROOF-E2-QROM.md` revision 12 and `PROOF-E2-E2E.md` revision 8): no break, every digit reproduced; three errors of propagation (TD missing from the E2E bounds, the QROM statements and sections 6, 7 and 9 here), two gaps (TD stronger than needed; delta_R on the uncapped run cited without the prefix route) and five nits, answered in the second parts (premise TV with CB added; unchecked). Round 13 (on revision 13, `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md` revision 7): **NO-GO** for an unconditional 128-bit claim (the composed hash bound meets the per-query criterion under the repaired premises; ledger, Bitcoin binding and device assumptions remain material); main theorem conditional GO under pre-opening transcript determination of body* (premise TD, revision 14); Theorem F GO; recovery GO for RC(i), quantitative GO for RC(ii) and BB with local edits (made in `PROOF-E2-E2E.md` revision 8 and `PROOF-E2-QROM.md` revision 12, unchecked). Round 12 (on revision 12, `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6): **NO-GO** end to end (ledger events and operational assumptions unbounded); main theorem conditional GO; Theorem F GO for Forge^end and Forge^acc; recovery GO for provenance, quantitative GO only after the specified corrections, which `PROOF-E2-E2E.md` revision 7 and `PROOF-E2-QROM.md` revision 11 draft (unchecked); revision 13 of this note makes the ledger, reorganisation, definition and scope items (unchecked). Check 9 (internal) on those three revisions: no break, every digit reproduced; one gap (TB not carried to real wallets, now charged), one error (this note's stale revision-6 citations, now fixed), one unclear point (N_X in the reference run); answered in the second parts (unchecked). Round 11 (on revision 11, `PROOF-E2-QROM.md` revision 9 and `PROOF-E2-E2E.md` revision 5): **NO-GO** end to end (the recovery reduction and the excluded ledger events); main theorem conditional GO; Theorem F GO after local corrections; recovery GO for provenance, quantitative part held. After round 11: `PROOF-E2-E2E.md` revision 6 rebuilds Theorem RC and Lemma BB's item 4 (Lemma DP) and makes Theorem F's corrections (game order, freshness), with no displayed digit moving (composed 2^-23.972237 / 2^-15.974472 at 2^128); this note's revision 12 qualifies Lemma K(b), states the ledger bound as Pr[BAD and not Fork] and adds the reorganisation rule (1.8); all of it checked once by an internal check (check 8: no break; three gaps,
one error, nits, answered in the second parts, 14.11, with no displayed digit moving and a new wallet rule RC3'), the
second parts by no one. After round 10: `PROOF-E2-E2E.md` revision 5 repairs Theorem F (V_F = 1,237 terminal calls; 2^-59.46 at 2^128, 2^-185 / 2^-169 at Q = 1, under RC5 and A_dev), rewrites Lemma W's step 5, withdraws its v2 and max forms, and adds birth binding with Theorem RC and Lemma BB: composed 2^-23.972237 (I) / 2^-15.974472 (II) at 2^128, max log2 B(Q)/Q -151.972 / ≈ -137.0, met; drafts checked once by an AI agent (check 7B: no break, three gaps closed in the final pass, unchecked), by no human or external reviewer; recovery restores only addresses inside their window and its liveness is not proved; the ledger stays an assumption. Round 10 (on revision 10 and `PROOF-E2-E2E.md` revision 4): **NO-GO** again: the recovery scan does not discharge DESC, Theorem F is "not yet correct as written" (no forgery; coupling, selection, extraction and timing repairs owed), Lemma W's optional v2 is false under its entropy premise (v1, the default, keeps its figures). After round 9: `PROOF-E2-E2E.md` revisions 3 and 4 repair F3 (randomiser, index rule) with a proof draft, Theorem F, 2^-59.46 at 2^128 and 2^-185 / 2^-169 at Q = 1, conditional on one signature per key and the device assumption A_dev (no undetected clone or rollback); Lemma W repaired (step 4 by a coupling in revision 4); recovery policy RC1 to RC6; all checked once by an AI agent (check 6, no break), none by a human or an external reviewer; ledger still an assumption. Round 9: **NO-GO** (F3's estimate withdrawn after a chosen-message collision attack of about 2^106.7 evaluations; Lemma W needs local repairs; recovery needs invariants, premise DESC; ledger conditional). The reviewer's repaired composition of E2 with Lemma W (delta_R charged, Adv_fb^Q symbolic): 2^-23.973593 (I) / 2^-15.974477 (II) at 2^128, max log2 B(Q)/Q about -151.974 / -137 (N5). Before round 9 (round 8 and check 5 agree): `PROOF-E2-E2E.md` revision 2: hash components composed with 320-bit roots meet the criterion (2^-23.97 / 2^-15.97 at 2^128), but the recommended fallback's security is a sketch, Lemma W is a draft whose source theorem is not yet quoted from the paper, Fork and content binding are assumptions, format D is not a deployed witness version, and no human has reviewed any of it |
| Seed guessing (W6) | excluded from the theorems; end to end, W6' (320-bit QW1 roots, entropy inputs of at least 320 bits) and Lemma W in `PROOF-E2-E2E.md` (proved in draft); 256-bit seeds fail the composed criterion, tweaked or not; revision 6's "every hierarchical wallet" was too broad (round-8 item 11) |
| Probability of Fork, price of an eclipse under W2 | not bounded; idealised reorg estimate only; eclipse wording corrected |
| Single-chain variant | covered by the same classical proof (key tweaked); saves n_v / 4 vB per input in format D, and in format O n_v bytes of A and n_v bytes of S, n_v / 2 vB in all (20 vB at n_v = 40); its quantum figures are the AC one-chain rows (Theorem 1-Q') |
| Self-carry (W8) | outside the theorems; forward dependency stated |
| Costs | recomputed (1.5.4) and reproduced from byte-level serialisation by the checker and by the round-7 reviewer; carrier allowance is a cost model, not certified; the D40 single-chain headline (+23.9 %, 190.82 vB; 191.07 vB rounded) is a modelled weight comparison with the caption of 1.5.4, not a security level |
| Whole-B salt, explicit relative index (reviewer's suggested simplification) | sketch (`PROOF-E2-QROM.md` 7.2, the same word there): not adopted, needs a new proof; improves no headline figure; revision 7 / QROM revision 5 keep a candidate-leaf prefix-collision event, whose omission overstated it (round-8 item 10; Z7) |

Open, in external review round 15's priority order (revision 16; the same order as round 14's, which revision 15
used; the items of earlier lists are kept under the heading they belong to):

1. **Close the ledger proof.** Revision 15 writes the release-frozen terminal predicate through the games (Fork_P,
   Lemma FP; 2.2), so the theorems no longer need a stopped experiment: Pr[BAD] <= B(Q) + Pr[Fork or not LP0]. What is
   owed is a bound on that probability, **Pr[Fork or not LP0], over the population and the horizon** (round 15:
   per-tier common prefix, signer eclipse, timely bodies and verdicts); the same term is what a conditional statement
   needs, Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork] (2.2, revision 16). The strengthened body selection is premise TD (2.2, revision 14), with TV
   with CB as a second sufficient condition (CB is charged anyway; as round 14 notes, the TV-with-CB improvement is an
   inclusion between unions of events and does not order sums of individual probabilities). Population-wide and horizon-wide bounds are owed for common-prefix failure at
   depth M_T + 1 at every release (per tier, or a uniform CP(min M_T)), signer eclipse despite W2's header rule, and
   pre-release and timely availability of bodies and verdicts (AV, TD); the model supplies no numerical guarantee for
   any of them. Also: a bound or price for Fork, eclipse included; a network theorem of the form
   Pr[h_b > h_view + W] <= eps_lead, or a stronger inclusion assumption, for any positive liveness margin; a justified
   value of the broadcast margin W or the signer lag Delta; an implementation of 1.8 and test vectors with
   reorganisations at both window edges.
2. **Bitcoin content binding (CB), within the remaining budget** (round 15: a valid-body binding reduction or a
   quantitative assumption; the binding, ledger, device and hash terms must fit the same Q 2^-128 for every Q).
   `PROOF-E2-E2E.md` 6.4's generic 8 (Q + 1)^2 2^16 / 2^256 reaches 1 near
   Q = 2^118.5 and stops certifying the per-query criterion near 2^109 (D6; round 14: for 2^16 targets the last
   certified integer Q of the binding term alone is 2^109 - 3; with the composed hash bound B_comb added, the sum meets
   Q 2^-128 only up to 2^(109 - 1.672e-13) (I) and 2^(109 - 4.274e-11) (II), whose last integers lie about 2^66.03 and
   2^74.03 below 2^109, `proof_e2_r15b.out` G3). It needs a stronger argument or an explicit Bitcoin binding assumption, and any
   binding allowance must leave room in the same Q 2^-128 budget (round 14). The witness commitment is a 32-byte
   double SHA-256. These crossovers (2^109 - 3, and the composed ones) are those of a **fixed-target estimate**: the
   generic bound counts second preimages of N = 2^16 fixed target nodes. Pricing CB for **adversarially chosen
   headers and valid bodies** is a different statement and needs a reduction from a second valid body under a header
   to a property of the hash path, through the BIP 141 witness commitment (32-byte double SHA-256) and the structure of
   valid transactions; no such reduction is written (round 15; open). The figures do not move.
3. **Wallet premises and recovery scope.** Root entropy and side information (W6', 320-bit roots); persistent
   one-time signing state, anti-cloning and anti-rollback (A_dev), with an irrevocable state update before a signature
   is released (the RFC 8554 style requirement); NV(W); recovery liveness of a restored wallet; a specified stateless
   recovery leaf for coins outside the delayed-path window (`PROOF-E2-E2E.md` 5.4); premise R for any post-quantum
   leaf other than F3.
4. **Implementation and review.** Specify and test D40 and the 0xC8 verifier (a consensus specification of the F3
   fallback leaf under Leaf40, `PROOF-E2-E2E.md` 4.5; a full consensus specification of format D; independent
   consensus vectors at both window edges); check wallet and consensus code against the model; state the SHAKE256 /
   QROM instantiation assumption; independent human cryptographic and consensus review of every note (none has had
   one).

Also open (not ranked by round 14): an external check of revision 15 (the release-frozen P, Fork_P, Lemma FP, the
restated theorems and the BAD(iii) scope; checked once internally, `PROOF-E2-CHECK11.md`, no break; its second part
unchecked), of `PROOF-E2-QROM.md` revision 13 and of `PROOF-E2-E2E.md` revision 9 (its displays restated with Fork_P
and round 14's local edits made there; checked once internally with this revision); an external check of revision 14 (premise TD, R4, the Forge^acc inclusion; its
second part: premise TV with CB and the TD propagation, internally unchecked), of
`PROOF-E2-E2E.md` revision 8 and of `PROOF-E2-QROM.md` revision 12 (round 13's local edits to RC(ii) and Lemma BB:
the TB prefix event, the sharper discard bound, eps_TB in the uncapped displays, the salt-domain weighting, Lemma DP's
wording), and of the earlier revisions listed in section 14 that no reviewer has re-examined since (revision 11's Fork
with valid published bodies, Fact F2, Lemma BCP and its corollary, the pre-sampled re-count; revision 12's Lemma K(b)
qualification and 1.8; revision 13's ledger inclusion, 2.4 and the recovery scope wording); a reading of the
published version of Zhandry's collision paper (paywalled; the reviewer's reading is used); a quotation of Ambainis,
Hamburg and Unruh 2019, Theorem 3 from the paper (Lemma W); Lambda chosen at creation without birth binding; confirm
BIP-360's unknown-leaf-version rule and the placeholders 0xC6 / 0xC7; choose the format, n_v and the chain variant;
measure chain-step speed; specify the signer's header proof and PSBT fields.

## 13. Revision 2 (findings of `PROOF-E2-CHECK.md`)

| # | Finding (severity) | What was done |
|---|---|---|
| 1 | QROM: no term for a second preimage of a chain value (error) | **Fixed.** Term 8 (Q + 1)^2 m 2^-n in eps_G, from Lemma S (Q3(b)). "Best attack" sentences rewritten (sections 0, 5, 7). Check PRE. |
| 2 | Single-chain variant not covered: untweaked key (error) | **Fixed.** Key input `sigma || le24(e) || f || g` in both variants (1.3, V6); E_k = m q_k 2^-n. Sim rerun for both variants and both profiles; check K3. |
| 3 | Lemma C: target sets from up to 64 views (gap) | **Fixed.** rho_g is the earliest release of an epoch >= e; T(X) is the union over members; bound 64 q_c N_e 2^-320 (2^-166.2 at 2^128); QROM lambda = 64 N_e 2^-320 (2^145.6). Case B now splits on agreement at h_r, as finding 19 noted. |
| 4 | Rest of the tree unspecified; classical leaf allowed by `spec.md` (gap) | **Fixed.** Tree fixed in 1.3, rule W7 (post-quantum leaves only), BAD(iii) and Theorem 1 restated; a classical leaf is out of scope. |
| 5 | Two definitions of the salt (unclear) | **Fixed.** Depth exactly 1 (V1, V5); sigma is the first 16 bytes of the only path node B. |
| 6 | 128 bits not met for E2's own terms (gap) | **Fixed in wording, and addressed by a parameter.** n_v = 32 is stated as "not met" (2^123.3); the new profile n_v = 40 meets it for E2's own terms (2^145.6) at +4 vB per input and a Keccak-f per step. The inherited tree term and the seed stay below 128 bits and are labelled so. *(Revision 4: "+4 vB" is the D32 figure; in format O, n_v 32 to 40 costs +8 vB per input with two chains and +4 with one, 1.5.4.)* |
| 7 | Step Q2 a sketch, with two missing parts (gap) | **Fixed.** Part (a): Lemma H, the plain hybrid, which holds for sets that change per call. Part (b): Claim Q2.1 bounds each call's hit probability in the G-run directly, so AHU's search bound is not needed. The searches (records, second preimages, tree) are Lemma S. Theorem 1-Q is now marked proved, with the note that this revision is unchecked. |
| 8 | BAD(ii) undefined with the fee ladder (unclear) | **Fixed.** tx_o(I, j) defined in 1.4; BAD(ii) and case A1 use it. |
| 9 | Eclipse branch of Fork has no price (gap) | **Fixed in the rule, price left open.** W2 header rule (real difficulty from a recent checkpoint); section 6 estimate marked conditional on it; eclipse price listed as open. |
| 10 | Mixed-P groups usually have no common window (gap) | **Fixed.** V7 requires one P per group; Theorem 2 extended to groups (window P - max M_T); sim S9 rewritten; check GRP. |
| 11 | Spec allows 12-word seeds (gap) | **Fixed.** W6: at least 256-bit seeds; the seed term is named as excluded and inherited (sections 3, 9). |
| 12 | Notation g_0' (unclear) | **Fixed.** g_key' in V5 and V6. |
| 13 | Differences from the sources not listed (unclear) | **Fixed.** Rows for the Lambda set, the pcode without D, S_max and the halved lifetime, domain names, ladder field sizes, and the revision-2 changes (1.7). |
| 14 | Summary drops a term; (1 + o(1)) (unclear) | **Fixed.** Section 0 gives eps_cl in full; c_F made explicit in Lemma K. |
| 15 | Q1 not exact under collisions (unclear) | **Fixed.** Pr[E_coll] <= (N_A (2L + Lambda L + 2))^2 2^-(n+1) added (2^-153.8 at n = 256). |
| 16 | R_max as a censorship vector (unclear) | **Fixed.** Named in sections 6 and 7: a freeze priced at the record fees. |
| 17 | Lemma K for two chains (ok) | No change needed. |
| 18 | Lemma T, A2, B2, F1 (ok, one precision) | Precision adopted: rho_2 precedes the first output of the witness (tau_w). |
| 19 | Case split of Theorem 1 (ok, one remark) | Remark adopted: B1 uses only agreement at h_r. |
| 20 | Theorem 2 arithmetic (ok) | No change needed. |
| 21 | Numbers (ok) | Several numbers change with the fixes (classical records 2^-166.2, intents 2^-257, QROM crossing 2^123.27 at n = 256); all regenerated in `proof_e2_bounds.out`. |
| 22 | Tools cited (ok) | Tools updated: AHU no longer used in a step; the hybrid (BBBV, Unruh), Zhandry 2012 and 2015 cited where used. |
| 23 | Simulator scope (ok, remark) | Left as is and stated in section 11: the simulated adversary does not try hash events or its own group records. |

Nothing was disputed. One change goes beyond the checker's text: the hiding constant is 2 Q rather than
4 (Q + 1), because Lemma H replaces the semi-classical lemma; with the checker's own corrections and the old
constant the n = 256 crossing would be 2^122.38 (`proof_e2_bounds.out` 6), with the new constant it is 2^123.27.

Rows 1, 6, 7, 15 and 21 of this table rest on the quantum proof or its figures. Revision 3 withdrew them with
revision 2's quantum proof; `PROOF-E2-QROM.md` revision 2 reinstated the figures 2^123.27 and 2^145.57 under SP with a
new proof (section 5, section 14.1), which the round-7 review found incomplete; `PROOF-E2-QROM.md` revision 3 re-proved
them in draft (section 14.2), and `PROOF-E2-CHECK4.md` checked that revision (section 14.3).

## 14. Revision 3 (round-6 external review, `REVIEW-R6.md`)

Every non-quantum item was done in this note in revision 3; the quantum items (item 2 and the quantum paragraphs of
the review) were repaired in `PROOF-E2-QROM.md`, and revision 4 brings section 5 in line with it (14.1, finding 4).
Nothing in the review was disputed. The table below is revision 3's record; the right-hand column of row 2 is
superseded as marked.

| # | Review item (severity) | What was done |
|---|---|---|
| 1 | Witness incompatible with BIP-360 (blocking) | **Fixed in the specification.** Format O: witness [A, S, control] with the literal committed S; the leaf-0xC6 rules check the chain values against the anchors in S (V5-O). Reconstruction kept only as format D, a separate witness program, in two widths, D32 and D40 (40-byte program, Leaf40 and Branch40 throughout) (1.5). Byte layouts for both; the review's cost table recomputed and every row reproduced (`proof_e2_r3.out` 1, 2); costs adopted in sections 0, 1.5.4 and 8. "Old nodes see an unknown leaf version and accept" removed; the soft-fork condition is stated as BIP-360's unknown-leaf-version rule, to be confirmed. |
| 2 | Claim Q2.1 false (blocking) | **Revision 3:** Claim Q2.1, Theorem 1-Q and the figures 2^145.57 and 2^123.3 withdrawn; counterexample written out in 5.1. **Repaired in `PROOF-E2-QROM.md`:** a per-key counter mask (Lemma L), Theorem 1-Q proved under SP with the same figures, Theorem 1-Q' under AC (revision 4). |
| 3 | Theorem 2 false for late releases (blocking) | **Fixed.** L3 is now the release deadline t_rel + C <= (e + 2) P - 1 (C <= P - M at the earliest release); W2 recommends the earliest release; theorem re-proved (section 6). Counterexample added as a negative test (`proof_e2_r3.py` 5; sim S10 with the real validator). |
| 4 | Classical marginal bounds invalid (major) | **Fixed.** Theorem 1 re-proved in one experiment G' (4.1): owner values sampled fresh, non-owner calls at unexposed owner points answered from a separate table, identical to the real experiment until B_hit or B_coll (fundamental lemma); every event of 4.2 bounded in G' at the moment its later value is sampled, across all oracle types, none conditioned on the absence of another; the review's example worked through in 4.2. Lemma K(c) now takes authenticated anchors as a premise, supplied by the tree step (4.3 step 1). c_F removed (no longer needed). Bound and numbers recomputed (`proof_e2_r3.out` 4). |
| 5 | Owner-owner intent collisions omitted (major) | **Fixed.** B_I covers all pairs: (q_I + N_I)^2 2^-513. tx_o(I, j) defined through the stored owner template (1.4, 2.4, Lemma I). |
| 6 | Tree generation collisions (major) | **Fixed.** B_tree counts owner-owner pairs and owner-versus-non-owner pairs, discarded candidates included (N_T'), with the chronological "later value is fresh" argument and adaptive generation (4.2 event 7). The quantum Q3(d) remark is part of the withdrawn section. |
| 7 | Group CP condition (major) | **Fixed.** Theorem 2's L4 requires no Fork at every release at a member address, each at its own tier, or fresh addresses; shown in `proof_e2_r3.py` 6 that CP(max M) is not enough; section 2.2 paragraph added. |
| 8 | Authorized conflicting spends (major) | **Fixed.** L5 (no input consumed by another transaction, fee competitive) and the alternative conclusion without it ("tx* confirms, or an input is consumed by an authorised transaction"); the carrier must stay valid through its interval (L1). |
| 9 | Tree layer below 128 bits (major) | **Fixed in the analysis.** Section 5.5: crossovers for 256, 296, 320, 384 bits at three populations; 48 bytes is not needed and cannot be encoded (programs are 2 to 40 bytes); widening only the outer root is insufficient; fallback key commitments need their own analysis. Stated: format O cannot reach 128 bits; format D40 with n_v = 40 is the only candidate, not established. |
| 10 | "Independent per-coin keys" overstates (correction) | **Fixed in wording.** Address/epoch separation, address as disclosure unit, outpoint bound in the record; single-release isolation, intermediate epochs protected by closed windows (1.7 row 1, Lemma K(b), section 7). |
| 11 | Self-carry is a forward dependency (correction) | **Fixed in wording.** Rule W8 states the dependency, the ladder's txid effect and the four options; self-carry is outside the theorems. |
| 12 | Freeze-only conditional; eclipse wording (correction) | **Fixed.** Section 6: attempts expire, retries bounded by the address's L epochs and the horizon, a censoring majority can create Fork, retention does not extend authorisations. Eclipse wording corrected in 2.2, 6 and 7: the header rule does not show the attacker is M blocks ahead. |
| 13 | Totals, populations, retries (correction) | **Fixed.** Two stated budgets; revision 2's inconsistent population noted; constant terms (salt 2^-161 or 2^-137, owner collisions) included in every total of 4.3; the carrier accounting written out (1.5.4, 407 vB carrier, allowance by batch size); finite lifetime qualified (section 6). The salt residual's effect on the withdrawn quantum table is recorded in 5.1. |
| - | Quantum pieces judged usable (Lemma H, Lemma S) | **Kept** with the review's hypotheses H1 to H3 and S1 to S5 stated (5.2, 5.3); the factor-two remark added; their application to E2 marked as not done. Q1's unconditioned coupling and the explicit collision constant 216 (q + 1)^3 / N listed for the repair (5.1). |
| - | Suggested public status | Adopted in substance in section 0: a candidate signature-free, epoch-delayed spending design with a conditional classical safety argument; no 128-bit post-quantum security proof is claimed. |

Not done in revision 3: the quantum repair; a recheck of this revision; format D's post-quantum leaves; any
measurement.

### 14.1 Revision 4 (second AI check, `PROOF-E2-CHECK3.md`)

The checker (an AI agent, not a human) examined revision 3 and `PROOF-E2-QROM.md` revision 1: 17 findings, 1 error,
2 gaps, 6 unclear, 8 ok; no break of the quantum argument; every script and saved output reproduced. Each finding,
and what was done (fixed / disputed / left open). Nothing was disputed.

| # | Finding (severity) | What was done |
|---|---|---|
| 1 | Formats O and D and the cost table (ok) | No change. The checker's byte-level serialisation reproduces every row of 1.5.4. |
| 2 | Record-hash inputs can hold 255 member fields, not 64; "at most 64 fields" false in both proofs (error) | **Fixed** by the checker's preferred route: member fields exist only for well-formed inputs (exact length, 1 <= n <= 64; 1.4); every other input has none, is answered by H in the masked run, and is outside B_pre, B_rec, S, D_c (4.2 items 4 and 6; `PROOF-E2-QROM.md` sections 2, 3, Corollary P, 5.2 (c)). No figure changes; the rejected alternative would give 2^122.38 at n_v = 32 (`proof_e2_r4.out` R1). |
| 3 | The quantum theorem needs every address fixed before the first call (A1, now SP); a wallet that keeps creating addresses is only a sketch (gap) | **Fixed.** SP named in every quantum claim (sections 0, 5, 12; `PROOF-E2-QROM.md` status table, 0, 6). Theorem 1-Q' under AC written and proved in `PROOF-E2-QROM.md` section 9: candidate keys masked from setup (factor L in the hidden mass), candidate leaf inputs masked until creation, the chosen leaf value drawn at setup by deferred sampling (Lemma D), owner tree collisions bounded in the masked run. Values: n_v = 40 unchanged in substance (2^145.53, D40 2^140.50 / 2^136.50), n_v = 32 2^118.49. **Left open:** Lambda chosen at creation; no one has checked Theorem 1-Q'. While writing it we found that the classical key term needs a factor L in the single-chain variant under adaptive creation (4.2 item 3; `proof_e2_r4.out` R6); no verdict changes. |
| 4 | `PROOF-E2.md` says the quantum theorem and its figures are withdrawn while `PROOF-E2-QROM.md` proves them (gap) | **Fixed.** Sections 0, 1.1, 1.7 row 15, 5 (header, 5.1 title and last paragraph, 5.3 "Factor", 5.4, 5.5), 7, 9, 11, 12 and 13 now state the proved results under SP and AC, the unchecked status of AC, and what stays open. |
| 5 | QROM section 3: one sentence says H where W is meant (unclear) | **Fixed** in `PROOF-E2-QROM.md` section 3. |
| 6 | Intent event undefined for superposition calls; constant 216 untraced (unclear) | **Fixed in part.** Event (e) now covers classically evaluated templates only, with the reduction outputting them (`PROOF-E2-QROM.md` 5.2). The constant 216 is **left open** (not traced to a numbered published statement), said so, and shown not to matter: any constant up to 2^60 keeps that term beyond 2^150. |
| 7 | L4 says more than the CP condition gives; Theorem 1 only needs no Fork at the spent coin's address (unclear) | **Fixed.** Fork_alpha defined (2.2); Theorem 1 stated per address (section 4); L4 is now "no Fork_alpha at every member address", which CP(M_k) at every release at member k implies (section 6). |
| 8 | Theorem 2's proof says more than L2 gives about where the record lands (unclear) | **Fixed.** The record's place in the final chain is derived from L3 and L4; L1 and L2 only make L3's premise reachable (section 6). |
| 9 | "128 bits met" needs its convention; at 2^128 calls the D40 bound is 2^-17 (unclear) | **Fixed.** Convention stated (bound at most Q 2^-128 for every Q <= 2^128, constants at most 2^-128) and the value at Q = 2^128 printed beside every verdict (section 0, 5.5, 12; `PROOF-E2-QROM.md` 6; `proof_e2_r4.out` R3). |
| 10 | Small items (unclear): (a) K = 3071 in `proof_e2_r3.py`; (b) single-chain saving worded wrongly in 12; (c) "A1" names two things; (d) section 13 row 6 stale | **Fixed.** (a) script corrected to 3072 and rerun, no figure moved; (b) row rewritten (n_v bytes of A and n_v bytes of S, n_v / 2 vB); (c) the assumption is now SP in `PROOF-E2-QROM.md`, A1 stays the case name; (d) row 6 annotated with the format O figure (+8 vB). |
| 11 | Review item 3: Theorem 2 with the release deadline (ok) | No change. |
| 12 | Review items 4, 5, 6: classical Theorem 1 (ok, subject to finding 2) | Finding 2 fixed; no other change. |
| 13 | Review items 7, 8, 10 to 13 (ok; item 7 wording, finding 7) | Finding 7 fixed. |
| 14 | Review item 9: tree width and D40 (ok) | Status rows updated to the quantum proof's figures (section 5.5). |
| 15 | QROM Lemmas A, H (averaged), L and Corollary P (ok; Corollary P, finding 2) | Finding 2 fixed in Corollary P. |
| 16 | QROM Lemma S' and its use (ok) | No change. |
| 17 | Numbers (ok) | No change; new figures for AC in `proof_e2_r4.out`. |

Not done in revision 4: a check of Theorem 1-Q' and of these changes by anyone; Lambda chosen at creation; the
post-quantum leaves under Leaf40; a bound on Fork; the seed term; any measurement; any human review.


### 14.2 Revision 5 (round-7 external review, `REVIEW-R7.md`)

The round-7 reviewer examined revision 4 and `PROOF-E2-QROM.md` revision 2, found no efficient theft attack, accepted
the counter mask's mechanism, Lemmas A / A', H, S' and D under stated hypotheses, the release deadline's shape, the
protocol case analysis and the byte counts, and rejected the 128-bit claim on specific defects. This revision does the
non-quantum items in this note. The quantum items (1, 2, 3, 9 and the quantum part of 10) were repaired at the same
time in `PROOF-E2-QROM.md` revision 3; this table is revision 5's record and its "under revision" entries were
completed there (section 14.3 says what changed since). Nothing was disputed. Revision 4 is kept as `PROOF-E2-r4.md`.

| # | Review item (severity) | What was done |
|---|---|---|
| 1 | Lemma L (SP): exact independence false on collision histories (blocking) | **Under revision in `PROOF-E2-QROM.md`.** Here: section 0, 5, 9, 12 mark Theorem 1-Q as under revision, quote the counterexample (section 5) and the repair route (Good-event exchangeability, sampling without replacement, Good-projected hybrid, simulator on bad branches). |
| 2 | Lemma L' (AC): counterexample via a candidate output equal to the chosen key (blocking) | **Under revision in `PROOF-E2-QROM.md`.** Here: counterexample quoted (section 5), Theorem 1-Q' marked under revision, the candidate-collision term J^2 / 2^321 named; `proof_e2_r4.py` R4 marked as not exercising it (section 11). |
| 3 | Counters exceed 64 under AC (definition error) | Under revision in `PROOF-E2-QROM.md`; noted in section 5. |
| 4 | Classical Fact G false; stopping not defined (blocking) | **Fixed in 4.1 and 4.2.** Fact G withdrawn, with the reviewer's two-query counterexample written out. New detached experiment G_det: one table for non-owner calls except at exposed owner points; an explicit **programming-overlap rule** (an earlier non-owner call that lands on a point which later becomes an owner input is charged as B_hit at the moment the owner point comes into existence, and the run stops there); a written coupling claim with its case proof; the stopped experiment with Flag = B_hit or B_coll or B_pre (revision 5 called it aligned with `PROOF-E2-QROM.md` section 8, a deleted sentence; corrected in revision 6); **Fact D** (in G_det the view is a function of H and exposed values only, on every branch), proved. Every event bound of 4.2 re-derived in G_det from Fact D or freshness, overlap included: B_hit at tops, steps and keys (m 2^-n per call; revision 5 had L 2^-n per key call before creation with a single chain, removed under W10 in revision 6), B_pre (64 m 2^-n per call, keys of later addresses included), B_out, B_rec, B_tree (one table, no flag), B_I, B_coll, B_salt. eps_cl unchanged. Checks: `proof_e2_r5.out` F1 (counterexample, exhaustive), F2 (G_det independent of the hidden key for every adaptive second call; real = G_det on every unflagged assignment; Pr[flag] <= 2^-n per call). |
| 5 | Repeated owner evaluations got fresh values (coupling) | **Fixed.** Owner values indexed by labels and memoised (repetition); accidental aliasing (two labels, one point) shown to imply B_coll (4.1). F3: revision 4's change (2) differs from the real experiment in 12 of 16 toy assignments with no flag; memoised labels in none; aliasing only on B_coll. |
| 6 | "Without L5" corollary false; group union (liveness) | **Fixed.** L5 split into L5a (non-conflict validity: nLockTime, sequence locks, other inputs, amounts, fee premise) and L5b (no input consumed); the alternative conclusion drops only L5b. For groups, one global bound eps_cl + Adv_fb through the per-address form of Theorem 1 (section 4), no factor of the group size. nLockTime negative test: sim S11 (real validator) and F5. |
| 7 | L2's tip ambiguous; stale signer (model clarification) | **Fixed.** Heights h(tau) on the final chain defined; L1 and L2 stated on it; L3 now requires max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1 with h_b the final chain's height at broadcast, or, with a stated signer lag Delta, t_rel + Delta + C <= (e + 2) P - 1. W2's timing note and section 8 updated. Negative test P = 6, M = 3, C = 3, e = 0, signer at 8, network at 20: sim S12 (real validator) and F6 (2,548,882 cases: revision 4's condition wrong in 184,585, revision 5's in 0; the lag form sufficient in all). Delta itself is an assumption, not proved. |
| 8 | Salt distribution (accepted salts assumed uniform) | **Fixed by a wallet policy.** W9 (1.6): candidates may be discarded only for reasons that do not read the root, plus within-wallet duplicate rejection, with new derivation indices; no grinding, no dependence on other wallets. 4.2 item 1 proves N_A^3 2^-257 under W9 (2^-161 at budget I, 2^-137 at budget II) and shows the naive candidate figure N_T'^3 2^-257 = 2^-125 at N_T' = 2^44, which fails the 2^-128 residual criterion and which W9 avoids. F4: toy, W9 0.023 against the bound 0.031, root grinding 0.997. The whole-B salt is named as an alternative, not adopted (1.7 row 23). |
| 9 | S1' needs w <= t (small lemma mismatch) | Under revision in `PROOF-E2-QROM.md`; noted in section 5 and 12. |
| 10 | Single-chain headline inherits two-chain numbers; label crossovers | **Done in this note's wording.** Every quantum figure is labelled "crossover of the displayed upper bound", with the proof under revision; the reviewer's single-chain AC figures (2^140.26 / 2^136.27, bound 2^-24.5 / 2^-16.5 at Q = 2^128) added in sections 0, 5.5 and 12; the criterion is stated over 1 <= Q <= 2^128 (section 0). The B(Q)/Q check over Q belongs to the quantum revision. |
| - | Headline wording | **Fixed.** Section 0 and 1.5.4 give "+23.9 % (D40, n_v = 40, single chain)" as a modelled weight comparison with the reviewer's caption (1 input, 2 D40 outputs, batch-100 registration, no ladder, 407 vB carrier, delayed path without retries or fallback), not a "full 128-bit option"; 190.82 vB, and 191.07 vB (+24.1 %) after rounding the spend transaction from 176.75 to 177 vB; equal weight is not equal fee percentage. F7 recomputes it. |
| - | Suggested simplification (whole-B salt, explicit relative index) | Recorded as a conjecture (section 12; "sketch" since revision 6, the word `PROOF-E2-QROM.md` uses); not adopted, needs a new proof. |
| - | Reviewer's public status | Adopted verbatim in section 0. |

Not done in revision 5: the quantum repair itself (in progress elsewhere); a check of this revision by anyone; a proof
of a signer-lag bound; Lambda chosen at creation; the post-quantum leaves under Leaf40; a bound on Fork; the seed term;
any measurement; any human review.

### 14.3 Revision 6 (third AI check, `PROOF-E2-CHECK4.md`)

The checker (an AI agent, not a human) examined revision 5 and `PROOF-E2-QROM.md` revision 3: 18 findings, 0 errors,
3 gaps, 2 unclear, 13 ok; no break; every script reproduced; its own `proof_e2_check4.py` passes 22 of 22. Each finding
that asked for a change, and what was done. Nothing was disputed. Revision 5 is kept as `PROOF-E2-r5.md`. Nothing
below has been checked by anyone.

| # | Finding (severity) | What was done |
|---|---|---|
| 9 | G_det: no tie rule, no raising time for B_pre's "not yet fixed" part, B_rec bound needs "not Flag" (unclear) | **Fixed in 4.1, 4.2 and Lemma C.** (a) Tie rule: a fixed public order of label names (address, label type, position), the order `PROOF-E2-QROM.md` uses, in both experiments; a non-owner call at a point that is both an exposed and an unexposed label is answered by the exposed label, so Fact D stays true on every branch (Y3 shows that answering H there would leak). (b) B_pre is listed among the flags, raised at the call for a hidden key and when the key is fixed for a key not yet fixed. (c) Lemma C says |T(X)| <= 64 N_e outside B_coll and 64 m N_e on it; item 6 bounds Pr_det[B_rec and not Flag], which is what the stopping inequality uses; the 4.2 preamble says so. No figure changes. |
| 11 | 4.2 items 3 and 4 treat the choice of e_0 differently (gap) | **Fixed by stating one assumption.** W10 (1.6): every wallet and signer choice reads no unreleased hidden value. Fact D, item 3 and item 4 all use it; item 3's union over the L indices is dropped, so the single-chain key term is m q_k 2^-n again and Theorem 1's bound is the same for both chain variants and for late-created addresses. Stated what dropping W10 for e_0 alone would cost: 2^-111.0 instead of 2^-120.9 at n_v = 32, q = 2^128 (2^-175.0 at n_v = 40), and a toy where a wallet that reads its chain values to pick e_0 reaches 1 - (1 - 1/N)^L (Y1). |
| 12 | L5a folds the fee premise into validity, L2 does not name it (ok, optional) | Done: L2 now requires the transaction to be valid and fee-competitive. |
| 13 | Theorem 2's h_b counts withheld blocks, so the wallet cannot observe it; W2's "check the network's height" does not establish L3 (gap) | **Fixed by stating it.** L3 kept as a hypothesis and marked not observable (section 6, W2). Added the observable form max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1, which implies L3 under the stated, unverifiable network assumption h_b <= h_view + W. Theorem 2's status is now "proved under an unverified network assumption" (sections 0, 6, 8, 9, 12). Y2: over 223,020 cases the margin-W rule is never wrong with at most W unseen blocks and wrong in some case with W + 1; the W = 0 rule is wrong in some case for every withholding from 1 to 7. Withholding more than W blocks gives a freeze, not a theft. |
| 14 | W9 assumes different wallets have distinct root inputs; the quantum file still says W0 to W7 (gap) | **Fixed.** 4.2 item 1 states the premise: equal root inputs of two wallets need an owner-owner tree collision below them (B_tree, already in eps_cl) or equal post-quantum leaf data (a seed coincidence, excluded with W6); W9's text points to it. `PROOF-E2-QROM.md` revision 4 says "W0 to W10" in sections 0 and 9 and cites W9 and this premise for B_salt (sections 0, 2, 6, 10). |
| 15 | Stale cross-references (unclear) | **Fixed.** 4.1 no longer cites a deleted sentence of the quantum file's section 8; every "being revised in parallel" is replaced by the actual status (sections 0, 5, 5.3, 5.4, 5.5, 7, 9, 11, 12, 13, 14.2); the quantum file points to this revision; the b = 256 rows are given per model in both files (at n_v = 32 the AC one-chain row is 2^108.27 / 2^104.27, not 2^108.50 / 2^104.50); the quantum file calls the signer's view View(tau). Y5 checks the phrases. |
| 7 | The endpoint maximum of B(Q)/Q holds exactly, not just on the grid (ok, optional) | Done in `PROOF-E2-QROM.md` section 6: B(Q)/Q is log-convex in log Q; Y4 checks convexity numerically on every row. |
| 17 | The optional whole-B-salt variant has two status words (ok) | Done: "sketch" in both files. |
| 1-6, 8, 10, 16, 18 | ok | No change. Finding 18's verdict is adopted in sections 0, 5.5 and 12: met for the theorem's terms at D40, n_v = 40, conditional on drafts only AI agents have checked; not met at n_v = 32 or b = 256; end to end not established. |

Not done in revision 6: a check of these changes by anyone; a value for W or Delta with a justification; Lambda chosen
at creation; the post-quantum leaves under Leaf40; a bound on Fork; the seed term; the step from 27 to 216; any
measurement; any human review.

### 14.4 Revision 7 (round-8 external review, `REVIEW-R8.md`)

The round-8 reviewer examined revision 6 and `PROOF-E2-QROM.md` revision 4: "GO after the local corrections" for the
theorem's own terms, with no remaining fundamental counterexample to the Good/Good' argument, the projected hybrid or
the staged-search applications, and the D40, n_v = 40 figures reproduced (SP 140.4993 / 136.5000, AC one chain
140.2646 / 136.2652); end to end "not established". The reviewer's table lists eleven local corrections. Items 1 to 10
are made here and in `PROOF-E2-QROM.md` revision 5 (its section 16); item 11 and the end-to-end work (seed of 320
bits, public wallet tweak, derivation lemma, ML-DSA fallback, inner commitments, ledger) are in `PROOF-E2-E2E.md`,
written separately, and this note only points to it. Nothing was disputed; on item 8 we adopted a larger constant
than the reviewer proposed, after reading the published proof. Revision 6 is kept as `PROOF-E2-r6.md`. Nothing below
has been checked by anyone.

| # | Review item | What was done |
|---|---|---|
| 1 | AC key-point argument omits f hidden, g exposed | **Fixed in `PROOF-E2-QROM.md` 9.3:** three cases (f matches an exposed f_i; g matches an exposed g, the omitted case, index fixed and the hidden f_i must match; neither), m (1 + L/N)/N per point, and the coarse m L/N; eps_S' unchanged. Z1: exact masses, the omitted case has positive mass, every point within both bounds. |
| 2 | Lemma L too broad ("every register outside the owner's secret registers") | **Fixed in `PROOF-E2-QROM.md` 3:** stated for the public transcript and the adversary-accessible registers, private registers (V, H, R, W, owner memory, simulator randomness) traced out; the factorisation Corollary P uses written out; the proof's lazy-run step compares only those laws. The reviewer's example (c = H_c(X_K) correlates K with the table H) is quoted; Z2 reproduces it. |
| 3 | Classical salt cap used outside the stop set | **Fixed in 4.1 and 4.2:** B_salt is a causal stop (raised when a third accepted address repeats a salt); items 3 to 5 are bounded on the prefix before T_salt through "leading addresses" (the first two per salt, decided at acceptance, independent of the address's hidden values), without conditioning on the future; B_salt charged separately. Items 3 to 5 re-checked: each per-call bound is unchanged (m 2^-n, 64 m 2^-n per record call, m 2^-n per step call). Z3: an exact toy, 11/(8N) <= 2/N. eps_cl unchanged. |
| 4 | W10 wording | **Fixed:** "still hidden under the formal exposure definition" (W10, 1.6), with the reason (F, G are allowed inputs). |
| 5 | W9 presentation; distinct-root-input premise | **Fixed in 4.2 item 1:** the salt bound is proved from the conditional law of the next accepted salt given the whole history (uniform outside the wallet's own salts, normalisation 1 / (1 - N_w 2^-128)), then a chain rule over each triple. The premise is named R (fresh candidate root inputs), stated as an assumption beside the assumption on secrets, and marked as not implied by W6 (end-to-end discharge in `PROOF-E2-E2E.md`). Z4: the conditional law, exact. |
| 6 | L1/L2 "valid at every height" fails after an early confirmation | **Fixed in section 6:** "eligible until first inclusion" defined and used in L1, L2 and the proof. Z5. |
| 7 | L5a must require the funding outputs in the final chain | **Fixed in section 6:** L5a (i), funding at or below h* in `C_inf`; the reviewer's counterexample written out as a third negative test and run with the real validator (sim S13: no Fork_alpha, nobody consumes the coin, revision 6's L5a holds, the spend is valid at no height; control with the funding below the fork confirms). |
| 8 | Constant 216: wrong title; derive the constant | **Fixed in `PROOF-E2-QROM.md` 5.2:** Theorem 7.3 and Corollary 7.5 of Zhandry, "How to Construct Quantum Random Functions" (ECCC TR12-140): pi^2 (2q)^3 / (3r) < 27 q^3 / r. Zhandry 2015 (arXiv 1312.1027), Theorem 3.1: C' (q + 2)^3 / N for a domain of at most twice the range (the reviewer's 27 (q + 2)^3 / N; with (q + 2)^3 <= 8 (q + 1)^3 it gives 216 (q + 1)^3 / N), but 24 C' (q + 1)^3 / N = 64 pi^2 (q + 1)^3 / N for a general domain (its 3.3), which is HI's case. **Decision:** not tightened to 27; the term is now 632 (Q + N_I + 1)^3 2^-512. Recomputed: every displayed row unchanged to four decimals (Z6). The Bernoulli bound's source is also corrected (Zhandry CRYPTO 2012, restated as Theorem 7.2 of TR12-140). |
| 9 | "A real multi-target search matches" the tree crossover | **Fixed** in `PROOF-E2-QROM.md` 6 and here in 0, 5.4 and 5.5: the vulnerability stays, the exact match is withdrawn (N_T' counts discarded candidates; the constant 8 alone is 1.5 bits; Z8). |
| 10 | Optional 7.2 overstates | **Fixed in `PROOF-E2-QROM.md` 7.2:** candidate-leaf inputs are not tweaked by B, so equal (F, G) or G prefixes still alias; a prefix-collision event B_pref is kept (N_A^2 2^-(2n+1) or N_A^2 2^-(n+1)), or B must enter the leaf hash. Z7: the leak, posterior 1. |
| 11 | "Every hierarchical wallet has the same 2^112 attack" too broad | Not this note's work (`PROOF-E2-E2E.md`); the two sentences that said it (section 3, section 9) now carry the reviewer's wording and the pointer. |
| - | Theorem 2 latency; no observable deadline | **Added in section 6:** W + C <= P - M at the earliest release, with a table for P = 6 and 12 (W = 0 at P = 6, M = 3, C = 3; W = 6 at P = 12, M = 3, C = 3); a proved statement that no rule reading only the visible history establishes the deadline (two executions, one visible history); a positive margin needs a larger epoch, a stronger inclusion assumption, or a probabilistic network bound. Z9. |
| - | Public status | Section 0: the reviewer's line, with "AI-reviewed" replaced by "under review". |

Not done in revision 7: a check of these corrections by anyone; premise R for seed-derived wallets; a network bound
for a positive liveness margin; Lambda chosen at creation; the post-quantum leaves under Leaf40; a bound on Fork; the
end-to-end items (`PROOF-E2-E2E.md`); any measurement; any human review.

### 14.5 Revision 8 (fifth AI check, `PROOF-E2-CHECK5.md`)

An AI agent checked revision 7, `PROOF-E2-QROM.md` revision 5 and `PROOF-E2-E2E.md` revision 1 with its own script
(`proof_e2_check5.py`, 34 of 34). For the round-8 corrections: items 1, 2, 3, 4, 6, 7, 9, 10 and 11 made correctly;
item 8 correct, with one stale expansion and the constant C' not yet read from the ECCC report; item 5 made, but
premise R kept a clause that no bound charges. Revision 8 answers the findings that concern this note; those for the
quantum file are in its section 17, those for the end-to-end note in its section 9. Nothing is disputed; on finding 5
we go one step beyond the check's proposed fix, for the reason given below. Revision 7 is kept as `PROOF-E2-r7.md`.
Nothing below has been checked by anyone.

| Check-5 finding | What was done |
|---|---|
| 5 (gap): premise R's clause "no non-owner evaluated the root input first" is in no bound; as a term it would be 2^-84 at q = 2^128 | **Fixed in 4.2 item 1 and W9:** clause (R-b) withdrawn. Premise R is now (R-a) distinct candidate root inputs and (R-c) candidates chosen on the owner side (fixed order, root input fixed by the wallet's secrets, discards reading only the candidate's own data and the wallet's coins). The conditional law of the next accepted salt is stated given the owner-side history, as the check proposed. **Beyond the check:** N_A in the salt term is now the sum of per-wallet address caps fixed at setup, and the triple sum runs over potential addresses. Without caps, an adversary that knows future salts (exactly what (R-b) had excluded) could choose which wallets create addresses: `proof_e2_r8.out` R4 gives 473/2048 against the bound 1/64 on an exact toy; with caps the bound holds exactly even against that adversary. eps_cl is unchanged. |
| 18 (unclear): notes out of sync; W6 still said 256 bits | **Fixed:** W6 now states what the theorems assume (t_alpha uniform, seed guessing excluded) and W6' the end-to-end condition (320-bit QW1 roots, entropy inputs of at least 320 bits, Lemma W in `PROOF-E2-E2E.md`); Theorem 1's scope, section 3, the parameter table, section 9, the status table and the open list now say that premise R is proved in draft there for seed-derived wallets; the headers name the current revisions of the three notes. |
| 8 (part): C' unchecked against ECCC TR12-140 | **Checked** (`PROOF-E2-QROM.md` 17): the ECCC PDF's Corollary 7.5 reads "l(q) = pi^2 (2q)^3 / 3 < 27 q^3", so C' = 8 pi^2 / 3 as used. |
| Reruns | Every script rerun (section 11, revision 8 paragraph). |

Not done in revision 8: a check of these changes by anyone; a network bound for a positive liveness margin; Lambda
chosen at creation; a bound on Fork; a QROM proof for the F3 fallback; any measurement; any human review.

### 14.6 Revision 9 (round-9 external review, `REVIEW-R9.md`)

The round-9 reviewer examined revision 8, `PROOF-E2-QROM.md` revision 6 and `PROOF-E2-E2E.md` revision 2: "GO" for the
theorem's own terms (D40, n_v = 40, the single-chain AC row included, budgets and Adv_fb symbolic; "no new blocking
mathematical defect in the repaired delayed-path core"; round-8 items 1 to 11 judged correctly repaired), "NO-GO" end to
end (F3's estimate invalid, Lemma W's local repairs, recovery invariants, ledger conditional). This revision answers the
main-theorem remarks and the parts of the ledger and recovery remarks that touch this note's theorems; the F3 repair,
Lemma W's repairs, the ML-DSA corrections, the Nakamoto label and the recovery specification belong to
`PROOF-E2-E2E.md`, rewritten by another author. Nothing is disputed. Revision 8 is kept as `PROOF-E2-r8.md`. The
reviewer's recomputed figures are kept (section 0, section 12; N5 reproduces them). Nothing below has been checked by
anyone.

| Round-9 remark | What was done |
|---|---|
| Lemma IA: define targets T*(X) from the actual immutable block bodies of the authenticated headers at release; count still <= N_e, union <= 64 N_e; a false claimed owner inclusion only makes the owner's pointer fail; must hold at every relevant release; IA stays a sketch until the main proof is rewritten; do not narrow Fork; "only freezes" is intent safety | **Done in 2.2, Lemma C, 4.2 item 6, 4.3 step 6 and a new paragraph after 4.3.** Blocks are (header, body) pairs; V(tau) holds each checked header with its creation body (or a placeholder); Fork compares full blocks and is **not narrowed** (it keeps a different body under a checked header). Lemma C's T*_field = the commitments with ordinal below 6,553 in the creation bodies at the epoch's heights: at most N_e, union at most 64 N_e (64 m N_e on B_coll), fixed by tau_g. Every use of the view re-checked: Lemma T and F1 use the tip and creation times; case B uses only T* and "agree at h_r"; no step uses the inclusion proof. A false claimed owner inclusion makes the owner's pointer fail; stated as intent safety, with its costs (the epoch is burnt, repeated false proofs use up the L epochs and can force the fallback). Theorem 2's L3 now names the creation body. No figure moves (N1, N2). |
| Premise R discharge: state the root-domain independence actually used for (0xC8, P \|\| R_fb); sampling without replacement under duplicate rejection; union over setup-capped potential addresses; avoid the general sentence about subtrees; N_A = sum of setup caps | **Done in 4.2 item 1, W9 and section 3.** Conditioning on every Der output and on the oracle outside SE2D/leaf fixes every candidate input and every self-test result; under (R-a) the Leaf40 values are independent uniform; W9 is then sampling without replacement; triples are summed over potential addresses below caps fixed at setup, N_A = sum_w N_w. The general sentence is withdrawn (nested subtrees can put an earlier root inside a candidate input). W9's discards may no longer read the wallet's coins (they are adversary-influenced). N3, N4. |
| Constant 632: "27 (q + 2)^3 / N only for domain <= 2 x range" is wrong for the published 2015 version (Theorem 7, section 3.2: range enlarged to K N, the projection simulated with one query and a uniform ancilla, K cancels); keep 632 as conservative | **Done in sections 0 and 5** (and `PROOF-E2-QROM.md` 5.2). The explanation is corrected; 632 (q + 1)^3 is kept as valid by the arXiv v3 argument and implied by the published theorem (27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3); no figure moves with either constant (N6). We could not read the journal version (publisher's page for subscribers only); its theorem and section numbers are the reviewer's. |
| New end-to-end gap: E2 recovery rebasing (old g_1 public, a restored wallet picks e_0', kappa_new computable); not a counterexample to the theorem but the spec must forbid it; birth parameters in the secret derivation would need a proof update | **Done in section 3 (premise DESC), Theorem 1's scope, W6', sections 7, 8, 9 and 12.** DESC: one immutable creation descriptor per address secret, no rebasing, no label reuse across recovery, fail closed on an ambiguous restore; the procedure is pointed to `PROOF-E2-E2E.md`'s recovery section. The attack runs with real hashes in one- and two-chain form (N7). The birth-parameter alternative is described and not adopted: it moves t_alpha's fixing from setup to creation, so AC's proof would need updating. |
| N_A = sum of address caps assigned at setup | Already so since revision 8; now stated as N_A = sum_w N_w in 4.2 item 1 and in the parameter table. |
| Ledger: Nakamoto label, 256-bit binding wording | `PROOF-E2-E2E.md`'s section; this note quotes no Nakamoto figure. Section 9 now says that content binding sits inside Fork. |
| Public status | Section 0: the reviewer's round-9 line, with "AI-reviewed" replaced by "under review". |

Not done in revision 9: a check of these changes by anyone; premise R for any leaf other than F3; the AC proof with
birth parameters in the derivation; a reading of the journal version of Zhandry 2015; a bound on Fork; any
measurement; any human review.

### 14.7 Revision 10 (sixth AI check, `PROOF-E2-CHECK6.md`)

The sixth check examined revision 9, `PROOF-E2-QROM.md` revision 7 and `PROOF-E2-E2E.md` revision 3: no break of the
main theorems, every figure reproduced independently (its script `proof_e2_check6.py`), 16 findings. Those that concern
this note are answered here; the others in `PROOF-E2-E2E.md` revision 4 (section 11) and `PROOF-E2-QROM.md` revision 8
(section 19). Nothing is disputed. No figure moves. Revision 9 is kept as `PROOF-E2-r9.md`. Nothing below has been
checked by anyone.

| Check-6 finding | Category | Revision 10 |
|---|---|---|
| 11: a creation body "kept private" is not a function of the public transcript, which the quantum record search (S4') needs | gap | 2.2 defines **publication** (first delivery to an honest party) and takes body*(h) to be the body of the first block with header hdr_h **published** before tau; Fork's third case, Fact F1, Lemma C and 4.3 step 6 say "published". A body held only by the adversary gives a placeholder, hence Fork if the final chain has a block there. This adds one case to Fork (a header the signer accepted whose body no honest party had received before the release); it narrows nothing. Theorem 2 and F1 keep the creation time (first production), which is never later than publication. No count changes. |
| 8: section 3 said descriptors are stored with the backup; the recovery section was "being added"; section 0 cited `PROOF-E2-E2E.md` revision 2 | unclear | Section 3 (DESC): descriptors in durable device storage, none in the backup, a restore rebuilds them by scanning and never creates (RC3), ambiguous labels freeze (RC4), pointing to `PROOF-E2-E2E.md` section 5, revision 4. Section 0's pointers updated; section 0 also records Theorem F and its device assumption. |
| 13: revision 9's reason for dropping "the wallet's own coins" misreads the word | unclear | 4.2 item 1 gives the corrected reason (the discharge conditions only on leaf data and the oracle outside the root domain; reading UTXOs or random bits would need a further argument); W9 says "UTXOs"; W10 and 4.2 say "random bits" where randomness is meant. |
| 2 (part): an F3 self-test must not evaluate QFB/msg under a real key's prefix | ok, to write out | W9: a self-test may recompute chains, key commitments and nodes, never a real key's digest or signature. |
| 16: P (F3's seed) and P (the epoch period) in DESC | unclear | DESC writes P_alpha. |
| 4: the public line does not say F3 depends on signer state | unclear | Section 0's public line now says "stateful" and "assumes signing devices cannot be cloned or rolled back". |
| 14: the figures and the constant 632 | ok | Nothing to do. |

Not done in revision 10: an external or human check of revisions 9 and 10; the other items of section 12's open list.

### 14.8 Revision 11 (round-10 external review, `REVIEW-R10.md`)

The round-10 external reviewer examined revision 10, `PROOF-E2-QROM.md` revision 8 and `PROOF-E2-E2E.md` revision 4.
Verdicts: conditional GO retained for the theorem's own terms (including DESC and the published-body Fork); Theorem F
"not yet correct as written"; end to end NO-GO. The items that concern this note are answered here, the quantum ones in
`PROOF-E2-QROM.md` revision 9 (section 20); the Theorem F, Lemma W and recovery items belong to `PROOF-E2-E2E.md`,
which its author is rewriting and which this revision does not edit. The reviewer's attacks and examples are credited
to the reviewer. Nothing is disputed. No figure of revision 10 moves. Revision 10 is kept as `PROOF-E2-r10.md`.
Nothing below has been checked by anyone.

| Round-10 item | Revision 11 |
|---|---|
| 4: Fork is redefined, not enlarged (private body A created first, published body B used by the chain: Fork before, not after) | 2.2: "Fork is redefined, not enlarged"; revision 10's "one more case, narrows nothing" withdrawn; the theorems are proved directly for the new event, from three stated properties of body*(h) (published before tau, valid, a function of the public transcript). F1 (a): each of revisions 9 and 10 has runs the other lacks. |
| 4: body availability is a separate premise (a body published only after the release puts a no-divergence, no-binding-failure execution in Fork) | 2.2: premise **AV** stated, with **CB**; Fact F2 (under both, Fork is exactly a header divergence at depth >= M_T + 1); section 0's Fork bullet and the common-prefix paragraph now say "only under AV and CB"; F1 (d) and (e). |
| 4: first published body vs valid body (a garbage body with a genuine header triggers Fork without a break) | 2.2: body*(h) is the first **valid** published body; the validity verdicts are part of the public transcript (validators' calls counted in Q; an evaluation of X while a key is hidden is B_pre); Lemma C, 4.3 step 6, the parameter table. Revision 11's Fork is contained in revision 10's and differs exactly on the garbage-first runs (F1 (b), (c)). |
| 2 (c): DESC wording ("no derivation label is reassigned to a different address or creation descriptor"; restoration recomputes labels) | Section 3: DESC reworded; revision 9's "(ii) no label reused across a recovery" withdrawn as worded; W6', section 8, section 12. |
| 2: RC3 does not establish DESC (attacker-funded A' with e_0' = 90; restored device releases g_12; theft of A in epoch 102) | Section 3 states the counterexample and the reviewer's repair (authenticated original-descriptor provenance, fail closed), points to the recovery theorem of `PROOF-E2-E2E.md`, and makes no recovery claim; section 0, section 7, section 12 (DESC "not discharged"). |
| Round 9's open item: birth parameters in the secret derivation (the author of `PROOF-E2-E2E.md` is evaluating it) | Section 3, "Birth binding", two designs: A (chain values and salt birth-bound) and B (`PROOF-E2-E2E.md` revision 5's RC0, salt per index; its Lemma BB is the pre-sampled re-count, recomputed in B8). Conditions BB1, BB2 (with the restore-scan case, outside Spoof), BB-W9 (design A only); SP and Theorem 1 unchanged; **Lemma BCP** (named so to keep it apart from that note's Lemma BB) couples the birth-bound experiment to AC, so Theorem 1-Q' applies as printed (candidate set, factor L, Lemma D, J unchanged; N_A = creation slots; B2, B5); design B with one birth per label, Lambda and the variant fixed per label and no restore: printed figures, with c births: corrected counts; with a restore scan: printed plus Pr[Spoof]; with Lambda and the variant inside the birth (RC0 as written): not covered through the coupling (9.6 of `PROOF-E2-QROM.md`); in every case the pre-sampled re-count, that note's Lemma BB, 2^-24.527598 / 2^-16.530308, composed 2^-23.972237 / 2^-15.974472 (B8), on which the notes agree; a first wording that charged Spoof inside eps_G' with the coupling, moving no digit, was withdrawn after that note's author found the leaf mass to be 2 N_A 2^-n; Lambda or the variant at creation: counts times sh, corrected table (B6); pre-sampling every descriptor fails (B7); W9's cross-slot duplicate rejection must go, and the salt bound holds without it (B4). |
| 5: ledger premises stated accurately; unconditional figures need bounds on the excluded ledger events | AV and CB listed as assumptions (section 8 table, section 12); bounds on them added to the open list. |
| 1: the reviewer's F3 selection counterexample (3/(2N) instead of 1/N under a broad W9) | Not this note's theorem (Theorem F); reproduced in `proof_e2_r11.out` B3 as the analogue of grinding over birth descriptors, which BB2 forbids. |
| Public status line | Section 0: the reviewer's wording, without reviewer or AI mention. |

Not done in revision 11: an external or human check of revisions 10 and 11; everything in `PROOF-E2-E2E.md`; the
other items of section 12's open list.

### 14.9 Revision 11, final pass (seventh AI check, `PROOF-E2-CHECK7B.md`)

The first pass of revision 11 and of the two other notes was interrupted (the process was stopped, not by a decision).
An AI agent then checked the three drafts (`PROOF-E2-r11-draft.md`, `PROOF-E2-QROM-r9-draft.md`,
`PROOF-E2-E2E-r5-draft.md`): **no break, no error, three gaps and several unclear points**, every figure reproduced
(its script `proof_e2_check7b.py`; a concurrent check by another run, `proof_e2_check7.py`, wrote no report and agrees
on the figures). Every finding is answered in the note it concerns; nothing is disputed; no displayed figure moves.
The final pass has not been checked by anyone, and no human has reviewed any of it.

| Check-7B finding | Where answered |
|---|---|
| 1: birth binding stops the alternative-birth attack class (nine programs from public fields, full chain) | ok; recorded in `PROOF-E2-E2E.md` 8.2 and section 7 |
| 2: the restore scan's tree values left out of the targets for a reason about usefulness, not S4'; counting them fails budget II (-122.54) | gap; `PROOF-E2-E2E.md` 5.6 item 4 and `PROOF-E2-QROM.md` 9.7: Lemma D per label over the birth-indexed candidate set; B_treeown over N_T' + 2 N_A N_beta (2^-204.1 / 2^-188.1); honest-call cross-check -151.97 / -136.84; why term (b) still counts every pre-sampled chain (`proof_e2_r11b.out` C1, C2) |
| 3: Theorem RC's masked set depends on future choices | gap; `PROOF-E2-E2E.md` 5.5: indices not created by time t (AC's D4); bound unchanged |
| 4: recovery window not quantified | gap; `PROOF-E2-E2E.md` 5.4: restore deadline (L - 2) P - 1 - W blocks after birth, window table (42.6 days at Lambda 1, P 6 ... 2.8 years at P 144), sweep rule RC8; here: section 0, section 3 (DESC), section 9, section 12 and the public line now carry the condition (C3) |
| 5, 6, 7: restore inputs not in the backup; RC3's "creation order"; Spoof on the final chain only | unclear; `PROOF-E2-E2E.md` 2.3, RC3, 3.4, 5.5: birth space and label cap are version constants, W9 in fixed index order, hints above the cap ignored, Spoof over every scanned view (C5) |
| 8: Theorem F correct; nits V_F = 1,237, digit order | ok; `PROOF-E2-E2E.md` 4.5 and 4.7 (C4); this note's section 12 row uses 1,237 |
| 9: Lemma W step 5 wording | ok; `PROOF-E2-E2E.md` 3.2 |
| 10: RC7 and the recovery trace | ok |
| 11: `PROOF-E2-E2E.md` 6.4 not aligned with this note's 2.2 | unclear; aligned there (valid published body, AV, CB, Fact F2) |
| 12: stale cross-references; this note's section-12 DESC row | unclear; DESC row now points to Theorem RC (proved in draft, AI-checked once in draft form, conditional on A_dev and NV(W), off Spoof, window-limited); section 3's "Where it must be discharged", section 7, section 8 table, section 9 and the open list updated; `PROOF-E2-QROM.md` header, sources and DESC row updated |
| 13: figures | ok |

Not done in the final pass: any external or human check; liveness of a restored wallet; a stateless recovery leaf;
bounds on Fork, AV and CB failures; the other items of section 12's open list.


### 14.10 Revision 12 (external review round 11)

External review round 11 examined revision 11, `PROOF-E2-QROM.md` revision 9 and `PROOF-E2-E2E.md` revision 5.
Verdicts: main delayed-path theorem **conditional GO** (classical and the base SP/AC quantum theorem; DESC, the ledger
transcript premise and the symbolic fallback term retained); Theorem F **GO after local corrections**; recovery **GO
for provenance**, quantitative theorem on hold; **end to end NO-GO**. The recovery items are answered in
`PROOF-E2-E2E.md` revision 6 (section 14 there, `proof_e2_e2e6.py`) and `PROOF-E2-QROM.md` revision 10 (section 9.7),
which this revision does not edit; the items below are answered here or in the second part of `PROOF-E2-E2E.md`
revision 6 (section 15 there). Figures from `proof_e2_r12.out` (9 of 9 checks; a second `python3 -I` run prints the
same bytes). Nothing in revision 12 has been checked by anyone.

| Round-11 item | Where answered |
|---|---|
| Main §3: qualify Lemma K(b) single-release isolation as two-chain only; single-chain safety uses K(a) and the closed window | Lemma K(b) restated (section 3), with the single-chain computable set; 1.3's single-chain paragraph, section 6's "Retries are finite" (now K(a)) and the section-12 row follow. Theorem 1's proof never used (b). |
| Ledger: the theorem bounds Pr[BAD and not Fork]; Pr[BAD \| not Fork] needs division by Pr[not Fork] unless ledger agreement holds on every execution; an unconditional result needs common prefix, eclipse, pre-release body availability, content binding, a validity verdict before the record-search opening, the SHA256d crossover | 2.2, "What the theorems bound"; section 9's first bullet; `PROOF-E2-E2E.md` 6.1 (its sentence that read as a conditional probability is replaced) and 6.2. |
| Reorganisations: keep the window; validity at the inclusion height on that branch; re-inclusion must qualify; mempool recheck and eviction; confirmation depth for settlement confidence only; extending the window breaks Lemma T(ii); wallet slack W + C <= P - M_T, zero headroom at P 6, M_T 3, C 3; a spend-only reorganisation can expire the spend | New section 1.8 (rules R1 to R5), pointers in V4 and Lemma T. Toy check H5 (10,766 runs at both window edges: no inclusion outside the window, no verdict change, mempool exact; 590 spend-only expiries; both rejected alternatives fail) and H6 (the slack equivalence by brute force). |
| Recovery figures quoted here | Section 3 ("Where it must be discharged"), section 7 and the section-12 DESC row now quote `PROOF-E2-E2E.md` revision 6: Spoof about 2^-161 (I) / 2^-137 (II) at Q = 1, ≈ 2^-30 / 2^-22 at 2^128; revision 5's 2^-222.5 / 2^-214.5 at Q = 1 withdrawn as an unconditional bound; the restore scan's tree values handled by Lemma DP. The rows of 11 and 14.9 that say "Lemma D per label" are kept as the record of revision 11 and are superseded. |
| Theorem F (game order, factorization, S' targets and withdrawal, freshness) | `PROOF-E2-E2E.md` 4.7, revision 6 second part; figures unchanged (2^-59.456893 at 2^128; H1); the variant "unauthorized when accepted" (Forge^acc) has the same bound. |
| Lemma W step 5; optional v2 wording | Step 5 correct, unchanged; v2 reworded in `PROOF-E2-E2E.md` 3.1, 3.2 and K5 (H7). |
| Public status line | Section 0: round 11's wording. |
| Remaining (round 11's list, items 3 to 5): operational assumptions (320-bit conditional entropy, one active signer per root, durable one-time-key consumption before signature release, NIST SP 800-208); recovery availability; D40 and 0xC8 consensus semantics, implementation and independent test vectors including reorganisations at both window edges; human review of the QROM reductions; stating the target as B(Q) <= Q 2^-128 for 1 <= Q <= 2^128 | Not done here, except that 1.8 now specifies the reorganisation behaviour the test vectors need and the per-query form is the criterion every figure of these notes is checked against. Open (section 12). |

No displayed figure of this note moves. End to end stays **NO-GO**: the ledger events are excluded, not bounded; the
recovery and fallback drafts of `PROOF-E2-E2E.md` revision 6 are unchecked; no human has reviewed any of it.

### 14.11 Revision 12, second part (eighth internal check, `PROOF-E2-CHECK8.md`)

The eighth internal check examined revision 12, `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6 (both
parts): **no break**; every figure reproduced from an independent script; three gaps (Lemma H applied in the pool run
of Lemma DP; a missing case of the tree step; an unwritten policy premise behind Lemma DP's D2), one error (a stale
route still called valid), two unclear points (the classical composition under birth binding with a restore scan;
the halting rule of Theorem RC (ii)) and two nits (rounding at Q = 1, stale text). The revision numbers stay 12 / 10 /
6; each note gains a section for this check (here; `PROOF-E2-QROM.md` section 23; `PROOF-E2-E2E.md` section 16, which
lists every finding with its answer). Figures from `proof_e2_r12b.out` (5 of 5 checks; a second `python3 -I -B` run
prints the same bytes). Nothing in this section has been checked by anyone.

| Check-8 finding | Where answered |
|---|---|
| 1 (gap). Lemma H "in the pool run" | `PROOF-E2-E2E.md` 5.5 step 2 and 5.6, `PROOF-E2-QROM.md` 9.7: Lemma H between Aux' and the masked run with real leaf values; Lemma DP only on the right-hand side (P4). Proved in draft; no figure moves. |
| 2 (gap). Tree step: a hidden pool branch input; Lemma DP (c) | Same places: event (a), already charged; (c) corrected (Coinc', inside B_treeown+). No figure moves. |
| 3 (gap). D2's premise | `PROOF-E2-E2E.md` 5.4, new rule **RC3'**: any scan counts as a restore; a device that has scanned never creates under that root again. Specification. |
| 4 (error). Section 12's row "The same with a restore scan, through the coupling" called proved in draft, with revision 5's figures | Section 12: **not established for RC0 as written**; the printed figures used revision 5's withdrawn Spoof bound; with the charged bound the 2^128 digits are unchanged and the budget-II maximum is -135.999999998 (P2); for Lambda fixed per label the route is left as a sketch. `PROOF-E2-E2E.md` 3.3 and 5.6 say the same. |
| 5 (nit). Rounding | Maxima at budget II printed "-137.000" in this note (sections 3, 5.5 tables, 12) are nearest roundings of values up to about 3e-9 bit above -137 (P1); read as "≈"; the section-12 RC0 rows now say "≈ -137.0". No verdict depends on it. |
| 6 (nit). Stale text | In `PROOF-E2-E2E.md` and `PROOF-E2-QROM.md`; none in this note. |
| 7 (unclear). Classical composition | `PROOF-E2-E2E.md` 3.3: Theorem 1's eps_cl is unchanged as stated for label-only secrets (its premises do not include birth binding). For RC0 with a restore scan the quantum composed bound applies to classical adversaries (proved in draft); a conservative classical re-count gives 2^-133.54 (I) / 2^-125.54 (II) at q = 2^128, met (sketch); the classical form of Lemma DP is open. |
| 8 (unclear). Halting rule of Theorem RC (ii) | `PROOF-E2-E2E.md` 5.5 step 4: Spoof evaluated in the unhalted run G_I, transferred up to the first Spoof. |

No displayed figure of the adopted design moves. End to end stays **NO-GO**: the ledger events are excluded, not
bounded; revision 12's second part and the other notes' check-8 answers are unchecked; no human has reviewed any of it.

### 14.12 Revision 13 (external review round 12)

External review round 12 examined revision 12, `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6.
Verdicts: main theorem **conditional GO**; Theorem F **GO** for Forge^end and Forge^acc; recovery **GO for
provenance**, quantitative part **GO after the specified corrections** (made in `PROOF-E2-E2E.md` revision 7, 5.5 and
5.6, and `PROOF-E2-QROM.md` revision 11, 9.7, which this revision does not edit); **end to end NO-GO**. Revision 12 is
kept as `PROOF-E2-r12.md`. Figures and toys from `proof_e2_r13.out` (8 of 8 checks; a second `python3 -I` run prints
the same bytes). Nothing in revision 13 has been checked by anyone.

| Round-12 item | Where answered (status) |
|---|---|
| R3: replace "an evicted spend is dead": re-evaluate the inputs, the registration pointer and the full epoch window for next-block inclusion on the active branch; if the attempt expires on that branch, the wallet may register a later eligible epoch under W5 (a later tip can restore eligibility) | 1.8 R3 rewritten, W5 and the example below 1.8 follow; re-eligibility after a later epoch's release shown to be Fork for that release (Fact F1). R1. Specification; the old sentence **withdrawn** |
| R4 correct when depth means the spend's former confirmations; keep M_T explicit | 1.8 R4: depth is the spend's own (former) confirmations; M_T named in V4, W2, R5 and Fork's depth |
| Ledger (i): the union bound needs Fork contained in the listed ledger failures; revision 12 stated the reverse | 2.2, "The direction of the inclusion": Fork inside CPF or not AV or not CB, from Fact F2 and W2's tip (**proved in draft**); the reverse statement **withdrawn** (false for CB and for CP failures above the epoch). R2 |
| Ledger (ii): timely availability of the validity verdict a separate premise, with a combined availability-and-timeliness term or a separate charge | 2.2, premises **TV** and **AVT**; both charging forms written; TV as a charged event (classical stop at the first failing release) **open**. R2 |
| A uniform CP(min M_T) suffices and can be stronger than CP(M_T) per tier | 2.2, "Several releases, several tiers" ("or equivalently" withdrawn) and the last ledger bullet. R2 |
| Define "without a valid owner signature" as intent authorization at acceptance; F proves freshness of an intent, not distinct signature bytes | 2.4 (definition), 4.3 step 1; `PROOF-E2-E2E.md` 4.7. R3 |
| Theorem F: Q a deterministic cap before stopping plus at most 1,237 terminal calls; Signed(leaf, t) monotone; first fresh acceptance a classical stopping time | `PROOF-E2-E2E.md` 4.7, new paragraph; figures unchanged (2^-185 / 2^-169, 2^-59.456893394). R4 |
| Recovery scope: spend window a necessary age condition; RC8's half window only for coins meeting the age invariant at the loss; late deposits and reorganised sweeps can violate it | Sections 0, 3, 9, 12 here; `PROOF-E2-E2E.md` 5.4, 5.8, section 7 and its section 18. R5 (margins 21.2 days at Lambda 1, P 6 and 5.2 days at Lambda 4, P 6 recomputed) |
| Public status line | Section 0: round 12's wording |
| Remaining (round 12's priorities 2 to 4): ledger events bounded over population and horizon; wallet operational assumptions (320-bit entropy, one active signer, durable one-time-key consumption, anti-rollback and anti-cloning, NV(W)); recovery liveness; D40 and 0xC8 consensus semantics, independent vectors at both window edges, implementation, human cryptographic review | Not done. Open (section 12) |

No displayed figure of this note moves. End to end stays **NO-GO**: the ledger events are excluded, not bounded; the
operational assumptions are not bounded; no human has reviewed any of it.

### 14.13 Revision 13, second part (ninth internal check, `PROOF-E2-CHECK9.md`)

The ninth internal check examined revision 13, `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md` revision 7 (both
parts) against external review round 12: no break, no wrong figure, every recovery digit reproduced by an independent
script, and round 12's projected mass correction found correct and complete up to two points in the other notes.
Its one finding for this note is answered here; the revision number stays 13. **Nothing in this part has been checked
by anyone, and no human has reviewed any revision.**

| Check-9 finding | Where answered (status) |
|---|---|
| 2 (error). Sections 3, 7 and 12 and the open list credit `PROOF-E2-E2E.md` revision 6 with the quantitative recovery bound, which round 12 said revision 6 does not establish; the section-8 table cites revision 5 | Section 3 ("Where it must be discharged"), section 7 (premise DESC bullet), the section-8 DESC row, the section-12 DESC row and the open list now cite revision 7 (the masses projected on Gamma through the reference run, checked once internally by check 9, its third part unchecked) and record that round 12 found revision 6's mass step wrong; the open list asks for an external check of revision 7 and of `PROOF-E2-QROM.md` revision 11. The header's account of revision 12 still says what revision 12 quoted, as history. `proof_e2_r13b.out` T6. |
| 1 (gap), 3 (unclear), nits 4 to 7 | `PROOF-E2-E2E.md` section 19 and `PROOF-E2-QROM.md` section 25: the analysis cap TB is charged (eps_TB <= 2^(-1242.8 N_A) at budget I, 2^(-1138.8 N_A) at budget II), N_X is a rule of every run, two sentences are corrected, and stale wording is fixed. No figure moves (T2). |

No displayed figure of this note moves. The 128-bit row of section 12 records check 9. End to end stays **NO-GO**:
the ledger events are excluded, not bounded; the operational assumptions are not bounded; recovery liveness is open;
no human has reviewed any of it. The public status line of section 0 (round 12's wording) stands.

### 14.14 Revision 14 (external review round 13)

External review round 13 examined revision 13 (both parts), `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md`
revision 7. Verdicts (section 12 table): main theorem **conditional GO** under pre-opening transcript determination of
body* and the other model premises, TV as quantified not establishing that property; Theorem F **GO**; recovery **GO
for RC(i)**, **quantitative GO for RC(ii) and Lemma BB's recovery part with local edits** (made in `PROOF-E2-E2E.md`
revision 8 and `PROOF-E2-QROM.md` revision 12, not re-proved here); **end to end NO-GO**. Revision 13 is kept as
`PROOF-E2-r13.md`. Figures and toys from `proof_e2_r14.out` (7 of 7 checks; a second `python3 -I -B` run prints the
same bytes). **Nothing in revision 14 has been checked by anyone, and no human has reviewed any revision.**

| Round-13 item | Where answered (status) |
|---|---|
| TV / AVT quantifier gap: body* is defined by publication order; A published first, B second, same header and prefix, B judged valid before the release, A pending: TV and AVT hold, the transcript does not determine body*; CB failure allowed, no Fork needed | 2.2: revision 13's "property (iii) needs TV" **withdrawn**; the example checked exactly (D1), its cost on a toy target search ((k + 1)/R against 1/R, D2) and on a two-height toy ledger (681 transcripts with TV and AVT and two values of body*, D3) |
| Repair: by each relevant opening, a public positive verdict on the selected body and public negative verdicts on all earlier published candidates under that header, on the recursively established prefix; deterministic publication ordering; how the transcript establishes a placeholder | 2.2, **premise TD**: publication order with a fixed tie rule; relevant openings (the earliest is tau_rho); cases (a) selected body and (b) placeholder (negative verdicts on every candidate, no candidate published, or a placeholder below); verdicts on another prefix and verdicts behind a pending candidate do not count. D3: on all 9,991 TD runs the transcript-only procedure returns the true body*; prefix clause (2,006 runs) and tie rule (5,508 runs) each needed; TD and AV imply AVT. **Assumption** |
| This gives the measurability Lemma C and QROM S4' use | Lemma C, 4.2 item 6 and 4.3 step 6 now say "under premise TD"; section 0, section 4 (Theorem 1's statement) and section 5 restate Theorems 1, 1-Q and 1-Q' as **conditional on TD**; `PROOF-E2-QROM.md` 5.2 (c) gains one sentence pointing to TD (its revision number is not changed here) |
| A probabilistic charge still needs the stopped-experiment proof | 2.2: Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TD] written as the target form; the stop at the first opening where TD fails is a classical stopping time; the proof with that stop is **open** |
| R4: recipient settlement depth counts confirmations on the current active branch; former confirmations may be kept as history | 1.8 R4 reworded; revision 13's "including former confirmations" **withdrawn** (D4: 5,760 of 10,400 toy runs settled at threshold 6 without 6 active-branch confirmations, 800 with the spend absent) |
| Final-chain fallback violation contained in Forge^acc (which also counts mempool-only acceptances) | 2.4: BAD(iii) inside Forge^acc, strictly; revision 13's "is the event Forge^acc" **withdrawn as worded** (D5: inclusion on 37,448 of 37,448 sequences, 10,268 in Forge^acc only, 992 with mempool acceptances only); Adv_fb bounds Pr[BAD(iii)] from above |
| Figures reproduced (RC, BB, composed, F, budget II at 2^128) | section 12 table; recomputed in D6, every digit as the reviewer quotes it |
| Public status | section 0: round 13's wording |
| What still separates this from end-to-end 128-bit (ledger; Bitcoin content binding; wallet premises and recovery scope; implementation and human review) | section 12's open list, rewritten in this priority order. Not done |

No displayed figure of this note moves. End to end stays **NO-GO**: the ledger events are excluded, not bounded; TD
is a premise whose failure is not charged; Bitcoin content binding, the wallet and device assumptions and recovery
liveness are open; no human has reviewed any of it.

### 14.15 Revision 14, second part (tenth internal check, `PROOF-E2-CHECK10.md`)

The tenth internal check examined revision 14, `PROOF-E2-QROM.md` revision 12 and `PROOF-E2-E2E.md` revision 8
against external review round 13: no break, and no figure wrong; it found premise TD correct (it fixes body* on every
TD run of its own toy, and TD with AV implies AVT), and every composed figure reproduced. Its findings for this note are
answered here; the revision number stays 14. Figures and toys from `proof_e2_r14b.out` (6 of 6 checks; a second
`python3 -I -B` run prints the same bytes). **Nothing in this part has been checked by anyone, and no human has
reviewed any revision.**

| Check-10 finding | Where answered (status) |
|---|---|
| 3 (error). Section 9's first bullet still gives revision 13's TV / AVT forms, which 2.2 now calls superseded; sections 6 and 7 cite Theorem 1 without TD ("still holds with no condition on censorship", "has no such condition", "Theorem 1 applies (no theft)"), though TD concerns the timing of verdict publication, which a withholding or delaying adversary acts on | Section 9's first bullet rewritten with the TD form and the TV-with-CB form, both needing the open stopped-experiment proof; the three Theorem 1 citations of sections 6 and 7 now say "under premise TD or TV with CB"; section 7 opens with one sentence saying that every "no theft" rests on that premise and every "freeze" on Theorem 2, which does not use it. E6 |
| 4 (gap, scope). TD is stronger than the proof needs: every transcript that TV and AVT leave ambiguous contains a CB failure; TV with CB also fixes body*; TD fails on runs where TV and CB hold (an earlier invalid candidate with a pending verdict), so the charge Pr[not TD] can become Pr[not TV] | 2.2, **"Premise TV with CB"**: one transcript-only procedure P (at each height, the earliest candidate with a public positive verdict on the established prefix; a placeholder if none or if the prefix holds one) returns body* under TD, under TV with CB, and under a height-by-height mixture; the theorems hold under either premise, with T'(X) read from P; the charge may be Pr[not TV] <= Pr[not TD] + Pr[not AV] next to Pr[not CB]; TD is kept for models without CB. E1: on the 45,657-run two-height toy P is right on all 9,991 TD runs, all 2,800 TV-and-CB runs and all 11,866 mixed runs; TD fails on 1,128 TV-and-CB runs, each with an earlier invalid pending candidate; with TV, every one of the 1,992 wrong answers is a CB failure; a three-candidate toy agrees. **Proved in draft**; the stopped-experiment proof **open** for either premise |
| 10 (nit). "Above a placeholder every height holds a placeholder" is added to the definition, not a consequence of it | 2.2, definition of V(tau): "revision 14 adds this to the definition"; Fork is unchanged |
| 1, 2 (errors in the other notes); 5 to 9 (gap and nits there) | `PROOF-E2-E2E.md` section 21 and `PROOF-E2-QROM.md` section 27: TD (or TV with CB) now stated in E2E 3.3, 5.6, 5.7, 6.1 and section 7, and in the QROM theorem statements, status rows, 5.3 and 9.4; QROM section 26 corrected; E2E 3.4 item 2 and 3.3 cite the prefix route for delta_R; the X1 toy, x = 13 and the discard count stated precisely; the mixed weights written out. No figure moves (E2 to E5) |

No displayed figure of this note moves. The verdicts of external review round 13 stand as recorded in section 12 (main
theorem conditional GO under pre-opening transcript determination of body*; Theorem F GO; recovery GO for RC(i) and
quantitative GO for RC(ii) and Lemma BB with local edits; end to end NO-GO), and so does round 13's public status line
(section 0). End to end stays **NO-GO**: the ledger events are excluded, not bounded; the premise that fixes body*
(TD, or TV with CB) is assumed, and its charge is open; Bitcoin content binding beyond about 2^109 calls, the wallet
and device assumptions and recovery liveness are open; no human has reviewed any of it.

### 14.16 Revision 15 (external review round 14)

External review round 14 examined revision 14 (both parts), `PROOF-E2-QROM.md` revision 12 and
`PROOF-E2-E2E.md` revision 8. Verdicts (section 12 table): main theorem **conditional GO** with the release-frozen P
predicate carried through the hybrids; Theorem F **GO**; recovery **GO for RC(i) and the quantitative RC(ii) bound**;
**end to end NO-GO**. Revision 14 (both parts) is kept as `PROOF-E2-r14.md`, and `PROOF-E2-QROM.md` revision 12 as
`PROOF-E2-QROM-r12.md`. Toys and figures from `proof_e2_r15.out` (a second `python3 -I -B` run prints the same bytes).
**Nothing in revision 15 has been checked by anyone, and no human has reviewed any revision.**

| Round-14 item | Where answered (status) |
|---|---|
| Freeze P per release: for a field whose relevant release is rho_g, only the signer's header view and the publications and verdicts strictly before tau_g; at the later opening t(X), the union of the stored field targets (else a placeholder at an early release can acquire a body before a second field opens) | 2.2: P reads the transcript strictly before tau_rho ("before the opening" **withdrawn as worded**); the frozen view P_rho, the stored field targets and their union T_P(X) defined. F1: on the toy, a TD run where the procedure read at the later opening returns a body published and judged after the release while body* is a placeholder; the final chain using that body has Fork and not Fork_U, and agrees with the unfrozen view although its block was created after the release (A2 fails for U on 22,080 pairs; never for P_rho). On runs that also satisfy AV the unfrozen procedure is never wrong on the toy, so the counterexample needs a placeholder, as the reviewer describes. **Proved in draft** |
| Main 2.2 "before the opening" must use the release index; "transcript determination holds only under premise TD" must add TV with CB | 2.2, the definition of V(tau) and property (iii): both now say TD or TV with CB, for the transcript strictly before the release |
| Carry the selector through the terminal event: define Fork_P from the release-frozen P views; use it in the detached, masked and seed games; T_P(X) from those views truncated to 6,553 ordinals per height; re-run the extraction A2, B1, B2; target <= 64 N_e | 2.2 ("The release-frozen procedure and the internal event Fork_P"); 4.2 item 6 and 4.3 here (G_det); `PROOF-E2-QROM.md` revision 13 5.1, 5.2 (c), 5.3, 9.4, 9.5 and 9.7's display (masked, auxiliary and seed games). A2: a block created after the release is neither a placeholder nor a candidate published before it; B1: agreement puts the commitment, at an ordinal below 6,553 by the oracle-free size rule, in T_P(X); B2: disagreement is Fork_P. |T_P(X)| <= 64 N_e outside B_coll on every transcript by truncation (F4: truncation toy, 266,256 transcripts). **Proved in draft** |
| On real traces satisfying LP, Fork_P = Fork, so Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q); avoids conditioning the oracle on CB; ledger failure probability a separate obligation | **Lemma FP** (2.2): on real traces in LP0 (the TD condition or TV with local CB at every height of every release; LP adds AV, not used), P_rho = body* and Fork_P = Fork. Theorems 1 (section 4), 1-Q and 1-Q' (`PROOF-E2-QROM.md` sections 0 and 9) restated in this form. The charge Pr[BAD] <= B(Q) + Pr[Fork or not LP0] follows by inclusion, so revision 14's open stopped-experiment proof is not needed; bounds on the ledger failures stay **open**. F2: 0 differences on the toy's 67,960 LP0 runs; F3: off LP0, 62,752 pairs with Fork_P and not Fork and 2,208 with Fork and not Fork_P. **Proved in draft** |
| BAD(iii) scope (main 2.4): only the committed-fallback-leaf disjunct is contained in Forge^acc (strictly); the other-tree disjunct is charged to tree-opening events | 2.4 rewritten; revision 14's sentence for BAD(iii) as a whole **withdrawn as worded**; no term changes (F5) |
| TB prefix and tail wording, recovery weights, content-binding sentence, figures | `PROOF-E2-E2E.md` and `PROOF-E2-QROM.md` 9.7's recovery text: **not made by this revision** (owed in those notes; made afterwards by `PROOF-E2-E2E.md` revision 9, which also edited `PROOF-E2-QROM.md` 9.7 without a revision note there, section 14.17); the open list here quotes round 14's content-binding points (2^109 - 3, recomputed in F6) |
| Priorities (ledger; content binding in the same budget; device and recovery premises; BIP, implementation, review) | section 12's open list, in this order. Not done |

Reruns. Every earlier script whose output these notes quote was re-run with `python3 -I -B` after the edits, and its
output compared with the saved `.out` file; the differences are listed in the report of `PROOF-E2-QROM.md` section 28.

No displayed figure of this note moves. End to end stays **NO-GO**: the ledger events are excluded, not bounded;
Bitcoin content binding beyond about 2^109 calls, the wallet and device assumptions and recovery liveness are open;
`PROOF-E2-E2E.md` still prints the semantic Fork in its displays (true when written; its revision 9 then restated them,
section 14.17); no human has reviewed any of it.

### 14.17 Revision 15, second part (eleventh internal check, `PROOF-E2-CHECK11.md`)

Internal check 11 (written by an internal checking agent, not by a human) examined revision 15, `PROOF-E2-QROM.md`
revision 13 (with the 9.7 edit made by the `PROOF-E2-E2E.md` revision-9 pass) and `PROOF-E2-E2E.md` revision 9, with its
own script (`proof_e2_check11.py`, 8 of 8 checks, byte-identical on a second run) and toys written apart from ours.
Its verdict: **no break**; the round-14 repair (the release-frozen P, Fork_P in every game, T_P(X) cut to 6,553 per
height, Lemma FP, and Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q)) holds on every check it ran, and
every figure was reproduced. It reported seven findings: one gap, two unclear points, two errors and two nits. This
second part answers those that concern this note; `PROOF-E2-QROM.md` (section 29) and `PROOF-E2-E2E.md` (section 23)
answer the others. Revision 15's first part, as the check read it, is kept as `PROOF-E2-r15-part1.md`. Script
`proof_e2_r15b.py`, output `proof_e2_r15b.out` (4 of 4 checks; a second `python3 -I -B` run prints the same bytes).
**Nothing in this second part has been checked by anyone, and no human has reviewed any revision.**

| Check-11 finding | Answer (status) |
|---|---|
| 1 (gap). Theorem 2's "Conclusion without L5b" and its proof use Theorem 1 per address with "no Fork_alpha, given by L4" and state no LP0; since revision 15 the per-address inclusion is for not Fork_P,alpha, which L4 gives only on LP0. 2.2's closing sentence still said that the statements of sections 0, 6 and 7 assume TD, or TV with CB, "on every execution" | Section 6: the conclusion now reads **Pr[an unauthorised consumption of an owner coin at a member address, and LP0] <= eps_cl + Adv_fb** under L1 to L5a and L4, and, with no ledger premise, the same bound for an unauthorised consumption at alpha without Fork_P,alpha; the proof passes from L4 to not Fork_P,alpha through Lemma FP on LP0. 2.2's closing sentence is restated in the Fork_P / LP0 form; section 0's Theorem 2 item and section 12's Theorem 2 row say so. G2: on revision 15's toy, not Fork gives not Fork_P on every LP0 pair, while 62,752 pairs outside LP0 have not Fork and Fork_P, so LP0 cannot be dropped. **Proved in draft**; no figure changes |
| 2 (unclear). body* "published before tau" is not said to be strict; Lemma FP is false under the non-strict reading | 2.2: V(tau), body*, Fork and AV read **strictly before tau**, and so does every other "published before" in the three notes (one sentence in 2.2 says so); Fact F1 reads "created at or after tau", the exact complement; Lemma FP's parenthesis names body*; section 0's first item says "strictly"; `PROOF-E2-QROM.md` 5.2 (c) and `PROOF-E2-E2E.md` 6.4 likewise. G1, on revision 15's toy (not the check's): strict reading, 0 LP0 runs with body* differing from P_rho and 0 LP0 pairs with Fork differing from Fork_P; non-strict reading, 32,608 LP0 runs and 24,352 LP0 pairs differ, none on LP (the check found 14,992 LP0 pairs on its own toy). The printed example: at the upper height the only candidate is published at exactly tau_1 and valid; TD's case (b) gives a placeholder for P_rho, the non-strict body* is that candidate, and a final chain using it has Fork_P and not the non-strict Fork. **Definition made explicit**; Lemma FP proved in draft with it |
| 3 (error). `PROOF-E2-QROM.md` 5.2 (c) keeps "so this item, and Theorems 1-Q and 1-Q', are conditional on TD" | `PROOF-E2-QROM.md` second part of revision 13 (its section 29): marked as revision 12's sentence and withdrawn as a statement about the item and the theorems |
| 4 (error, stale status). (a) This note says `PROOF-E2-E2E.md` revision 8 is not edited (header, 2.2, section 12's open list, 14.16). (b) `PROOF-E2-QROM.md`'s header and section 28 say the 9.7 edits were not made, while 9.7 has them; no revision bump and no copy of revision 13 before that edit | (a) The header, 2.2's "Scope of the restatement", section 12's recovery row and its "Also open" paragraph now cite `PROOF-E2-E2E.md` revision 9; the two sentences of 14.16 are kept and marked "true when written". (b) `PROOF-E2-QROM.md` header, theorem rows, section 28 and a new section 29; the revision number stays 13 with a second part (the convention of revisions 12 and 14 here), in place of the "13b" the check proposed; revision 13 as the check read it is kept as `PROOF-E2-QROM-r13.md`. The copy of revision 13 before the 9.7 edit was not saved and **cannot be recovered byte for byte**; that part of the finding cannot be corrected, only disclosed |
| 5 (nit). Residual semantic Fork / T* wording outside the game proofs | 4.2 item 6 (T_P(X) is fixed before the first evaluation); the 4.3 remark on a false claimed inclusion (P_{rho_g}(h_r), Fork_P(rho_g), and Fork on LP); section 5's display (Fork_P, with a note that revisions 2 to 15's first part printed Fork); section 7's opening and its withholding-host item; section 6's two "under premise TD or TV with CB" sentences; section 0's list (first item Fork_P, Fork on LP0). `PROOF-E2-E2E.md` Lemma IA: its second part of revision 9. Wording only |
| 6 (unclear). `PROOF-E2-E2E.md` 3.1's admissible class does not name what Fork_P reads and says "BAD and not Fork" | `PROOF-E2-E2E.md` second part of revision 9 (3.1) |
| 7 (nit). "Slightly below 2^109 - 3" understates the integer gap; status rows quote 2^109 - 3 as if it were the end-to-end limit | Section 12's open list, item 2: 2^109 - 3 is the binding term's own last certified integer; with the composed hash bound added the sum meets Q 2^-128 up to 2^(109 - 1.672e-13) (I) and 2^(109 - 4.274e-11) (II), last integers about 2^66.03 and 2^74.03 below 2^109; `PROOF-E2-E2E.md` 6.4 and its status rows likewise. G3: binding term alone 2^109 - 3 and 2^101 - 3 in integers; with B_comb, real crossovers to four significant digits, last integers 2^109 - 2^66.027763 (I) and 2^109 - 2^74.025528 (II) by integer bisection, the next integer failing, Q = 1 certified, and the sum log-convex in log Q on the 2,049-point grid of `proof_e2_e2e9.py` (so the certified set is an interval). **Figures recomputed**; no bound moves |

**What did not change.** Every displayed figure of revision 15 (eps_cl, the quantum displays, the D40 crossovers,
N_e = 943,632, the record terms 2^-166.15 and 2^-35.15, B_F = 2^-59.456893394 at Q = 2^128, the recovery and composed
figures quoted from `PROOF-E2-E2E.md`). The theorems' first inequality, Pr[BAD and not Fork_P] <= B(Q), needs no ledger
premise; the Fork form holds jointly with LP (or LP0), and Pr[Fork or not LP0] is not bounded.

**Reruns.** After these edits every `proof_e2_*.py` (41 scripts, `proof_e2_r15b.py` included) was re-run with
`python3 -I -B` on the revised notes and compared byte for byte with a baseline run of the 40 earlier scripts on a copy
of the notes as check 11 read them, and with the saved outputs, which are kept as the record and not overwritten.
Every script exits 0. 36 of the 40 earlier scripts print exactly their baseline output; 4 differ from it, each
only in lines that test the text of the notes: `proof_e2_check11.py` (its eleven stale passages now absent), `proof_e2_r10.py` (its check-6 test looks for three non-strict "published before" strings, now strict, so it reports 4 of 5), `proof_e2_r14b.py` (two more revision-14 sentences of sections 6 and 7 replaced) and `proof_e2_r6.py` (the line counts of the notes).
25 of the 39 with a saved output reproduce it (the other 14: `proof_e2_check11.py`, `proof_e2_r10.py` and twelve that already differed in the baseline, for text checks of earlier revisions). No line with a computed figure differs from the baseline in any
script. `proof_e2_r15b.py` prints 4 of 4 and the same bytes on a second run (SHA-256 2b88f02d...).

**Status after this part.** Theorem 1 (and, in `PROOF-E2-QROM.md`, Theorems 1-Q and 1-Q') in the Fork_P form:
**proved in draft**, checked once internally (check 11), by no human. Theorem 2: proved, with its conclusion without
L5b now a bound jointly with LP0 (unchecked). End to end stays **NO-GO** (open): the ledger events (Pr[Fork or not
LP0]: common prefix, eclipse, AV, CB and the body-selection premise), Bitcoin content binding beyond the binding term's
crossover, the wallet and device premises, recovery liveness, D40 and 0xC8, the SHAKE256 / QROM instantiation, and
independent human review.

### 14.18 Revision 16 (external review round 15)

External review round 15 examined revision 15 (both parts), `PROOF-E2-QROM.md` revision 13 (both
parts) and `PROOF-E2-E2E.md` revision 9 (both parts). Verdicts (section 12 table): main theorem **GO** under its model
for the internal not Fork_P bound and the semantic joint bound with LP0; Theorem F **GO**; recovery **GO** for RC
provenance and its quantitative Spoof bound; **end to end NO-GO** for an unconditional claim. It confirmed Lemma FP,
the freeze, A2, B1 and B2, the truncation to 6,553 per height on every transcript, and the charge
Pr[E] <= B(Q) + Pr[Fork or not LP0] with no stopped-experiment proof, and found no further blocking mathematical step
under the stated premises. Revision 15 (both parts) is kept as `PROOF-E2-r15.md`, `PROOF-E2-QROM.md` revision 13 (both
parts) as `PROOF-E2-QROM-r13b.md` and `PROOF-E2-E2E.md` revision 9 (both parts) as `PROOF-E2-E2E-r9.md`. Script
`proof_e2_r16.py`, output `proof_e2_r16.out` (a second `python3 -I -B` run prints the same bytes). **Nothing in
revision 16 has been checked by anyone, and no human has reviewed any revision.**

| Round-15 item | Where answered (status) |
|---|---|
| 1. Main 2.2 (lines 984 to 994 of revision 15) and `PROOF-E2-E2E.md` 6.1 (lines 2267 to 2272 of its revision 9) divide by Pr[not Fork] while dropping LP0; correct form Pr[BAD \| not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]; even perfect agreement with the final chain can coexist with a late verdict | 2.2, "What the theorems bound" and "The conditional form": the theorems bound BAD and not Fork_P, and BAD and not Fork jointly with LP0; the conditional bound above for positive Pr[not Fork]; the deterministic exception needs not Fork **and** LP0 on every execution; the 2^-100 example carries the extra term. Section 9's first bullet; `PROOF-E2-E2E.md` 6.1 (with B_comb) and 6.2 (eps_av is the failure of AVT, so eps_av and eps_bind cover not LP0). A search of the three notes for other divisions by Pr[not Fork] and for statements that drop LP0 found one more, the "Fork / common prefix" row of `PROOF-E2-E2E.md` section 7, which led with revision 6's "the theorems bound Pr[BAD and not Fork]" as a current statement; it now names that wording as revision 6's and adds the conditional bound. The other matches are in passages marked as an earlier revision's (2.2's revision-14 statement, the revision histories and their tables), or state the LP0 case on every execution (H6 lists the patterns and the matches). H1: on revision 15's toy, pairs with not Fork and not LP0, some with Fork_P; H2: an exact finite example where the division without the term is false and the corrected bound holds. **Corrected** |
| 2. Section 4's per-address paragraph: not Fork_P,alpha in its leading statement | Section 4, "Per address": Pr[BAD at a coin of alpha and not Fork_P,alpha] <= eps_cl + Adv_fb, the union form with Fork_P,alpha, and the Fork_alpha form on LP0 (revision 15's parenthesis said LP). **Corrected** |
| 3. Theorem 2: the authorization conclusion as a joint bound with LP0 under its hypotheses incl. L4; the deterministic inclusion under L1 to L5b separately | Section 6: "Conclusion (deterministic inclusion)" under L1 to L5b, no probability; "Conclusion without L5b": (a) the deterministic dichotomy under L1 to L5a, (b) Pr[an unauthorised consumption at a member address, and L1 to L5a (L4 included), and LP0] <= Pr[... and L4 and LP0] <= eps_cl + Adv_fb, the hypotheses inside the event, not as conditions; the proof's last sentence, section 0's Theorem 2 item and section 12's row likewise. **Restated; proved in draft** |
| 4. `PROOF-E2-QROM.md` 5.2 (c): narrow one sentence (an earlier verdict can depend on F(Y) for an already open Y; S4' needs the verdict in the recorded history and the target fixed before F(X) is used) | `PROOF-E2-QROM.md` revision 14, 5.2 (c) and its section 30. **Narrowed** |
| 5. The total 64 N_e = 60,392,448 also uses one owner identity per field on Good / Good' (outside B_coll classically) | 2.2, "Frozen targets": truncation gives N_e = 943,632 per identity on every transcript; the total uses one identity per field; `PROOF-E2-QROM.md` 5.2 (c) and 9.4 likewise. H3. **Stated** |
| 6. Common weights: the actual j = j(s) in both normalization factors; J for the birthday estimate | `PROOF-E2-E2E.md` revision 10, 5.5 step 2, and `PROOF-E2-QROM.md` revision 14, 9.7. H4. **Corrected; no figure moves** |
| 7. `PROOF-E2-E2E.md` 5.5: qualify "two restores bind the same X whenever it remains on-chain" (also in the scan range and passing the uniqueness tests) | `PROOF-E2-E2E.md` revision 10, 5.5, "Repeated restores", reason (1). **Qualified** |
| 8. Content binding: the 2^109 crossovers are for a fixed-target estimate; pricing CB for adversarially chosen headers and valid bodies needs a reduction (BIP 141 witness commitment) | Section 12, open item 2, and `PROOF-E2-E2E.md` 6.4, "What these crossovers measure". **Stated; the reduction is open** |
| 9. Status: verdict table and public status in round 15's wording | Section 12: round-15 verdict table, the end-to-end row and the open list in round 15's priority order; section 0's public status line in round 15's wording (round 14's line kept in the history) |

**What did not change.** Every displayed figure of revision 15 (eps_cl, the quantum displays, the D40 crossovers,
N_e = 943,632, 64 N_e < 2^25.85, the record terms 2^-166.15 and 2^-35.15, B_F = 2^-59.456893394 at Q = 2^128, the
content-binding limits 2^109 - 3 and about 2^66.03 / 2^74.03 below 2^109, the recovery and composed figures quoted
from `PROOF-E2-E2E.md`). H5 compares the numeric tokens of each revised note with its backup: every token of the
backup is still present at least as often, and every token added is listed and either a section or revision number or
a figure recomputed in H3, H4 or H7. H7 recomputes the figures that round 15 reproduced.

**Reruns.** Before the edits, the 41 earlier `proof_e2_*.py` scripts were run with `python3 -I -B` on a copy of the
notes as round 15 read them (the baseline); after the edits all 42 (with `proof_e2_r16.py`) were run on the revised
notes. Every script exits 0. 37 of the 41 earlier scripts print exactly their baseline output; 4 differ, each only in
lines that test the text of the notes: `proof_e2_e2e9.py` (Y7 looks for "Status: revision 9" and for J in the two
common-weight factors, now revision 10 and j, so it reports 6 of 7), `proof_e2_r15.py` (F7 looks for the revision-15
and revision-13 status lines, so 6 of 7), `proof_e2_r12.py` (its H8 now finds the string "Pr[BAD and not Fork] <=",
which 6.1 of `PROOF-E2-E2E.md` prints again, so 9 of 9 instead of 8 of 9) and `proof_e2_r6.py` (the line counts of the
notes). No line with a computed figure differs from the baseline in any script. The saved `.out` files are kept as
the record and not overwritten: 25 of the 40 earlier scripts with a saved output reproduce it (26 in the baseline:
`proof_e2_e2e9.py` and `proof_e2_r15.py` no longer do, `proof_e2_r12.py` now does). `proof_e2_r16.py` prints 8 of 8
and the same bytes on a second run.

**Status after this revision.** Theorem 1 (and, in `PROOF-E2-QROM.md`, Theorems 1-Q and 1-Q') in the Fork_P form:
**proved in draft**; GO under its model in external review round 15; checked once internally (check 11) and by no
human. Theorem 2: the deterministic inclusion proved in draft; the authorization conclusion a joint bound with L4 and LP0,
proved in draft (unchecked). End to end stays **NO-GO** (open): Pr[Fork or not LP0] over the population and the
horizon, Bitcoin content binding within the remaining budget, the wallet and device premises, recovery liveness, D40
and 0xC8, the SHAKE256 / QROM instantiation, and independent human review.
