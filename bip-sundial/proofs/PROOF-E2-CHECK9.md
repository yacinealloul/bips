# Check 9: hostile internal check of the answers to external review round 12

Scope: `PROOF-E2.md` revision 13, `PROOF-E2-QROM.md` revision 11 and `PROOF-E2-E2E.md` revision 7 (both parts),
against `REVIEW-R12.md` (and `REVIEW-R11.md` for context). Written by an AI agent as an internal check. **No human has
reviewed the notes or this check.** The three notes were not edited. Every figure below is recomputed by
`proof_e2_check9.py`, written from the displays in the notes and not from the authors' scripts (`python3 -I`,
standard library only). Its output is `proof_e2_check9.out`: 6 of 6 checks, byte-identical on a second run (SHA-256
0e1f5c66792286b01dd7e2875570381a19147452dc0acb892db80506e963e396; about 5 minutes a run). The
authors' scripts `proof_e2_e2e7.py` (6 of 6) and `proof_e2_r13.py` (8 of 8) were also rerun twice, and both reproduce
their saved outputs byte for byte.

Categories: **break** (a counterexample to a claimed statement), **error** (a wrong statement or figure),
**gap** (a step missing or mis-stated, with a repair in reach), **unclear**, **nit**.

## Verdict

No break, and no figure is wrong. The projected mass argument of E2E 5.5 step 2 (with 5.6) and of QROM 9.7 is correct
on my reading, and it is complete in both notes up to the points below. The coupling C = R, D = H on the pool set and
C = H, D = R elsewhere preserves the joint law, provided the pool set is fixed independently of the Branch40 tables
(premise D5). An exact toy shows the law test catches a wrong swap of that kind, and the agreement test catches the
others (K2, K3). The tree-exception inequality is exact and is applied in the right direction (K4). Every recovery
digit of the three notes reproduces independently (K1). Theorem F's new paragraph, the ledger inclusion direction,
rule R3 and the 2.4 definition are correct as stated.

What remains:
- one gap: the budget cap TB exists only in E_ideal, so Lemma W does not carry it to real wallets until it is
  charged or made a wallet rule (finding 1; the charge is negligible);
- one error: the main note still credits E2E revision 6 with the quantitative recovery bound in four places, which
  round 12 said revision 6 does not establish (finding 2);
- one unclear point: the N_X cap in the unhalted reference run (finding 3);
- nits.

Status after this check: recovery quantitative part **proved in draft with round 12's correction made, checked once
internally (this check), unchecked by any human**; end to end still **NO-GO** (ledger events and operational
assumptions unbounded).

## Findings

**1. Gap: TB is a cap of E_ideal only, and no step carries it to real wallets (E2E 5.6 item 4 "Budget cap TB",
5.5 "Premises of (ii)"; QROM 9.7 term (d)).** Revision 7 makes TB "a cap on the experiment", as round 12 asked: over
every label of every root of the population, at most 14 N_A candidate subtree evaluations. Roots are taken in a fixed
setup order and labels in index order, and a candidate loop that would exceed the total stops. The label it was
building and every later label then get no candidate and are never created. The note calls this "a setup event...
it costs liveness, not security". That is the right event inside E_ideal. The problem is the reduction step:
- A real wallet runs W9 on its own salts and has no such rule. It could not apply it anyway, because whether the cap
  fires depends on the salts of other roots.
- Lemma W relates a real wallet to E_ideal only for the same wallet program. On the event "the cap fires", the two
  programs differ: E_ideal removes labels that the real wallet creates.
- RC3's statement that "the accepted candidate of each label is a deterministic function of the root" is false inside
  E_ideal once the cap can fire, because it then also depends on the population.

So the event must be charged (or excluded by a wallet rule), not called a liveness loss. **Repair (no figure moves),
either way:**
- (a) Charge Pr[TB fires]. Under W10-F3 a candidate is discarded only when its salt repeats one of at most
  C_lab <= N_A earlier accepted salts of its wallet. On premise R (delta_R, already charged in 3.3) that happens with
  probability at most N_A 2^-128 (1 + 2^-63) given the past. The cap fires only after at least 13 N_A discards among
  the first 14 N_A candidates, so Pr[TB fires and R] <= C(14 N_A, 13 N_A) p^(13 N_A), which is at most
  **2^(-1242.8 N_A) at budget I and 2^(-1138.8 N_A) at budget II** (K5).
- (b) Make it a wallet rule: each root makes at most 14 C_lab candidate evaluations. The rule is deterministic, a
  restore can reproduce it, and summed over roots it gives the population cap.

Either one also has to be stated where RC3's determinism is claimed.

**2. Error: the main note still cites E2E revision 6 as the proof of the quantitative recovery bound
(`PROOF-E2.md` lines 994-998, 2227, 2638, 2695).**
- Section 3, "Where it must be discharged", says "Its revision 6 ... charges the exceptional events ..., so Spoof's
  bound is about 2^-161 / 2^-137 at Q = 1 ... (criterion met)".
- Section 7 says "that note proves in draft (Theorem RC, revision 6)".
- The DESC row of section 12 says "revision 6 after round 11: about 2^-161 ... met; ... the quantitative part rebuilt
  in revision 6 with Lemma DP, unchecked".
- The open list asks for "an external check of `PROOF-E2-E2E.md` revision 6".

Round 12 said that "revision 6 as written does not establish that step" (the masses on a pool collision). The header
paragraph, 14.12, the 128-bit row and the public status line are right. These four places are stale and overstate
revision 6. The section 8 table at line 2248 even points to revision 5. **Repair:**
- cite E2E revision 7 (the masses projected on Gamma through the reference run; unchecked);
- record that round 12 found revision 6's mass step wrong;
- ask for an external check of revision 7.

No figure moves (K1: the digits are those of revision 7).

**3. Unclear: the N_X cap in the reference run (E2E 5.5 notation and step 4; QROM 9.7 "Spoof").** Step 4 bounds
Pr_Ref[Spoof and not Coinc'] by a union over "the at most N_X distinct programs" in Ref. Ref is unhalted, and it
differs from M off Gamma and after the first Spoof, so its views need not be M's. The note's justification, "the
comparison run reads the same views, so the cap holds there too", covers M with Scan_I up to the first Spoof, not Ref.
The bound is right if N_X is a rule that holds in every run of the experiment (for example, the experiment admits at
most N_X distinct D40 programs into the views that scans read, whatever the oracle). Section 1 treats N_X as such a
rule. **Repair:** say so in 5.5, and note that Ref is an experiment of the same form, so the rule holds in it.
(Alternatively, count only the programs read up to the first Spoof. Ref's first Spoof is M's on Gamma, and the
union only needs the views up to that point.)

**4. Nit: "such a slot value is therefore uniform ... without conditioning on Gamma" (E2E 5.5 step 2, "In Ref no
unheld slot determines an answer"; QROM 9.7 "Agreement").** If two pairs have the same candidate leaf input (equal
anchors G, possible off Good'), the "unheld" slot of an uncreated pair is the slot of a created one, which the owner
has read. Then it is not uniform given Ref's state. The mass bullet conditions on Good' and not B_salt, so nothing
breaks. The sentence should say "for V in Good'" (or "for a pair whose candidate leaf input is not that of a created
pair").

**5. Nit: "Coinc' ... implies B_treeown+" (E2E 5.5 step 4; 5.6 "Owner collisions"; QROM 9.7).** Two equal slots
at the same candidate leaf input are not an owner collision. B_treeown+ needs two distinct inputs, and equal inputs
are a not-Good' event. The correct statement is Coinc' contained in (B_treeown+ or not Good'). That is all the proof
uses, since Gamma excludes both.

**6. Nit: what H1 (a) and H1 (f) of `proof_e2_e2e7.py` can see.**
- In H1 (a) the subtree values and slots are drawn in loops outside the tables, so the pool partition is independent
  of the Branch40 tables by construction. The test therefore cannot detect the failure that the coupling paragraph
  rules out by premise D5 (a partition that depends on Branch40 values).
- K2 runs that test on full tables (6 inputs, 243 configurations). The correct swap passes. A partition that reads one
  H value on Branch40, or a subtree value B computed from the Branch40 table, makes (C, D) dependent on the
  configuration, so the law test detects it.
- The wrong couplings "swap nowhere" and "swap everywhere" preserve the law. Only the agreement test detects them, and
  it does (K3, together with a partition that changes at issuance).
- H1 (f) prints Pr_M[Spoof and Gamma] = 0 for its printed policy on both toys. In K3 the Spoof probability off Coinc' is
  positive for every policy (policy 0: 17/54 = 17/54 <= 1 at 3 values; 225/512 at 4 values).

The text could say that D5 is the premise that carries the law, and that a law test alone does not detect every
wrong swap.

**7. Nit: stale wording in the E2E note.**
- Bullet (d) of the header still says that RC8 "bounds the exposure". Section 18 points this out, but the bullet
  itself is not qualified.
- The section-7 verdict paragraph cites "round 11 gave end to end NO-GO". It should cite round 12, which also gave
  NO-GO.

## What was checked and held

- **The projected mass argument, both notes.**
  - Step 1: Gamma is a function of omega that no call writes. Lemma A' gives the real run and Aux' the same values on
    Good'.
  - Step 2: Lemma H's per-omega inequality is multiplied by 1_Gamma and summed in L2 with Minkowski. This is valid
    for every call, classical calls included. The 1{precedes the halt} factor is only dropped, which is an upper bound.
  - On Gamma the states of M and Ref, and the hidden-set function, agree up to the first Spoof. So
    mu_k^Gamma <= E[1_Gamma ||Pi phi_k^Ref||^2].
  - The domain split is valid because the domains are disjoint.
  - Branch40 part: B determines the salt (sigma = B[0:16], 3.4 item 3), so outside B_salt at most m = 2 labels share
    a B value. This gives at most 2 m N_beta candidates per input, each uniform in Ref, for 2 m N_beta 2^-n. The
    relaxation to Good' and not B_salt is legitimate.
  - The other parts go through Corollary P' in Ref, whose tables C and D are independent of V.
  - The maximum is N_A 2^-n at both budgets.
  - QROM 9.7 states the same argument in its own words. Its bullets match E2E step by step, and the extraction
    amendment and the display are there.
- **The coupling's joint law (K2).** For every configuration, (H, R) -> (C, D) is a bijection of table pairs and
  (C, D) is independent of the configuration. The pool set depends only on V, H on the Leaf40 domain and setup data
  (P = Der("QW1/fbpub", ...) and B = Leaf40(0xC8, P || R_fb), 3.4 items 2 and 3), so D5 holds as written.
- **Agreement, masses, Spoof (K3).**
  - Setup: one exact toy with both collision types (label 0 with two births, issued; label 1 never issued), values in
    sets of 3 and 4, an adaptive birth choice, an attack query, an adaptive third query and a restore scan, with lazy
    exact enumeration.
  - M and Ref agree pointwise off Coinc', a stronger property than agreement on Gamma. Every disagreement is on
    Coinc'. The real scan and Scan_I give the same output off Coinc' and off Spoof.
  - Round 12's counterexample is reproduced: an answer other than p at the issued input occurs exactly when an unheld
    slot repeats it (78,744 leaves at 3 values, 28,932 at 4).
  - Given Ref's transcript, every unheld slot is uniform. Given M's transcript it is not (in 320 of 408 conditional
    laws at 3 values).
  - Pr_M[not Coinc' and hidden] = Pr_Ref[...] <= Pr_Ref[hidden] <= the uniform-slot bound, at every call and for every
    policy. Pr_M[Spoof and not Coinc'] = Pr_Ref[...] <= the union bound.
  - Three wrong couplings break the pointwise agreement.
- **Tree exception (K4).** The difference (sqrt(a + r) + h)^2 - (r + (sqrt(a) + h)^2) = 2h(sqrt(a + r) - sqrt(a)) is
  checked exactly. a = eps_G' - r contains the event-(a) term Q eps_S' and the Spoof union, as the proof needs
  (Gamma excludes event (f) only). The printed display is never below the outside-charged form on the grid (smallest
  log2 gap 2.3e-55, positive), and the two agree to 9 decimals.
- **Extraction amendment.** A validator's leaf call at the candidate leaf input of an uncreated pair of another label
  is answered from R in M, so it is a hidden call (event (a)), charged inside Q eps_S'. The created-pair and
  subtree-input cases stay owner collisions. The case list is now complete: D, genuine, same-label birth, other-label
  uncreated, other-label created or subtree input, and 0xC8.
- **delta_R absorption (K5).** The ratio is 0.333333393 at budget I and 0.333333334 at budget II, and at most 1/3 +
  256 / N_A for N_A >= 2^32.
- **Figures (K1).** Every printed digit is reproduced:
  - charged RC: 2^-160.999999350 / 2^-136.999999997 at Q = 1, and 2^-30 / 2^-22 at 2^128 (above them by a factor
    1 + 2^-95.27);
  - Lemma BB: 2^-24.527598014 / 2^-16.530308199;
  - composed: 2^-160.999999178 / 2^-136.999999997 and 2^-23.972236621 / 2^-15.974472112;
  - max log2(B/Q): -151.972236621 (I, at 2^128) and -136.999999997 (II, at Q = 1); -143.974472 at 2^128 for budget II;
  - Theorem F: 2^-185 / 2^-169 at Q = 1 and 2^-59.456893394 at 2^128; B_F reaches one at 2^157.73.

  Every row is convex on a 2,049-point grid. The criterion is met at both budgets.
- **Main note revision 13 and E2E section 18.**
  - Fork contained in CPF or not AV or not CB: a divergence at height <= (e + 1) P - 1 and W2's tip
    t >= (e + 1) P + M_T - 1 give height <= t - M_T.
  - The counterexamples to the reverse direction are right: a second valid body under a checked header is a CB
    failure without Fork, and a divergence above the epoch is a CP failure without Fork.
  - TV is independent of not Fork, AV and CB, and leaving TV as an open charged event is honest.
  - R3: the old spend in the final chain after a later epoch's release, at height <= (e + 2) P - 1 <= (e' + 1) P - 1,
    is Fork for that release.
  - The 2.4 definition (authorization at acceptance) equals Forge^acc, and Theorem F's monotonicity and stopping-time
    paragraph are correct.
  - The scope wording (necessary age condition; RC8 only for coins meeting its invariant) is right.

## Was anything weakened or overstated?

No criterion is weakened.
- The Spoof event is narrowed to pairs in R_t. That is what round 12 asked for, and both part (i) and the Scan_I
  comparison still hold with it.
- Theorem RC (ii) and Lemma BB gain premises (W9, W10, W10-F3, population, F3 subtree, TB). They are stated, not
  hidden.
- The overstatements are those of findings 1 (TB "costs liveness, not security") and 2 (the main note's revision-6
  citations).
- The authors do not claim human review anywhere. Every new item is marked unchecked.
