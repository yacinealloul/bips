# Check 10: hostile internal check of the answers to external review round 13

Scope: `PROOF-E2.md` revision 14, `PROOF-E2-QROM.md` revision 12 and `PROOF-E2-E2E.md` revision 8, checked against
`REVIEW-R13.md` (with `REVIEW-R12.md` for context). This is an internal check written by an AI agent. **No human has
reviewed the notes or this check.** The three notes were not edited. Every figure below was recomputed by
`proof_e2_check10.py`, which I wrote from the displays in the notes. It shares no code with `proof_e2_r14.py` or
`proof_e2_e2e8.py`. Its output is `proof_e2_check10.out`: 8 of 8 checks as expected, byte-identical on a second
`python3 -I -B` run (SHA-256 b7c8302f22c07242fc0bdbef7aa6dd13b8d89950695cd4100aff2c186e1b4dc8; about 4 seconds a run).
I also reran the authors' scripts `proof_e2_r14.py` (7 of 7) and `proof_e2_e2e8.py` (7 of 7). Both reproduce their
saved outputs byte for byte.

Categories: **break** (a counterexample to a claimed statement), **error** (a wrong statement or figure),
**gap** (a step missing or mis-stated, with a repair in reach), **unclear**, **nit**.

## Verdict

No break, and no figure is wrong. Every round-13 item has an answer, and the mathematics of the answers holds:

- **TB prefix event.** The argument is correct (C3). TB_fire and Rep_K are decided by the prefix. For every event E,
  Pr_{E_ideal}[E] <= Pr_{E_ideal^TB}[E or Rep_K] + eps_TB. The fresh-salt coupling is exact until the first repeated
  seed.
- **Sharper binomial bound.** It is correct (C1, C2). The exponents per N_A are -1243.252979590 (I) and
  -1139.252979590 (II). These are exact closed forms, valid for every even A, and below the printed -1243.252 /
  -1139.252. The old union is -1242.802747431 per A at A = N_A, so revision 7's -1242.803 was indeed false.
- **eps_TB placement.** eps_TB is now in every uncapped display and inside the square root of 3.3, before Lemma W.
- **Salt restriction.** It is kept in every term that uses m, and the final bound mu_k^Gamma <= N_A 2^-n holds
  (C4; one presentational point in finding 9).
- **Premise TD.** It does make body* a function of the pre-opening transcript. It never failed on my own exhaustive
  toy (331,776 runs), and TD with AV implies AVT (C7).
- **Figures.** Every composed figure reproduces to the printed digits: RC, BB, composed, Theorem F, budget II at
  2^128, the absorption ratio and the content-binding crossovers (C5, C6). The criterion is met at both budgets.

What remains:
- **Three errors of propagation** (findings 1 to 3). The main note makes Theorems 1, 1-Q and 1-Q' conditional on TD,
  but that condition did not reach `PROOF-E2-E2E.md` (no mention of TD anywhere, though Lemma BB and 3.3 are
  re-counts of Theorem 1-Q'), the QROM note's own theorem statements and section 26, or sections 6 and 9 of the main
  note.
- **One gap of scope** (finding 4). TD is stronger than the proof needs. Every transcript that TV and AVT leave
  ambiguous contains a content-binding (CB) failure. TV and CB together also fix body*. TD fails on runs where TV and
  CB hold, for example when an earlier candidate is invalid and its verdict is still pending. So the open charge
  Pr[not TD] can be replaced by Pr[not TV], and CB is charged anyway.
- **One gap of justification** (finding 5). E2E 3.4 item 2 and the parenthetical in 3.3 still apply delta_R to the
  uncapped run. The sentence is true, but only by the new prefix route, which those passages do not cite.
- **Smaller points** (findings 6 to 10).

Nothing was weakened. TD is a new premise that the notes state openly. The status lines say "conditional", and the
statuses say "proved in draft" or "open" throughout. No note claims human review.

## Findings

### 1. (error) `PROOF-E2-E2E.md` revision 8 never states premise TD, though its bounds are conditional on it

`PROOF-E2.md` revision 14 restates Theorems 1, 1-Q and 1-Q' as conditional on TD. Lemma BB (E2E 5.6) is "Theorem
1-Q' with birth-bound secrets", a re-count of it. 3.3 composes Lemma BB into the real-wallet bound. Section 7
carries the composed figures and the public status line. None of these says "under TD"; C8 finds no occurrence of
"premise TD" in the file. The only trace is section 20's "Status after this revision", which lists "the
body-selection premise" among the unbounded ledger events. That sentence is not attached to any display.

E2E revision 8 was written before main revision 14 (21:20 against 21:37), which explains the omission. As it stands,
however, a reader of E2E 3.3 or 5.6 sees a bound stated without one of its premises.

*Repair:* one sentence each in 3.3, 5.6 (statement), 5.7 and section 7: "conditional on premise TD of `PROOF-E2.md`
2.2, as Theorem 1-Q' is".

### 2. (error) QROM revision 12: the theorem statements omit TD, and section 26 misdescribes the revision

The only change to `PROOF-E2-QROM.md` for TD is one sentence in 5.2 (c). It says "this item, and Theorems 1-Q and
1-Q', are conditional on TD". The two statements themselves do not mention TD: **Theorem 1-Q** in section 0 (line
134), **Theorem 1-Q'** (line 173), and the status table rows "Theorem 1-Q ... proved" and "Theorem 1-Q' ... proved"
(lines 107 and 110). Neither do the revision-12 header paragraph or section 26. Section 26 also says "Revision 12
changes section 9.7 only (and this file's header and section 11)", which is now false, because 5.2 (c) changed too.

The authors' report says the revision number was left unchanged on purpose. That choice is defensible, but then
section 26 must list the 5.2 (c) sentence. The main note's sentence "the same T*(X) in its 5.3 and 9.4" points to two
places in QROM that carry no TD pointer either.

*Repair:* add "conditional on premise TD (`PROOF-E2.md` 2.2)" to both theorem statements and both status rows, and
list the 5.2 (c) edit in section 26.

### 3. (error) Main note sections 6 and 9 keep revision-13 statements that revision 14 superseded

- **Section 9, first bullet** (lines 2415 to 2419). It still describes the unconditional form as "a separate term for
  the timely validity verdict TV, or one combined availability-and-timeliness term (2.2, revision 13)". Section 2.2
  now says those forms "are superseded by the TD form", and the target form is
  Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TD].
- **Section 6.** "Theorem 1 still holds with no condition on censorship" (line 2276) and "(Theorem 1 has no such
  condition)" (line 2154) are now true only under TD. The same holds for the "freeze, not theft" corollaries of
  section 7 ("Theorem 1 applies (no theft)", line 2319). TD concerns the timing of verdict publication, which is
  exactly what a withholding or delaying adversary acts on.

`proof_e2_r14.py` D7 reports "stale: none" because it searches only for the passages it was told to replace.

*Repair:* rewrite the section 9 bullet with the TD form, and add "(under premise TD)" to the three Theorem 1
citations in sections 6 and 7.

### 4. (gap, scope) TD is stronger than the proof needs; TV with CB also fixes body*, and the gap the reviewer found lives only on CB failures

C7 is my own exhaustive toy: two heights, two candidates per header, publication times with ties and late
publication, validity per prefix, and timing of each (candidate, prefix) verdict; 331,776 runs. It confirms what
revision 14 claims:
- the TD procedure returns the true body* on all 124,416 TD runs;
- TV and AVT leave 1,264 of 4,960 transcripts with two values of body*;
- dropping the prefix clause gives wrong answers (3,480 runs);
- TD and AV imply AVT (no counterexample).

It also shows two things the notes do not say:
- **Every** one of the 1,264 ambiguous TV/AVT transcripts contains a run with a CB failure, that is, two different
  bodies under one header both valid on the same prefix. This must be so. If A's verdict is pending and B is
  positively judged, body* differs between runs only when A can be valid, and then A and B are both valid on that
  prefix. The same applies to D2's (k + 1)/R amplification: it needs k + 1 candidates that can be valid at once.
- On the 6,912 runs where TV and CB hold, a procedure that reads only the pre-opening transcript is right on every
  one. The procedure takes, at each height upward, a candidate with a positive verdict on the established prefix. But
  **TD fails on 2,112 of these runs**: an earlier candidate is invalid and its verdict is still pending, which is
  harmless under CB.

Consequence. Let T'(X) be the target set that the TV procedure computes. It is always a transcript function, and it
equals T*(X) on TV-and-CB runs. Then Pr[BAD and not Fork and TV and CB] is bounded by the search bound for T'. That
gives Pr[BAD] <= eps + Pr[CPF] + Pr[not AV] + Pr[not CB] + Pr[not TV]. Since TD and AV imply TV, Pr[not TV] <=
Pr[not TD] + Pr[not AV], so this route is never worse than the TD form, and it is strictly better when TD fails only
through invalid earlier candidates. That failure can be cheap for an adversary: a body under a copied header, published
before the honest one, whose negative verdict is slow. TV still needs the same stopped-experiment proof, so this is a
narrowing of the open item, not a closing of it. It does not affect the conditional theorems.

The note's own D1 remark ("If both are valid, CB fails") points the same way, but the note never draws this
conclusion. *Repair:* either state the TV-and-CB route as the charged form, or say why TD is preferred, for example
because the theorems are meant to hold without CB.

### 5. (gap, justification) E2E 3.4 item 2 and 3.3's parenthetical still apply delta_R to the uncapped run

Revision 8 removes the "bounded-count allowance over the uncapped run" from 5.5 and 5.6, which was round 13's
objection. It leaves the same step in two places:
- **3.4 item 2.** "all candidate inputs are distinct except with probability delta_R <= N_T'^2 2^-257", in E_ideal,
  where the number of candidates is not bounded.
- **3.3.** "For revision 4's design in the first display, delta_R likewise bounds the repeated-seed event of the at
  most N_T' candidates that the budget allows". The budget is not a cap on real wallets (5.6 item 4 says so).

The statement is nevertheless **true**, by the new route. A repeat anywhere in the uncapped run is either Rep_K or
needs evaluation K + 1 without Rep_K, which is TB_fire and not Rep_K. So Pr <= C(K, 2) 2^-256 + eps_TB =
2^-185.3853 (I) / 2^-169.3853 (II) <= delta_R (C3). No figure moves. *Repair:* cite this route in 3.4 item 2 and
replace "that the budget allows" in 3.3.

### 6. (nit) The X1 toy shows the logical gap at a cap of 2A, not at the notes' 14A

The toy behind "a toy shows that run repeats a seed with probability 0.0355 against the bounded allowance 0.0273"
uses K = 8 for A = 4 labels, a cap of 2A. I reproduce 0.035512 against 28/1024 = 0.027344 (C3). At the notes' ratio,
K = 14A = 56, the allowance C(56, 2)/1024 = 1.504 exceeds 1, so this toy says nothing about revision 7's number. At
the real parameters revision 7's conclusion (repeat probability <= delta_R) was in fact true (finding 5). Only its
derivation was missing. The notes do not claim more than a derivation error, but "shows that run repeats a seed ...
against the bounded allowance" may be read as a numerical refutation. *Repair:* add "(at a cap of 2A; at the notes'
14A the statement holds by the prefix bound)".

### 7. (nit) x = 13 is near-optimal, not optimal; the exact per-A exponents converge to the saddle value

The coefficient bound holds at every x > 0, and x = 13 is a valid choice. The minimiser of
(1/2) ln(1 + x/2) + (27/2) ln(1 + x) - 13 ln x is x* = 13.435213074, where the per-A exponent is -1243.253711389 (I)
and -1139.253711389 (II), 7.3e-4 bit per A below c(13) (C1). The exact per-A exponents (A = 2 to 2048, big
integers) increase toward this saddle value, not toward c(13). E2E 5.6's statement "the x = 13 form is a bound for
every even A, not a limit" is right. `proof_e2_e2e8.out` X2's "increasing in A" with every value below -1243.252980
is consistent with this. Nothing to change, except that no text should call c(13) the limit.

### 8. (nit) The TB union counts 13A discards where TB_fire needs 13A + 1; A odd is not covered

TB_fire leaves at most A - 1 acceptances among K = 14A evaluations, so at least 13A + 1 discards. The notes take the
union over sets of 13A positions, which is conservative. The loss is a factor of order 1/p, about 96 or 88 bits in
total, not per A (C2 prints both sums on every toy). The closed form is written for even A. Both budgets have even
N_A, and for odd A the same argument works with floor(A/2) positions of weight p/2. Nothing to change.

### 9. (nit) The weighting display in E2E 5.5 step 2 and QROM 9.7 is not literal; its conclusion holds

The display multiplies Good'-conditioned weights omega_D = Pr[w in D | Good', sigma] by per-point bounds and by
Pr[Good' | sigma]. For the non-branch domains, Corollary P' bounds Pr[x in S and Good' | ...], so the clean form
uses unconditioned weights there: Pr[w in S, D, Good' | sigma] <= Pr[w in D | sigma] c_D 2^-n. For the branch domain
the slot-uniformity bound needs Good' (as the note explains), so it keeps the Good'-conditioned weight. The sum of
the mixed weights, Pr[Good', branch | sigma] + Pr[other domains | sigma], is at most 1. So mu_k^Gamma <= max_D c_D
2^-n = N_A 2^-n follows (C4 checks that N_A is the largest constant at both budgets: record 2^22.46, chain 2^26.46,
branch 2^27.46, leaf 2^32 or 2^40). The intermediate expression "sum_D omega_D c_D 2^-n" with Good'-conditioned
weights needs Corollary P' read pointwise in tau with the normalization Pr[Good' | sigma]. Round 13 itself suggested
the route, so this is presentation only.

### 10. (nit) "Above a placeholder every height holds a placeholder" is a choice, not a consequence

Revision 13's definition does not say whether a block can be "valid on" a sequence that contains a placeholder.
Revision 14 fixes that it cannot and calls this a "consequence of the definition". It is harmless, since any
placeholder at a height <= (e_rho + 1) P_alpha - 1 is already Fork because `C_inf` has a block at every height.
"Makes explicit" would be more accurate as "adds to the definition".

## Items checked and found right (no finding)

- **R4** (1.8): settlement depth on the current active branch, with former confirmations kept as history. This is
  round 13's wording.
- **D5**: BAD(iii) is strictly contained in Forge^acc. The inclusion is right, and Adv_fb bounds BAD(iii) from above.
- **Absorption ratio**: 0.333333392705147 at budget I. "At most 0.33333339" was false, "less than 0.33333340" holds,
  and the supremum over N_A >= 2^32 is 0.333333392937978 (C5).
- **Content binding**: the per-query criterion holds while Q + 2 + 1/Q <= 2^128 / (8N), so up to 2^109.000000000
  (N = 2^16) or 2^101.000000000 (N = 2^24). The bound reaches 1 at 2^118.5 or 2^114.5 (C5). The two ways to close the
  item are stated, and the binding assumption is written as an explicit premise. Nothing is weakened.
- **Composed figures** (C6, eps_TB = 2^-1000 as an upper bound):
  - RC: 2^-160.999999350 / 2^-136.999999997 at Q = 1, 2^-30 / 2^-22 at 2^128.
  - BB: 2^-24.527598014 / 2^-16.530308199.
  - Composed: 2^-160.999999178 / 2^-136.999999997 at Q = 1, 2^-23.972236621 / 2^-15.974472112 at 2^128.
  - Max log2(B/Q): -151.972236621 (I, at 2^128) and -136.999999997 (II, at Q = 1).
  - Budget II at 2^128: -143.974472112.
  - Theorem F B_F(Q + 1,237): 2^-59.456893394 at 2^128.
  - The maxima, found by grid and golden-section search, lie at the endpoints. Adding eps_TB moves no digit.
- **Liveness.** TD adds no wallet or signer rule, so Theorem 2 and its proof are unchanged. Only the "no theft" halves
  of its corollaries now rest on TD (finding 3).
- **Fact F2 and Fork.** Fact F2 and the Fork definition are unchanged. A placeholder above a placeholder changes no
  Fork event (finding 10).
- **Statuses.** "Proved in draft", "assumption" and "open" are used consistently. TD's charge (the stopped
  experiment) is marked open. No note claims human review.

## Open after this check

- The three propagation errors (findings 1 to 3) are edits only.
- The TV-and-CB route (finding 4) would narrow the open item to Pr[not TV]. Either way, the stopped-experiment proof
  is still owed.
- Everything round 13 listed for end to end remains open: ledger bounds, Bitcoin content binding beyond about 2^109,
  the wallet and device premises, recovery liveness, D40 and 0xC8, and independent human review.
