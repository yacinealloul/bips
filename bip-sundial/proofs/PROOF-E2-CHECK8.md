# Check 8: hostile internal check of the answers to external review round 11

Scope: `PROOF-E2.md` revision 12, `PROOF-E2-QROM.md` revision 10 and `PROOF-E2-E2E.md` revision 6 (both parts),
against `REVIEW-R11.md`. Written by an AI agent as an internal check. **No human has reviewed the notes or this check.**
The three notes were not edited. Every figure below is recomputed by `proof_e2_check8.py` (written from the formulas
in the notes, not from the authors' scripts; `python3 -I`, standard library only), output `proof_e2_check8.out`,
9 of 9 checks, byte-identical on a second run. The authors' scripts `proof_e2_e2e6.py` and `proof_e2_r12.py` were
also rerun: both reproduce their saved outputs byte for byte.

Categories: **break** (a counterexample to a claimed statement), **error** (a wrong statement or figure),
**gap** (a step missing or mis-stated, with a repair in reach), **unclear**, **nit**.

## Verdict

No break. The rebuilt Theorem RC and Lemma DP survive every attack I tried. That covers permutation invariance with
adaptive queries, a query after issuance, collisions between leaf values, never-issued labels, aliases, repeated
restores and several roots. Every displayed figure reproduces independently: Spoof, Lemma BB, the composed bound, the
TB sensitivity, the honest fallback and Theorem F. The answers to round 11 are correct in substance. Three gaps
remain, all local and none moving a figure: Lemma H is applied in the wrong run (finding 1), one case of the tree step
is missing (finding 2), and a policy premise is not written (finding 3). One error remains: a stale route is still
called valid and keeps an old figure (finding 4). The rest are unclear points and nits. Status after this check:
**proved in draft, unchecked by any human; end to end still NO-GO** (the ledger events are excluded, not bounded).

## Findings

**1. Gap: Lemma H is applied "in the pool run" (E2E 5.5 step 2; Lemma BB and QROM 9.7 by reference).** Step 2
reads: "Work in the pool run of Lemma DP ... Its hidden set S'_BB(t) holds ... every pool branch input sort(s, B_lambda)
whose slot is not held ... S'_BB(t) is a function of V, the pool, the setup data and the creation and exposure
records, so H1 to H3 hold, and Lemma H ... gives sqrt(Pr_Aux'[E and Good']) <= sqrt(Pr_G[E and Good']) + ...". Lemma H
is a per-omega hybrid between the real oracle and the masked oracle, run on the same randomness. The pool run has no
unmasked counterpart. Drawing the assignment pi_lambda at issuance is a valid lazy sampling only in the masked run. In
the real run, a superposition query before issuance can put amplitude on c(lambda, beta) and read the leaf value. This
is the ordering defect that round 11 found in Theorem F, now in a second place. **Repair (local, no figure moves):**
apply Lemma H in E_ideal between Aux' and the masked run with real leaf values. There the hidden branch set is
{sort(H(c(lambda, beta)), B_lambda) : beta not created by t}. It is a function of H at the candidate leaf inputs (part
of omega, fixed before the first call, written by no call) and of the creation record, so H1 to H3 hold in that run.
Lemma DP is then used only to evaluate the right-hand side. It gives equal joint laws for (transcript,
adversary-accessible registers, leaf-value vector, issuance record, tree table off the candidate leaf inputs). S(t_k)
is a function of those, so mu_k and Pr_G[E and Good'] are the same in the pool run. Lemma DP's own statement is already
of this form ("the pool run and the masked run ... give the same joint law"), so only step 2's wording and order need to
change. Lemma DP's statement should also define the masked run's hidden branch set in these terms, since "slot" has no
meaning in that run.

**2. Gap: the tree step omits hidden pool branch inputs (E2E 5.6 item 4, "Tree step"; QROM 9.7 "Step 1 of 9.5,
aliases included").** The validator's branch input is sorted into three cases: in D (event (d)), "another owner input"
(B_treeown+, event (f)), or the issued input. A fourth case is missing: a **hidden** owner input, that is the branch
input over an unheld slot of lambda or of another label. In the masked run that call is answered from R, so an
equality with P* is not an owner collision. It is event (a), a classical call in the hidden set. Event (a) is already
charged through Q eps_S'^BB (2 m N_beta 2^-n <= N_A 2^-n), so no figure moves, but the case analysis should name it,
as it does for the leaf call ("another birth's candidate leaf input ... event (a)"). Related imprecision in Lemma DP's
proof (c): "c(lambda, beta*) and the branch input over slot 1 leave the hidden set" is false when an unheld slot has the
same value as slot 1, because the "at least one slot" rule then keeps that input masked. This happens only on Coinc'
(inside B_treeown+), and both runs follow the same rule. K4 includes such collisions and finds the laws equal.

**3. Gap: the policy premise behind D2 is not written.** Lemma DP (a) needs that, before lambda's issuance, the owner
evaluates no candidate leaf input of lambda. The note cites "the scan of lambda's root runs only after that root's last
creation, by RC3 and A_dev clause 1". RC3 binds only "a wallet restored from the backup". Nothing in QW1-REC forbids the
active device from running the RC3 scan itself, for example as a backup test or a "verify recovery" feature, and then
creating more labels. For labels created after such a scan, D2 fails, and step 3's "the issued set is final at the
first restore" does not describe the run. **Repair:** add a rule in the style of FB-R's self-test ban. A device that
has evaluated any candidate leaf input other than the one it is creating (a scan, a dry run, a test vector from a real
root) never creates under that root again. Equivalently, any scan counts as a restore for RC3. Until then, Lemma DP
rests on an unwritten premise.

**4. Error: a stale route is still called valid and keeps an old figure (E2E 3.3; `PROOF-E2.md` section 12).** The
3.3 table keeps the row "same, Spoof added outside the square root instead", with max log2(B/Q) -151.947 / -137.000.
The text below it calls this row and the slot-coupling row "the other two valid ways to charge the restore scan". 5.6
now says that both rest on Lemma BCP, which does not reach RC0 with Lambda inside the birth, and that they are not
used. Recomputed with revision 6's charged Spoof bound (K3), the 2^128 digits do not move (-23.947031 / -15.947898).
The budget II maximum, however, is **-135.999999998**, not -137.000, because the Spoof constant 2^-137 is added to the
printed theorem's own 2^-137. The route still meets the criterion. `PROOF-E2.md` section 12 still lists "The same with
a restore scan, through the coupling" as **proved in draft**, "composed 2^-23.947031 / 2^-15.947898, met (B8; same
figures as `PROOF-E2-E2E.md` 5.6)". For RC0 as written, that status is stronger than what is proved. It should read
"not established for RC0 (Lambda in the birth); figures from revision 5's withdrawn Spoof bound".

**5. Nit: rounding direction at Q = 1.** E2E 3.3 says "At Q = 1 the bound is 2^-161.00 (I) and 2^-137.00 (II)". Several
tables print max log2(B/Q) = -137.000 at budget II. The exact values are 2^-160.99999935 and 2^-136.999999997 (K1, K2),
both above the printed exponents, by 6.5e-7 and 2.5e-9 bit. This is the class round 11 flagged for the high-Q Spoof
values. Write "≈" or round up (-160.99 / -136.99). No verdict depends on it.

**6. Nit: stale text.**
- E2E 5.6, last paragraph, says that `PROOF-E2.md` revision 11 "still quotes revision 5's Spoof figure ... and describes
  item 4 as 'Lemma D per label'". Revision 12 corrected both.
- E2E 14, "Owed in `PROOF-E2.md`", is now done.
- The verdict in E2E 7 says "the final pass closes the three gaps it found (Lemma D per label for the restore scan's tree
  values, ...)", which credits a withdrawn lemma.
- The sources line of E2E 1 cites `PROOF-E2-QROM.md` "revision 8; revision 9's section 9.7". Lemma DP is in revision 10.
- QROM 9.7 (lines 1177 to 1179) has a truncated sentence: "a creation unmasks exactly / values it exposes". E2E 5.6 has
  the full form.

**7. Unclear: the classical composition predates birth binding and the restore scan.** E2E 3.3 ends with "Classical
Theorem 1 composes the same way ... the total is 2^-137.0" (from `proof_e2_r8.out` R3). Under RC0 with a restore scan,
three things change: eps_cl's N_T' ("owner tree-hash evaluations") includes the scan's 2 N_A N_beta evaluations, J gains
the factor N_beta, and Spoof is added. Classically, the analogue of Lemma DP is ordinary lazy sampling, but it is not
written. Without it, the tree term q_T N_T' 2^-b at q = 2^128 is 2^-133.54 (I) and **2^-125.54 (II)** (K5), above the
stated total of 2^-137.0. The criterion would still be met. Either write the classical lazy-sampling step or recompute
the classical row.

**8. Unclear: Theorem RC (ii) and the scan's halting rule.** Step 4 samples H at never-held branch inputs "at the end",
but the halting rule ("halt at the first Spoof") reads those values at each scan. The argument is sound if Spoof is
evaluated in the unhalted run G_I, which never reads them, and then transferred because G_I and the halted run agree up
to the first Spoof. Say so in one sentence.

## What was checked and holds (no finding)

- **Same-label collision (round 11, RC item 1).** The probability is 2/N - 1/N^2. The leaf half (two equal slots) is
  Coinc', inside B_treeown+. The branch half is H at distinct inputs, sampled lazily after every program is fixed, and
  it is counted by the union N_X N_A N_beta 2^-n, because the issued program is one of the N_X programs. Every
  cross-label coincidence of pool branch inputs implies two distinct owner tree inputs with equal outputs (a same-label
  slot equality, a subtree-root equality, or a 0xC6 leaf value equal to a 0xC8 subtree root). Coinc' depends on inputs
  only, so lazy sampling at the outputs is unaffected.
- **Exceptional events charged (RC item 2).** The figures are -182.081841290, -161, -204.081136262 and -222.540568381
  (I), and -166.081841290, -137, -188.081136262 and -214.540568381 (II). The bound is 2^-160.99999935 / 2^-136.999999997
  at Q = 1 and 2^-30 / 2^-22 at 2^128, with an excess factor of 1 + 2^-95.27. Max log2(Pr/Q) is -158.0 / -137.0, and
  the curve is convex on a grid of step 1/8. The printed -182.08, -166.08, -204.08 and -188.08 are now valid upper
  bounds.
- **Sorted branches (RC item 3).** Both orders give 2 m N_beta = 2^27.4594 candidates per input, less than N_A, so
  eps_S'^BB = 2^-288 / 2^-280 is unchanged. The printed masses 2^-292.5, 2^-293.5 and 2^-297.5 are upper bounds.
- **Adaptive scans (RC item 4).** Off Spoof, the real scan and Scan_I make the same matches, uniqueness tests and RC4
  verdicts. The issued set of a root is final at its first restore, while other roots keep creating on disjoint labels.
- **Lemma DP (BB item 4).** On an exact toy richer than G3 (K4: 3 births, leaf values in [3], branch answers in [2], an
  adaptive second query before issuance, an adversary query after issuance under the "at least one unheld slot" rule,
  collisions allowed, 630 policies), the pool run has exactly the law of the masked run for every policy tried. A
  negative control shows the toy has power: a mask that depends on which birth holds which value differs from the pool
  law. The argument in (a) and (b) is right. Before issuance the transcript depends on the leaf values only as a set,
  so beta* is independent of pi given the pool. pi(beta*) is therefore uniform, and the transposition gives an i.i.d.
  pool and a uniform bijection on the other slots. Never-issued labels need no exchange. Labels are handled one by one
  with independent pools. D (every tree input except the owner setup inputs) and T (per potential label: its subtree
  values, s_1 and the root over (s_1, B_lambda)) are functions of rho at time 0, and F = H on D is independent of rho.
  Putting never-issued labels in T is necessary, because T must be fixed before anyone knows which labels will be
  issued. In the alias case v' = B_lambda, B' = s_1, both values are in T.
- **TB.** N_T' = 16 N_A at both budgets, so the target set fits while labels average at most 14 candidates. If the
  2 N_A extra targets were not counted, the figures would be -23.852313 / -15.854335 (identical whether or not 2 N_A is
  also added to the owner birthday term).
- **Lemma BB and the composition.** BB is -24.527598 / -16.530308 at 2^128 and the composed bound is -23.972237 /
  -15.974472, with maxima -151.972237 / -136.999999997, convex. The honest fallback gives composed -130.540055 (I, met)
  and -122.540055 (II, not met). The authors' "fallback route" row is the composed one; Lemma BB alone gives
  -130.540356 / -122.540356. Budget II rests on Lemma DP, as the notes say.
- **Theorem F.** B_F(Q + V_F) is 2^-59.456893394 at 2^128 and 2^-185 / 2^-169 at Q = 1, convex. Lemma H now comes
  first and the digest is programmed only in the fully masked game. The merged table U is uniform and independent of
  the coordinates. The target sets are fixed at setup (empty at unused tweaks), and x_o is withdrawn before Pre_o opens.
  Forge^end lies inside Forge^acc on every event sequence of length up to 5 over two intents. The 442 sequences in the
  difference are exactly those where an acceptance comes before the owner signs that intent (K6).
- **Lemma K(b).** Brute force for Lambda <= 4 and L <= 6: with two chains, one release exposes only its own epoch at
  levels <= j_0; with a single chain it also exposes every earlier epoch. Theorem 1's cases A2 and B2 use only K(a)
  and Lemma T, never (b).
- **Ledger.** The joint form Pr[BAD and not Fork], the division by Pr[not Fork] and the list for an unconditional bound
  are correct. I found no remaining sentence that reads as a conditional bound. Section 1.8's examples are right:
  window [69, 71] at P = 6, M_T = 3, e = 10, and slack W = 0 / 6 / 30 at P = 6 / 12 / 36 with C = 3.

Nothing was weakened to pass: every criterion is still B(Q) <= Q 2^-128 for 1 <= Q <= 2^128. The figure Spoof at Q = 1
got worse (2^-222.5 became about 2^-161) and is reported as such. End to end remains **NO-GO**.
