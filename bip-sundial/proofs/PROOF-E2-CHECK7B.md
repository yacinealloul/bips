# Seventh check (second checker) of E2: PROOF-E2.md rev 11, PROOF-E2-QROM.md rev 9, PROOF-E2-E2E.md rev 5

Written 2026-12-05 by an AI agent acting as a hostile checker. **No human has reviewed anything here.** It checks the
round-10 repairs (`REVIEW-R10.md`; the attacks and counterexamples cited are the round-10 reviewer's). Script:
`proof_e2_check7b.py`, output `proof_e2_check7b.out` (9 of 9 checks pass, byte-identical on a second run), written from
the notes' text, not by importing the authors' scripts.

**Naming.** A checker of another workflow run wrote `proof_e2_check7.py` / `.out` at 15:42 the same day, while this
check was running (no `PROOF-E2-CHECK7.md` existed when this file was written). To avoid overwriting its work, this check
uses the names `proof_e2_check7b.py`, `proof_e2_check7b.out` and `PROOF-E2-CHECK7B.md`. Where the two checks overlap, the
figures agree.

**Verdict.** No break found. Birth binding (RC0) closes the round-10 alternative-birth attack and every variant tried.
The figures reproduce. There are 2 gaps in the proofs (findings 2 and 3), 1 gap in the recovery claim's liveness scope
(finding 4), several unclear points, and no errors. End-to-end 128-bit security stays **not established**. Every new
proof is still unchecked by a human.

## Script reruns

Every `proof_e2_*.py` (23 files, including the concurrent checker's `proof_e2_check7.py`) was rerun with
`python3 -I -B`. All exit 0. Every saved output is byte-identical except two whose differences were explained before:

- `proof_e2_r6`: one line prints the notes' body line counts, now 2,421 and 1,259.
- `proof_e2_check6`: 11 of 12, by design since revision 4.

`proof_e2_lemmas.py` has no saved output; it prints "ALL CHECKS PASS". `-B` kept this check from writing bytecode.
`__pycache__/proof_e2_e2e5.cpython-314.pyc` (15:31) was written by someone else's import, not by this check.

## Findings

### 1. ok: birth binding stops the alternative-birth attack class (priority 1)

H6 uses real SHAKE256, the full 1,023-step chain, two labels, and 440 births per label (e_0 from 86 to 105, all 22
valid pcodes). It tries nine programs an attacker can build from public data:

- the round-10 A' (public G, e_0 = 90);
- the genuine e_0 with three other pcodes that have the same Lambda;
- a two-chain-shaped leaf with F := G;
- shifted anchors taken from released chain values (g_1 with e_0 = 101, g_2 with e_0 = 102);
- the genuine leaf under another label's subtree;
- the genuine fields under leaf version 0xC4.

With label-only derivation (revision 4), the scan adopts four of them, A' included: the reviewer's attack class.
Under RC0 it adopts none. Once the payer funds A, the scan binds A to birth 100 only. The owner's own birth-90 chain
does not reach A's anchor, so in the round-10 replay the restored wallet releases nothing that opens A.

The reduction in Theorem RC holds. A scan binding needs X = Prog(lambda, beta), and Prog hashes the hidden anchor of
that exact birth. So with no Spoof, binding implies issuance.

Repeated restores, every order of fundings (V9), outstanding records (RC7, finding 10) and RC4 griefing were also
checked. RC4 can only fire on a Spoof or a tree collision, so an attacker cannot use it to freeze a label. No attack
was found. *Fix:* none.

### 2. gap: the restore scan's tree values are excluded from the targets for the wrong reason (priority 4)

QROM 9.7 ("Counts") and E2E 5.6 say that the leaf and root values of never-created pairs, evaluated by the restore
scan, are not tree targets, because "their outputs are in no program on chain outside Spoof". That is a statement
about which hits are useful. It is not what Lemma S' needs: its targets must be fixed at setup (S4'). The created pair
of each label is chosen adaptively, so "the created pairs' trees" is not a setup-fixed set.

If every potential pair's leaf and root were counted, N_T' + 2 N_A N_beta targets would break term (d). H2: max
log2(B/Q) is -130.54 at budget I and **-122.54 at budget II (criterion fails)**; the concurrent check's C2(d) agrees. So
this step decides whether the criterion holds. QROM 9.7 itself flags it as unchecked.

The claim survives by either of two arguments. The notes should write one of them.

- **(a) Lemma D, applied per label.** Use the birth-indexed candidate set C_lambda = {(0xC6, G(lambda, beta) ||
  le24(e_0) || pcode) : beta}. The points are pairwise distinct on Good', and each is masked until creation (D4, mass
  N_A 2^-n, as printed). One leaf value l_lambda is drawn at setup and handed to the chosen point at creation. D2 and
  D3 hold before creation, and the scan runs only after the last creation (RC3). Every pair's tree input is fixed at
  setup in the pre-sampled experiment, so the never-chosen ones are owner setup inputs, outside D. T then holds
  l_lambda, the root over (l_lambda, B_lambda) and the subtree nodes: at most N_T', as printed. The extraction of 9.5
  step 1 needs no other target. A non-owner call at a never-chosen leaf input is event (a).
- **(b) Count the scan as honest calls.** Count the scan's 2 N_A N_beta leaf and branch evaluations (2^58.46 at I,
  2^66.46 at II) as honest calls in Lemma S', as Theorem F step 4 does for validators. H2 gives:

  | Budget | At Q = 1 | At Q = 2^128 | Max log2(B/Q) |
  |---|---|---|---|
  | I | 2^-160.84 | 2^-23.972237 | -151.97 |
  | II | 2^-136.84 | 2^-15.974472 | -136.84 |

  The criterion is met at both budgets. B_treeown over those values adds at most 2^-188.

The notes are also not consistent with each other on this point. Term (b) counts every pre-sampled chain as a target
(m N_beta), while term (d) excludes every pre-sampled tree, and the same usefulness argument would apply to both.
*Fix:* write argument (a) in QROM 9.7 and E2E 5.6, keep (b) as a cross-check, and say why the counting differs between
term (b) and term (d) (or note that (a) applied to chains would also bring term (b) back to m).

### 3. gap: the masked set in Theorem RC depends on the future

E2E 5.5 (ii) masks the inputs "for every index that is never created ... from setup on". Whether an index is ever
created depends on later owner choices, which depend on the adversary's later actions. Lemma H (H1) needs S_k to be a
function of the registers at call k. *Fix:* mask the indices **not created by time t**, as AC's D4 does. A created index
leaves the set at its creation. Spoof concerns the pairs still uncreated at the end, which were masked throughout. The
bound does not change.

### 4. gap: the recovery claim does not say which coins a restore freezes

RC6 forbids F3 for every pre-restore address. The delayed path lasts L epochs from birth, so a pre-restore coin is
frozen for good once e_R - e_0 >= L, and that includes payments that arrive late. The windows, at 10 minutes a block:

| Lambda | L | P = 6 | P = 12 | P = 36 | P = 144 |
|---|---|---|---|---|---|
| 1 | 1,023 | 42.6 days | 85 days | 256 days | 2.8 years |
| 4 | 255 | 10.6 days | 21 days | 64 days | 255 days |

So a restore more than six weeks after creating a P = 6 address recovers none of its coins. This is not a safety
issue. The notes say "a pre-restore address whose epochs are exhausted is frozen" (RC6) but give no figures, and the
headline "root-only backup ... restores spending" does not carry the condition. *Fix:* put the table in 5.4, 5.8,
section 7 and the header. Restrict the recovery claim to addresses still inside their window at e_R. Add a sweep
policy (move coins to a fresh address before the window ends), or specify the stateless recovery leaf.

### 5. unclear: the restore needs setup data that the backup does not hold

The scan is "a deterministic function of the root, the setup caps, the birth space and the chain". The 32-word backup
holds R only (2.2), and the birth space starts at a per-wallet E_w (2.3). Hints are ignored when the birth falls
outside the space, but nothing is said about a hint that names a label above the cap. Theorem RC's union is over
N_A N_beta scanned pairs, so the scanned set must not exceed the setup space. *Fix:* make E_w a protocol constant (for
example the D40 activation epoch) and the label caps fixed constants, or encode them in the backup. Ignore hints above
the cap.

### 6. unclear: the order RC3 uses to recompute W9 is not defined

RC3 recomputes the accepted candidate "in the creation order". W9 rejects a salt that repeats an earlier salt of the
wallet. If "earlier" means addresses created earlier in time, a restore cannot reproduce that order. *Fix:* state that,
in design B, W9's duplicate check runs at setup over all labels below the cap, in index order. A mismatch only costs
liveness, with probability about (labels)^2 2^-129.

### 7. unclear: Spoof is defined on the final chain only

The scan binds programs from whatever chain it reads, and that chain may later be reorganised. *Fix:* define Spoof over
every program in any chain view a scan reads. N_X already counts these programs, so the bound is unchanged.

### 8. ok, with two nits: the Theorem F repairs (priority 2)

Checked, all six repairs:

- **Coupling (E_aux):** the law equals E_ideal's on Good_P, because each point carries its own tweak.
- **W10-F3:** stops the reviewer's 3/(2N) policy. H7 recomputes 3/32 at N = 16.
- **Consistent programming at x_o:** correct.
- **The S' domain:** correct. Owner points are outside D, x_o is withdrawn first, and honest calls are counted in Q.
- **Extraction A (no zero-length walk):** correct. The checksum is at most 1,200 = 0x4B0, so the leading digit is at
  most 4 and chain 80 walks at least 11 steps (H4).
- **Terminal verification:** the reduction holds. In the real experiment, verification is a deterministic function of
  the witness, the intent and H. Forge is decided at the end of the run, which matches BAD (iii) of `PROOF-E2.md` 2.4,
  also decided on C_inf. A forgery on an intent the owner signs later is therefore excluded in both definitions,
  consistently.

The worst verification is 1,230 chain steps. The convexity argument for B_F(Q + V)/Q is correct. B_F(Q + V_F) is
2^-59.456893394 at Q = 2^128, and 2^-185 (I) / 2^-169 (II) at Q = 1.

- *Nit 1:* the verifier also evaluates I = SH(SE2/intent, T, 64), so V_F = 1,237. No digit moves (H4).
- *Nit 2:* 4.5 should state that checksum digits are taken most significant first (as RFC 8391 does), since step 5.4
  relies on it.

### 9. ok: Lemma W (priority 3)

Step 5 through the coupled query x' is correct. One wording point: "given (e, R, u, Z), (G, D', rho) is independent of
(e, R)" should read "(G, D', rho) is conditionally independent of (e, R) given (u, Z)". That is what the step uses, and
it holds: G is uniform for every fixed S(e, R), and D' is uniform given everything.

The withdrawal of the v2 and max forms is right. H7 recomputes:

- the max-form toy: 31/256, 23/128 > 1/8, and the sum form 63/256 holds;
- the v2 counterexample: real 2^-289.00, against 2^-314.53 for the withdrawn form (with Pr_ideal = 2^-320 inside; the
  concurrent check prints 2^-315.00 without it), and 2^-284.00 for the restated v2.

### 10. ok: RC7 and section 5.7

On 1,435,880 cases (H5), e_R = floor((h_R + W)/P) + 2 is above every pre-restore record and release epoch under W1'
and NV(W). With + 1 instead of + 2 there are 269,174 violations, so + 2 is the smallest value that works. I checked
section 5.7's ten items one by one and found no hole, beyond findings 3 and 4 (and liveness, which the notes already
mark open).

### 11. ok, with one unclear point: Fork redefinition and body availability (priority 5)

The proof of Fact F2 was checked by hand, and so was the claim that revision 11's Fork is inside revision 10's. The
argument: if the two views agree below h, revision 10's first published body there is valid, so it is also revision
11's.

*Unclear:* E2E 6.4 still says "redefined with published bodies", without "valid", and does not name AV, CB or Fact F2.
*Fix:* align it with `PROOF-E2.md` 2.2 as of revision 11.

### 12. unclear: stale cross-references between the notes

- E2E 5.6 and section 7 say that QROM section 9 is not updated for birth-indexed tables. QROM revision 9, 9.7, now
  contains the item-by-item re-count.
- E2E 5.6's message to the main-note author has already been answered in `PROOF-E2.md` section 3 (the three cases).
- `PROOF-E2.md` section 12's DESC row still reads only "not discharged". It should point to Theorem RC: proved in
  draft, unchecked, conditional on A_dev and NV(W), with findings 2 to 7 open.

*Fix:* update the wording.

### 13. ok: figures

H1 reproduces Theorem 1-Q' as printed: -24.529242 (I) / -16.530315 (II). It reproduces Lemma BB's re-count:
-24.527598 / -16.530308. Composed with Lemma W and Theorem F at Q + V_F:

| | Budget I | Budget II |
|---|---|---|
| At Q = 2^128 | 2^-23.972237 | 2^-15.974472 |
| Crossover | 2^139.9861 | 2^135.9872 |
| Max log2(B/Q) | -151.972 | -137.000 |

Spoof (H3) is 2^-222.54 / 2^-214.54 at Q = 1 and 2^-30.000 / 2^-22.000 at Q = 2^128, with max log2(S/Q) -158 / -150.
Spoof outside the square root gives 2^-23.947031 / 2^-15.947898. All per-query criteria are met, given the accounting of
finding 2.

## Status after this check

| Claim | Status |
|---|---|
| Theorem RC | proved in draft; checked once by an AI agent; no break; findings 3, 5 and 7 to fix |
| Lemma BB | proved in draft, with a justification gap (finding 2); the claim survives by (a) or (b) |
| Theorem F (revision 5) | proved in draft; checked once by an AI agent; nits only |
| Lemma W v1 | proved in draft; v2 and max forms withdrawn correctly |
| Recovery liveness | open: not quantified (finding 4); Theorem 2 after a restore not shown |
| Assumptions | A_dev, NV(W), A_ent, Fork, AV and CB |
| 128 bits end to end | not established |
