# Independent check of PROOF-E2.md revision 3 and PROOF-E2-QROM.md revision 1

Status: written by an AI agent acting as a hostile checker, 2026-12-05. **No human has reviewed PROOF-E2.md,
PROOF-E2-QROM.md or this check.** I read `REVIEW-R6.md` (the work order), then `PROOF-E2.md` revision 3 in full,
`PROOF-E2-QROM.md` in full, `PROOF-E2-CHECK.md`, and every `proof_e2_*.py`, and reran them. My own checks are in
`proof_e2_check3.py` (output `proof_e2_check3.out`, 12 of 12 pass).

**Count: 1 error, 2 gaps, 6 unclear, 8 ok (17 findings).**

- **Error (finding 2).** The record hash accepts up to 255 member fields per input, not 64. Every per-call bound
  that says "at most 64 fields" is false as written, in both the classical and the quantum proof. The fix is a
  one-line domain restriction, and no verdict changes.
- **Gaps.**
  - Finding 3: the quantum theorem is proved only under A1, where every address is fixed before the adversary's
    first call. A wallet that keeps creating addresses is covered only by the sketch in section 9.
  - Finding 4: `PROOF-E2.md` still says the quantum theorem is withdrawn, while `PROOF-E2-QROM.md` says it is
    proved.
- **No break found in the quantum repair.** I tried the reviewer's kind of counterexample on Lemma L and found
  nothing: inputs with several keys, adaptive disclosure, owner calls, and programming before owner calls.
- **Every review item is addressed.** Items 1 and 3 to 13 are fixed in `PROOF-E2.md`, and item 2 is fixed in
  `PROOF-E2-QROM.md` under A1.

## Reruns

| Script | Result |
|---|---|
| `python3 -I proof_e2_r3.py` | all checks pass; output byte-identical to `proof_e2_r3.out` |
| `python3 -I proof_e2_qrom.py` | 13 of 13; output byte-identical to `proof_e2_qrom.out` |
| `python3 -I proof_e2_sim.py` | 28 of 28 |
| `python3 -I proof_e2_lemmas.py` | 11 of 11 |
| `python3 -I proof_e2_bounds.py` | output byte-identical to `proof_e2_bounds.out` |
| `python3 -I proof_e2_check.py` | 5 of 5, byte-identical to `proof_e2_check.out` |
| `python3 -I proof_e2_check3.py` (this check) | 12 of 12 |

`proof_e2_check3.py` contains these checks:

- **C1.** The cost table, rebuilt by serialising a 1-input, 2-output transaction byte by byte (BIP-141 weight).
  The authors use a "41 + w/4" shortcut; this check does not.
- **C2.** Every quantum crossover, recomputed in closed form and with the full bound, and the classical table of
  `PROOF-E2.md` 4.3.
- **C3.** The effect of the 255-field record inputs (finding 2).
- **C4.** A larger toy for Lemma L than the authors' T2:
  - inputs with up to three owner keys and two keys sharing a slot (m = 2);
  - two published owner commitments that share keys;
  - all 24 orders in which keys can be exposed.
- **C5.** Key points with two hidden parts (f and g), exposed one part at a time.
- **C6.** The case counts of Theorem 2, recomputed against an adversary simulated block by block.
- **C7.** Small arithmetic (K, and the single-chain saving).

## Review items: is each one really fixed?

| Review item | Verdict | Where checked |
|---|---|---|
| 1 BIP-360 witness | fixed; cost table reproduced from serialisation | finding 1, C1 |
| 2 Claim Q2.1 | fixed in `PROOF-E2-QROM.md` under A1; not synced into `PROOF-E2.md` | findings 3, 4, 15, 16 |
| 3 late release | fixed | finding 11, C6 |
| 4 marginal classical bounds | fixed (one experiment G') | finding 12, C2 |
| 5 owner-owner intents | fixed | finding 12 |
| 6 tree generation collisions | fixed classically; quantum version under A1 only | findings 3, 12 |
| 7 group common prefix | fixed in substance; wording of L4 inconsistent | finding 7 |
| 8 conflicting spends | fixed | finding 13 |
| 9 tree width | fixed in the analysis | finding 14 |
| 10 to 13 corrections | fixed | finding 13 |

## Findings

### 1. Format O, format D and the cost table (`PROOF-E2.md` 1.5, 1.5.4, 8). Severity: **ok**

- **Format O matches BIP-360 as written.** The witness is [A, S, control] with the literal committed script S,
  and V5-O checks the chain values against the anchors inside S. `proof_e2_r3.py` 1 runs real hashes:
  - revision 2's witness fails the root check;
  - [A, S, control] passes it;
  - a wrong chain value passes the root check but fails V5-O.
- **The theorem's tree step uses S correctly.** Theorem 1 step 1 (and QROM 5.3 step 1) obtains S = S_alpha from
  the tree walk, which is exactly the anchor premise Lemma K(c) needs.
- **Costs.** C1 rebuilds every row of the review's table from serialised weights, independently of the authors'
  shortcut. For example: P2TR weight 616 (154.00 vB), format O with two chains weight 756 (189.00 vB, plus a 14.07 vB
  registration allowance: 203.07 vB), D40 with two chains weight 747 (186.75 + 14.07 = 200.82 vB).
- **What remains open, and is stated as open:**
  - BIP-360's rule for unknown leaf versions;
  - the 0xC6 and 0xC7 placeholders;
  - format D's new witness version;
  - the post-quantum leaves under Leaf40.

### 2. The record hash has up to 255 member fields per input, not 64 (`PROOF-E2.md` 4.2 items 4 and 6; `PROOF-E2-QROM.md` section 2, Corollary P, 5.2(c)). Severity: **error**

- **What is wrong.** The commitment is `SH("SE2/rec", byte(n) || members || I, 40)` with byte(n) a full byte.
  Only V7 limits n to 64, and V7 constrains validators, not oracle inputs. An adversary's Hc call can therefore
  hold up to 255 member fields.
- **Where the proofs assume 64.**
  - QROM, section 2: the hidden set S(tau) contains every Hc input with an owner key still hidden, with no limit
    on n.
  - QROM, Corollary P: "at most 64 member fields". This is false for such inputs; one call can have mass up to
    255 m 2^-n.
  - Classical, B_pre (4.2 item 4): "At most 64 fields". False in the same way.
  - Classical, B_rec (item 6), and QROM's D_c in (c): |T(X)| <= 64 N_e. False in the same way.
- **Impact.**
  - With 255 in place of 64 (C3), at n_v = 32 the hiding term alone crosses one at 2^122.50 instead of 2^123.50,
    and E2's own terms at 2^122.38 instead of 2^123.27.
  - At n_v = 40 nothing visible changes: E2's own terms stay at 2^145.57, set by the record term.
  - No verdict changes.
- **Exact fix (preferred).** Define member fields only for well-formed inputs, of exact length
  1 + n (n_v + 16 + 3 + 36) + 64 with 1 <= n <= 64. Every other Hc input is answered by H and is outside S, D_c,
  B_pre and B_rec.
  - Validators never evaluate such inputs (V7), and no owner record is one of them, so the case analyses are
    unchanged.
  - Lemma L is unaffected: H on those inputs does not depend on V, and no owner commitment sits there.
  - Add one sentence to each place listed above.
- **Alternative fix.** Replace 64 by 255 in eps_S, B_pre, B_rec and lambda, and regenerate the figures.

### 3. Assumption A1 (static population) carries the whole quantum theorem (`PROOF-E2-QROM.md` sections 0, 2, 6, 9). Severity: **gap**

- **What A1 is.** Every address (t_alpha, B, e_0, pcode) is fixed before the adversary's first call.
- **What uses it.** Lemma A (programming before any call), the tree search (d), and B_treeown as a setup event.
- **Why a real wallet violates it.** e_0 must lie within L epochs of use: 43 days at P = 6, Lambda = 1, and
  1,023 days at P = 144. A wallet that keeps creating addresses therefore does not satisfy A1, and its case is
  the sketch of section 9 (status: sketch).
- **Where the status is not stated with it.** The header of `PROOF-E2-QROM.md` states A1, but its status table
  rows "128 bits ... met" do not. The author summary does state it.
- **Exact fix.**
  - Put "under A1" in every "proved" or "met" row of the QROM status table, in section 6, and in any summary.
  - Note that a deterministic wallet fixes t_alpha and B from the seed anyway, so only e_0 and pcode are adaptive.
    The extension then needs:
    - masked candidate key points (sigma, e, f_i, g_{q(i,0)}) for every e, the extra mass m L 2^-2n named in
      section 9;
    - masked candidate leaf inputs;
    - Lemma S' with tree targets drawn at setup and opened at creation.
  - Write those steps (section 9's "Not written") before any deployment claim.

### 4. The two documents disagree on the quantum status (`PROOF-E2.md` sections 0, 5, 5.3, 5.5, 7, 9, 11, 12, 14). Severity: **gap**

- **The conflict.**
  - `PROOF-E2.md` revision 3 says: "Theorem 1-Q ... withdrawn pending repair", "No post-quantum security level is
    claimed", "the figures 2^123.3 and 2^145.57 ... are withdrawn", "We have not written that construction out"
    (5.3), and D40 "conjecture ... open: quantum proof" (12).
  - `PROOF-E2-QROM.md` says: Theorem 1-Q proved under A1, with the same 2^123.27 and 2^145.57, and the one-call
    construction written out.
  - A reader cannot tell which is current. The author's report also says `PROOF-E2-QROM.md` "does not exist in
    the folder yet". It now does.
- **Exact fix.** Update `PROOF-E2.md`:
  - Sections 0 and 5 header, and section 12 row "Theorem 1-Q": "proved under A1 in `PROOF-E2-QROM.md` (AI-written;
    checked only by `PROOF-E2-CHECK3.md`); adaptive address creation: sketch".
  - 5.3 "Factor": the one-call construction is in `PROOF-E2-QROM.md` section 4.
  - 5.5, 9, 12 (D40 row) and 14 (row 2): from "not established" to "met for Theorem 1-Q's terms under A1 at
    2^140.5 / 2^136.5; end to end not established (A1, Adv_fb under Leaf40, seed)".
  - 11: list `proof_e2_qrom.py`.
  - Keep the withdrawn revision-2 argument and Claim Q2.1 marked false, as they are.

### 5. QROM section 3, "The reviewer's counterexample, against the masked run": one sentence is wrong. Severity: **unclear**

- **The sentence.** "Before a is exposed, the call at (a, y, t) is answered W((a, y, t), 0) for every y; for y != b
  this entry is H((a, y, t)) itself, since r = 1".
- **Why it is wrong.** With r = 1 and s = 0 < r the answer is W((a, y, t), 0), not H. H((a, y, t)) is read for the
  first time after a's exposure, as the next sentence correctly says ("a value no earlier call has read").
- **The code is right.** `entry_new` returns ("W", x, 0) here.
- **Exact fix.** Delete "for y != b this entry is H((a, y, t)) itself, since r = 1"; write "for every y this is an
  independent table value".

### 6. Intent-collision event (e) and its constant (`PROOF-E2-QROM.md` 5.2(e), 9). Severity: **unclear**

- **The event is not defined for superposition calls.** (e) reads "two distinct templates evaluated under HI
  have equal intents". For superposition calls "evaluated" has no meaning, and the reduction must output a
  concrete pair.
- **The case analysis needs less.** Case A1 only needs a collision between the owner's stored template and a
  validator's classical template.
- **The constant is untraced.** 216 is cited as "the review's" with no theorem number. I could not trace it in
  this check. It does not bind: any constant up to 2^20 keeps this term's crossover above 2^164.
- **Exact fix.**
  - Define (e) over classically evaluated templates (owner, validators, relays). Zhandry's bound then applies to
    the G-run as a (Q + N_I)-query collision finder that outputs that pair.
  - Cite the theorem and the form of the constant, or use a constant traced to a published statement.

### 7. Theorem 2 L4, and the scope of Fork in Theorem 1 (`PROOF-E2.md` section 6, L4; section 4). Severity: **unclear**

- **What is wrong.** L4 reads: "no Fork for any release in the experiment ..., in particular for the group
  release and for every earlier release at a member address", then "CP(M_k) at every release at member k implies
  it". That implication covers member addresses only, not "any release in the experiment".
- **What Theorem 1 actually needs.** Theorem 1 is stated with the global Fork, but its proof uses only releases at
  the spent coin's address: rho_2 in case A2, rho_g in case B2.
- **Exact fix.**
  - State Theorem 1 per coin: Pr[BAD for coins of alpha and not Fork_alpha], with Fork_alpha the union over
    releases at alpha.
  - State L4 as "no Fork_alpha for every member address alpha". The CP sentence is then correct.

### 8. Theorem 2 proof: where the record lands (`PROOF-E2.md` section 6, proof). Severity: **unclear**

- **What is wrong.** The proof says "By L1 and L2 the carrier ... is in C_inf at a height h_r in (t_0, t_0 + C]".
  L2 only gives a height <= t + C.
- **Why the conclusion still stands.** L3 puts the record in V(t_rel) at a height of epoch e. L4, applied to the
  group release, makes C_inf agree with V(t_rel) at every height <= (e + 1) P - 1.
- **Exact fix.** Derive the record's location from L3 and L4, and present L1 and L2 for the carrier only as the
  way to make L3 achievable. Or state L2 as inclusion "at a height in (t, t + C]".

### 9. What "128 bits met" means (`PROOF-E2-QROM.md` section 6). Severity: **unclear**

- **The convention.** Section 6 defines "met" as: the bound stays below one for Q < 2^128, and every constant is
  <= 2^-128. For these bounds, which are quadratic in Q, this is equivalent to success / Q <= 2^-128. The file
  does not say so.
- **How it reads.** "Met" can be read as "negligible at 2^128 calls". At Q = 2^128 the D40 bound is 2^-25 at
  budget I and 2^-17 at budget II (C2, and the file's own output B). E2's own terms alone are 2^-35.1.
- **Exact fix.** State the convention (bound / Q <= 2^-128 for every Q), and print Pr at Q = 2^128 beside each
  "met" in sections 0 and 6.

### 10. Small inconsistencies. Severity: **unclear**

- **(a) K is off by one.** `proof_e2_r3.py` section 4 uses K = 2L + Lambda L + 2 = 3071 and prints that formula.
  The note (0, 4.2) and QROM use + 3 = 3072 (C7). No visible effect. Fix the script and rerun.
- **(b) Single-chain saving.** `PROOF-E2.md` 12, single-chain row: "n_v / 2 bytes of A and of S in format O
  (20 vB at n_v = 40)". It is n_v bytes of A and n_v bytes of S, n_v / 2 vB in total (C7). 1.3 says it correctly.
- **(c) A name clash.** "A1" names case A1 in `PROOF-E2.md` 4.3 and QROM 5.3, and the static-population
  assumption in QROM. Rename the assumption, for example "SP".
- **(d) A stale row.** `PROOF-E2.md` 13, row 6, "+4 vB per input" is the D32 figure. Section 13's last paragraph
  marks row 6 as superseded, but the row itself should point to 1.5.4 (+8 vB in format O).

### 11. Review item 3: Theorem 2 with the release deadline (`PROOF-E2.md` section 6, W2). Severity: **ok**

- **The proof.** L3 (t_rel + C <= (e + 2) P - 1) gives (t_rel, t_rel + C] inside the valid interval
  [(e + 1) P + M, (e + 2) P - 1], so L2 applies.
- **The counts.** C6 recounts with an explicit adversary that omits the spend block by block: 80,946 cases, the
  deadline is exact, and revision 2's statement fails in 33,403. These match `proof_e2_r3.py` 5.
- **Sim S10.** It uses the real validator and confirms the late-release counterexample.
- **Limits of the checks.** They restate V4, W2 and L2 as arithmetic, as the authors say themselves.

### 12. Review items 4, 5, 6: the classical Theorem 1 (`PROOF-E2.md` 4.1 to 4.3). Severity: **ok** (subject to finding 2)

- **Fact G.** I checked it, including after a B_hit. A non-owner call that hits an unexposed owner point is
  answered from the separate table. A later change in its answer is visible only once that point is exposed, so
  no hidden value leaks.
- **The multi-key leak cannot happen classically.** Only the owner inputs X_o are masked. Non-owner record inputs
  that contain hidden keys get lazily sampled true-table values, which do not change when a key is exposed.
  Replaying the reviewer's attack in G' therefore sees no change at partial exposure.
- **The review's item-4 example.** It is correctly paid once, by the first B_hit.
- **The new terms.** Owner-owner intent pairs (B_I), owner tree pairs and discarded candidates (B_tree) are
  present.
- **Population budgets.** They are consistent. Every value of the 4.3 table is reproduced term by term (C2).

### 13. Review items 7, 8, 10, 11, 12, 13. Severity: **ok** (item 7 wording: finding 7)

- **Item 8.** L5 and the alternative conclusion without it are correct. Its "authorised" branch rests on Theorem 1
  with no Fork at the member addresses.
- **Item 10.** The key-separation wording is now accurate (address and epoch, not coin).
- **Item 11.** W8 states the forward dependency and the ladder's effect on the txid.
- **Item 12.** The freeze-only limits and the eclipse wording are corrected in 2.2, 6 and 7.
- **Item 13.** The carrier accounting reproduces `vault_fix_costs.py`: 10.5 + 352 + 43 + 1.5 = 407 vB, so
  14.07 vB per record at batch 100 and 417 vB for a record carried alone.

### 14. Review item 9: tree width and format D40 (`PROOF-E2.md` 5.5; QROM 6). Severity: **ok**

- **Crossovers.** (b - log2 N_T - 3) / 2 is reproduced at 256, 296, 320 and 384 bits. 40 bytes holds up to
  N_T = 2^61, and 48 bytes cannot be encoded.
- **N_T' is the right count.** A second preimage of any owner node, inner nodes under B included, can be opened
  with an unknown leaf version that is anyone-can-spend after the root check. This is the review's "direct"
  search. So every owner node is a target, not only the roots.
- **Status is honest.** Format O is marked "not reachable", and D40 is not established end to end.

### 15. QROM Lemmas A, H (averaged) and L, and Corollary P. Severity: **ok** (Corollary P: finding 2)

- **Lemma A.** Exact under A1. Given pairwise distinct owner values, the owner points are distinct, and both
  experiments are uniform among the functions with those values at those points. Programming precedes every call.
- **Lemma H, averaged.** The Minkowski step is correct. H1 to H3 hold: S_k is read from V and the exposure record,
  and R and W are sampled at setup in every hybrid.
- **Lemma L, the replacement for Claim Q2.1.** The proof is correct.
  - **What a call reads.** A call reads the record table at position (x, s_tau(x)). s_tau counts exposed keys
    only, so the positions read depend on exposed values and not on hidden ones.
  - **The commitments.** Each owner commitment sits at position (X_o, r(X_o)), which no call reads before X_o is
    fully exposed.
  - **The other oracles.** For the top, chain and key oracles, the answer changes only at owner points that have
    just been exposed. Their outputs are themselves exposed, because f only moves forward, g only moves backward,
    and a key point is exposed exactly when its key is.
- **Attacks tried, none breaks it:**
  - **(i) Multi-key inputs.** Inputs with up to three owner keys, two keys sharing a slot, two published owner
    commitments sharing keys, all 24 exposure orders, and an adversary that reads every point in every phase
    (C4). The view's law depends only on the exposed keys in 0 of 2,136 groups. The revision-2 mask leaks in 816
    of them.
  - **(ii) Key points with two hidden parts.** Exposing f first changes no answer; exposing g as well changes
    one answer, at an exposed point (C5).
  - **(iii) Owner calls and validator calls.** Owner calls always use H*. Validators read c only after full
    exposure.
  - **(iv) Programming before owner calls.** Excluded by A1 (finding 3).

### 16. QROM Lemma S' and its use for (b), (c), (d); citations. Severity: **ok**

- **The reduction to Zhandry's Bernoulli bound is exact.** Every value has probability 2^-l given T(x), and
  b = 0 never marks a point. The bound 8 lambda q^2 is information-theoretic, so an inefficient distinguisher that
  samples rho itself is within its hypotheses.
- **The one-call construction is correct.** It computes y ^= u_0, applies a Hadamard, turns XOR by b d into the
  phase (-1)^(b (k . d)) by phase kickback, then undoes the Hadamard. T4 checks it exhaustively.
- **The hypotheses hold.**
  - (b): D is the non-owner chain points, fixed by V, with targets from V.
  - (c): openings at the exposure of the last key; owner inputs withdrawn at creation, where W1 makes every key
    hidden; T(X) fixed by V(tau_g) before opening.
  - (d): the tree, under A1.
- **Withdrawals.** Replacing F(X_o) by an independent c is exact, because F(X_o) is unread before withdrawal.
- **Citations.** BBBV, Unruh, Zhandry 2012 and Cleve et al. are used within their hypotheses. The collision
  constant is covered in finding 6.

### 17. Numbers. Severity: **ok**

- **Quantum.** C2 reproduces every crossover in closed form and with the full bound: 2^123.265, 2^145.575,
  2^140.50 / 2^136.50 (D40), 2^108.50 / 2^104.50 (b = 256), and 2^-35.15 and 2^-17.00 at Q = 2^128.
- **Classical.** The 4.3 table matches to 0.1.
- **The QROM file's own checks.** `proof_e2_qrom.out` B matches these. T1 to T3 are exact over all tables.

## What to change, in order

1. Finding 2: restrict record-hash member fields to well-formed inputs with n <= 64, in both proofs.
2. Finding 4: bring `PROOF-E2.md` in line with `PROOF-E2-QROM.md`.
3. Finding 3: write "under A1" on every quantum claim; then write the adaptive-creation steps of section 9.
4. Findings 5 to 10: wording and small fixes.

No step of either proof was found false beyond finding 2. Nothing here has been reviewed by a human.
