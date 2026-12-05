# Independent check of PROOF-E2.md revision 5 and PROOF-E2-QROM.md revision 3

Status: written by an AI agent acting as a hostile checker, 2026-12-05. **No human has reviewed `PROOF-E2.md`,
`PROOF-E2-QROM.md` or this check.** I read `REVIEW-R7.md` (the work order), `REVIEW-R6.md`, `PROOF-E2-CHECK3.md`,
then `PROOF-E2.md` revision 5 and `PROOF-E2-QROM.md` revision 3, and reran every `proof_e2_*.py`. My own checks are
in `proof_e2_check4.py` (output `proof_e2_check4.out`, 22 of 22 pass). It shares no code with the authors' scripts.

**Count: 0 errors, 3 gaps, 2 unclear, 13 ok (18 findings).**

- **No break found.** I tried the reviewer's kinds of counterexample against the new Good-event lemma (QROM Lemma L
  and L') and against the stopped classical experiment G_det. None worked:
  - collisions between chosen and unchosen candidates;
  - an owner record created after a non-owner query on the same point;
  - repeated owner calls and salt aliasing;
  - a group record disclosed in two stages;
  - withdrawal at the same time as opening.
- **Every round-7 item is addressed.**
  - Items 1, 2, 3, 9 and 10 are fixed in `PROOF-E2-QROM.md`, and items 4, 5 and 6 in `PROOF-E2.md`.
  - Items 7 and 8 are fixed in substance, but each still rests on a premise the notes do not establish (findings 13
    and 14).
- **Headline numbers reproduced independently.** I used 60-digit decimal arithmetic. All six D40, n_v = 40 rows of
  the reviewer's table match to 4 decimals. So do the costs, which I rebuilt by serialising the transactions byte by
  byte.
- **What is still not established.** The 128-bit verdict for D40 at n_v = 40 holds only for the theorem's own terms,
  and only if two proofs that nobody has checked are right. End to end it is not established, as both notes say.

## Reruns

| Script | Result |
|---|---|
| `proof_e2_r5.py` | 21 of 21; byte-identical to `proof_e2_r5.out` |
| `proof_e2_qrom3.py` | 26 of 26; byte-identical to `proof_e2_qrom3.out` |
| `proof_e2_sim.py` | 32 of 32; byte-identical to `proof_e2_sim.out` |
| `proof_e2_r4.py`, `proof_e2_r3.py`, `proof_e2_qrom.py`, `proof_e2_check3.py`, `proof_e2_check.py`, `proof_e2_bounds.py` | all pass; each byte-identical to its saved output |
| `proof_e2_lemmas.py` | 11 of 11 (no saved output) |
| `proof_e2_check4.py` (this check) | 22 of 22 |

`proof_e2_check4.py` contains these checks:

- **K1.** Theorems 1-Q and 1-Q', recomputed from the formulas as printed (60-digit decimals):
  - every crossover, the bound at Q = 2^128, and the per-query criterion;
  - the not-met rows (n_v = 32, b = 256);
  - robustness when the constant 216 is replaced by 2^60.
- **K2.** The maximum of B(Q)/Q lies at an endpoint.
- **K3.** eps_cl; the salt term under W9, in its exact form; J; Pr[not Good']; p_Good <= (N-Z+1)/N, exact for every
  N < 40.
- **K4.** The costs, from serialised transactions.
- **K5.** An exhaustive classical toy of G_det in the reviewer's style (3,145,728 runs, 12 adaptive strategies).
- **K6.** An exhaustive quantum toy of Lemma L that X1 to X3 do not cover.
- **K7.** Theorem 2 timing, recomputed from validity sets (22.8 million cases).

## Review items: is each one really fixed?

| Round-7 item | Verdict | Findings |
|---|---|---|
| 1 SP Lemma L | fixed (proof unchecked except here) | 1 |
| 2 AC Lemma L' | fixed; J and the constants reproduced | 2 |
| 3 counter range | fixed | 3 |
| 4 classical Fact G, stopping | fixed; small definitional holes | 8, 9, 11 |
| 5 repetition and aliasing | fixed | 10 |
| 6 liveness L5 | fixed | 12 |
| 7 broadcast tip | fixed as a hypothesis; the hypothesis is not observable by the wallet | 13 |
| 8 salt distribution | fixed by W9; one premise unstated; QROM not synced | 14 |
| 9 S1' with w <= t | fixed | 4 |
| 10 headline and criterion | fixed; reproduced | 7, 16 |
| Lemma D, constant 216 | fixed / cited correctly | 5, 6 |

## Findings

### 1. QROM Lemma L (SP), conditional exchangeability on Good. Severity: **ok**

**Why the proof works.** The proof rests on fact 2. On Good, a point of the top, chain or key oracle is the owner
point of at most one coordinate. So whether a call is answered by an owner value depends on exposed values only. The
record slot read, (x, s_tau(x)), also depends only on x and on exposed keys. The merged tables W_pt and W_c are
uniform for every fixed table v. The published commitment is the slot (X_o, r(X_o)): that slot is unread until
s = r, and on Good r(X_o) depends only on the owner's choices.

The lazy run draws coordinates without replacement in an order fixed by the transcript, so it yields the uniform
injective table. Corollary P's step p_Good / (N-Z+1) <= 1/N is right: K3 checks it exactly for N < 40, and in
general it follows by keeping the last factor of the product.

**Break attempts, none successful.** K6 tests a case that X1 to X3 do not:
- two addresses share a salt; A has two g positions and B one;
- A's position 1 and B's position 1 share a tweak (the item-1 pattern);
- A's and B's epoch-1 keys share one (sigma, e) slot;
- a two-member group record across A and B is disclosed in two stages, A first;
- a second owner record shares A's key, and the group record is made twice.

Over all 40,320 injective assignments in every phase, no group leaks. Off Good, the same toy leaks: 2 and 6 distinct
views in the two groups tested. After partial disclosure, the Good-projected mass of every point is at most
matchable / N (largest ratio 315/32768).

I also tried a non-owner query at a future owner record before the record is created. The mask depends on key
containment, not on whether the record exists. So the answer is W(X, s) both before and after creation, and nothing
about the key is visible.

**Fix:** none.

### 2. QROM Lemma L' (AC), every candidate output in the table. Severity: **ok**

Good' makes r(X_a) depend on the owner's choices alone, which removes the reviewer's mechanism (fact 3 on Good').
J <= N_A 2^24 L + N_A K gives these bounds on Pr[not Good']:

| | n_v = 40 | n_v = 32 |
|---|---|---|
| budget I | 2^-189 | 2^-125 |
| budget II | 2^-173 | 2^-109 |

K3 reproduces all four. Corollary P' is consistent with the merged-table argument:
- key point: m(1 + L/N)/N with two chains, m L/N with one;
- record input: 64 m L / N;
- candidate leaf: N_A/N^2 with two chains, N_A/N with one, using the two-coordinate projection.

The AC one-chain row is set by the leaf mass N_A 2^-n. K1 confirms this: at 2^128 the bound is 2^-16.5303 with one
chain against 2^-16.9998 with two (budget II).

**Fix:** none.

### 3. Counter range (item 3). Severity: **ok**

The range is r_max = 64 m (SP) and 64 m L = 130,944 (AC) on every branch outside B_salt, with W sampled for every
s < r_max. On Good, r <= 64.

**Fix:** none.

### 4. Lemma S' with w <= t (item 9), and the use of Zhandry's bounds. Severity: **ok**

The distinguisher defines u only at points that are opened and not withdrawn. With withdrawal processed first at
w = t, a point withdrawn at its opening never touches b. In 9.4 (d), c*_alpha is withdrawn at creation, which is
also when the rest of C_alpha opens, so this is exactly the case needed.

The cited theorems are used within their hypotheses:
- Zhandry 2012 Thm 7.2 is applied to a Bernoulli function with T(x) fixed before F(x) is used, and D fixed by rho.
- In (b), (c) and (d), F = H on D is independent of rho after conditioning on Good, because Good depends on V only.
- In (e) the collision bound is used as a query bound on an inefficient simulator, which is how it is stated.
- Lemma H's H1 to H3 hold, because S(tau) is a function of classical records.

**Fix:** none.

### 5. Lemma D (AC), collision-aware. Severity: **ok**

D1 to D5 are the reviewer's conditions, and the lemma is claimed only on Good'. D5 keeps branch inputs and other leaf
versions out of every C_alpha.

The root input Branch40(l_alpha, B_alpha) can be treated as fixed at setup in Lemma D's run, because l_alpha is drawn
there. An adversary that queries it early learns nothing secret. Tree-value collisions are left to (f), with
N_T'^2 2^-(b+1).

**Fix:** none.

### 6. The constant 216. Severity: **ok (cited)**

The note checks pi^2 (2q)^3 / 3 < 27 q^3 and says it does not re-derive the step from 27 to 216. That is the honest
status, and I did not re-derive it either. It is not load-bearing: replacing 216 by 2^60 moves no D40 crossover by
even 10^-5 (K1).

**Fix:** none; keep "cited".

### 7. Headline quantum figures and the per-query criterion (item 10). Severity: **ok**

K1 reproduces every reviewer row to 4 decimals, as crossover / bound at Q = 2^128:

| Row | Budget I | Budget II |
|---|---|---|
| SP | 140.4993 / -24.9986 | 136.5000 / -17.0000 |
| AC, two chains | 140.4980 / -24.9959 | 136.4999 / -16.9998 |
| AC, one chain | 140.2646 / -24.5292 | 136.2652 / -16.5303 |

The maximum of log2(B(Q)/Q) over 1 <= Q <= 2^128 is -152.5 to -153.0 at budget I (reached at Q = 2^128), and -137.0
at budget II (reached at Q = 1, set by the salt constant). Every n_v = 32 row and every b = 256 row fails.

The notes find the endpoint maximum on a grid, but it holds exactly. B(Q)/Q is built from polynomials in Q with
nonnegative coefficients by square roots, sums, products, squaring and division by Q, so it is log-convex in log Q,
and a log-convex function takes its maximum on an interval at an endpoint. K2 confirms convexity numerically on every
row.

**Fix (optional):** state this argument in QROM section 6 instead of relying on the grid.

### 8. Classical item 4: G_det, the overlap rule and Fact D. Severity: **ok**

The construction answers the reviewer:
- earlier calls are answered honestly;
- an overlap is charged when the owner point comes into existence;
- the run stops at the first flag;
- the overlap on record points is contained in B_pre.

The coupling proof covers every case I could build. K5 enumerates 262,144 assignments of (gA, gB, KA, KB, c) and two
H tables, under 12 adaptive strategies, among them:
- the reviewer's X_z before and after creation;
- a query at the field equal to the published c;
- using a key-point answer as a key guess;
- a bit-adaptive rule.

The toy contains:
- a key point that comes into existence after creation (overlap);
- a record point formed later;
- two addresses sharing one key slot (aliasing exactly when gA = gB);
- an existing unexposed key point of B (current B_hit);
- repeated owner evaluations;
- a release.

Results:
- Real and G_det differ on no unflagged run.
- In G_det the pre-release view is a function of (H, c) alone, and the full view a function of (H, c, gA, KA), on
  every branch, flagged runs included.
- The real experiment does leak in 12,288 groups, but no two distinct real views occur on unflagged runs.

Limitation: at N = 4, B_coll needs four distinct values, so only 26,112 runs are unflagged. The unflagged checks
cover those runs only.

**Fix:** none for the main argument; see findings 9 and 11.

### 9. G_det: tie rule, when the flag is raised, and the B_rec bound. Severity: **unclear**

Three small holes in a definition that claims to cover every branch:

- **(a) Tie rule.** Section 4.1 gives no tie rule when a point is the point of two existing labels. The real
  experiment's "V(l) if x is the point of an existing label l" and G_det's non-owner rule both leave it open. Such
  branches lie inside B_coll, but Fact D is stated "on every branch", so G_det must be defined there.
  - Fix: adopt the QROM's fixed public order of label names in both experiments.
- **(b) When B_pre is raised.** B_pre's "key not yet fixed" part has no stated raising time.
  - Fix: say it is raised when the key is fixed, which is what the coupling needs.
- **(c) The B_rec bound.** 4.2 says every bound holds "without conditioning on the absence of another event". On a
  B_coll branch, one field can equal two equal owner keys, so |T(X)| <= 64 m N_e, not 64 N_e.
  - Fix: bound Pr_det[B_rec and not Flag], which is all the stopping inequality uses, and say so.

No figure changes.

### 10. Classical item 5: repetition and aliasing. Severity: **ok**

Owner values are indexed by labels and memoised. Aliasing implies B_coll in every case listed:
- for records, d != d' with the same string forces equal keys of two addresses;
- a coin belongs to one address, so the outpoint cannot alias.

K5 finds no change of value on a repeated owner evaluation on any unflagged run.

**Fix:** none.

### 11. 4.2 items 3 and 4 treat the choice of e_0 differently. Severity: **gap**

The two items rest on different assumptions:

- **Item 3** (key points of addresses created later) refuses to assume that e_0 is chosen without reading hidden
  chain values. It takes a union over the L possible indices, which gives the single-chain term m L q_k 2^-n.
- **Item 4** (B_pre for keys of later addresses) gives "one key for epoch e' (i = e' - e_0)" per address, and so
  m 2^-n per field. That needs exactly the assumption item 3 declines.

Fact D already assumes that the owner's choices read no hidden bits, so item 4 is sound and item 3's factor L is
unnecessary. If the authors want to avoid the assumption, item 4 needs the same union: 64 m L q_c 2^-n. At n_v = 32
and q = 2^128 that is about 2^-111, which would move the classical n_v = 32 row from -120.9 to about -111 (at
n_v = 40 it stays below 2^-175).

**Fix:** state the wallet assumption once (e_0, creation times and records depend only on the view and the wallet's
coins) and use it in both items, dropping L from item 3. Otherwise add L to item 4 and recompute the n_v = 32 row.

### 12. Classical item 6: L5a / L5b and the group union. Severity: **ok**

The alternative conclusion now drops only L5b. The nLockTime case fails L5a, as it should (K7: no valid height in the
window). The group bound is a single eps_cl + Adv_fb, from the per-address form.

L5a folds "fee competitive" into validity while L2 speaks only of validity; this is harmless.

**Fix (optional):** name the fee premise inside L2 too.

### 13. Classical item 7: the inclusion-chain deadline cannot be observed by the wallet. Severity: **gap**

The arithmetic is right. K7 recomputes truth from validity sets over 22.8 million (P, M, C, t_rel, h_b) cases:
- the new deadline is wrong in none;
- the signer-tip deadline is wrong in many;
- the lag form never claims a failing case;
- the stale-tip example behaves as stated.

The problem is the premise. h(tau) is the height of the last block of C_inf created by tau. That count includes
blocks an attacker mines privately and publishes later. So the wallet cannot measure h_b, and W2's advice to "check
the network's height" does not establish L3. Delta is also unproved, as the note says.

**Fix:** keep L3 as a hypothesis, but say it is not observable. Or replace it with an observable condition, for
example h_view + W + C <= (e + 2) P - 1, with h_view the broadcaster's best visible height and W a stated bound on
withheld blocks of the final chain. Then the theorem reads "proved under an unverified network assumption".

### 14. Classical item 8: W9 is sound, with one unstated premise; the QROM is not synced. Severity: **gap**

Under W9 an accepted salt is uniform on the values not already used by the wallet, and the bound
C(N_A, 3) (2^-128 (1 + 2^-63))^2 <= N_A^3 2^-257 holds (K3: 2^-162.6 and 2^-138.6).

The unstated premise: 4.2 item 1 says salts of different wallets are "functions of disjoint sets of oracle points".
That holds only if root inputs differ across wallets.

The QROM is out of sync in two places. Theorem 1-Q still says "owner following Pi (W0 to W7)". Its B_salt term is
justified by "accepted salts are uniform", with the policy left to the main note.

**Fix:**
- In PROOF-E2.md, add one line: equal root inputs across wallets imply either an owner-owner tree collision deeper
  in the subtree (inside B_tree) or equal post-quantum leaf data, which is a seed coincidence outside the theorem
  (W6).
- In PROOF-E2-QROM.md, change "W0 to W7" to "W0 to W9" in sections 0 and 9, and cite W9 for B_salt (sections 2 and
  10).

### 15. Cross-references and statuses between the two files. Severity: **unclear**

Several references no longer match:

| Where | What is wrong |
|---|---|
| PROOF-E2.md 4.1 (line 722) and 14.2 row 4 | Cite `PROOF-E2-QROM.md` section 8 for "classical runs are discarded after B_pre". Revision 3 of the QROM deleted that sentence, and its section 8 now says it does not use G', Fact G or B_pre. |
| PROOF-E2-QROM.md lines 11 and 877 | Use PROOF-E2.md "revision 4". |
| PROOF-E2.md sections 0, 5, 5.5, 12 and 14.2 | Say the QROM repair is "being written in parallel". It now exists, proved in draft and unchecked. |
| PROOF-E2-QROM.md section 0, row "with the tree term, b = 256" | Prints 2^108.50 / 2^104.50 in the n_v = 32 column. Under AC with one chain its own X7 gives 2^108.27 / 2^104.27. |
| PROOF-E2-QROM.md 5.2 (c) | Uses V for both the owner-value table and the signer's view V(tau_g). |

**Fix:** sync the files after this check:
- PROOF-E2.md: "Theorem 1-Q / 1-Q': written in `PROOF-E2-QROM.md` revision 3, proved in draft, checked once by an AI
  agent (this file), not by a human".
- Point to revision 5.
- Give the b = 256 row per model.
- Rename the signer's view in the QROM, for example to View(tau).

### 16. Costs and the headline caption. Severity: **ok**

Serialised transactions give these figures:

| Item | Figure |
|---|---|
| P2TR | weight 616, 154.00 vB |
| D40 single chain | witness 93 B, weight 707, 176.75 vB |
| D40 single chain with registration | 190.82 vB (+23.9 %) |
| D40 single chain, rounded | 191.07 vB (+24.1 %) |
| Format O single chain | 126 B, 183.07 vB |
| D40 two chains | 133 B, 200.82 vB |

The caption follows the reviewer's wording.

**Fix:** none.

### 17. The reviewer's simplification (whole-B salt and an explicit index). Severity: **ok**

It is recorded as a sketch in the QROM and a conjecture in the main note. Those statuses do not match each other, but
both say "not proved". The claim that it improves no headline is right: the one-chain loss is the leaf mass N_A 2^-n.

**Fix:** use one status word in both files.

### 18. The 128-bit verdict. Severity: **ok**

- **D40 at n_v = 40.** "Met for this theorem's terms" is right as arithmetic. As a security statement it is
  conditional on two proofs that only this AI check has read: PROOF-E2-QROM.md revision 3, and the classical
  rewrite.
- **Not met.** n_v = 32 and b = 256 are not met.
- **End to end.** Not established:
  - Adv_fb^Q under Leaf40 is unspecified;
  - Fork is unbounded;
  - format D is not a deployed witness version;
  - the seed term excluded by W6, about 2^112 at 2^32 wallets, would on its own fail the target.

**Fix:** none; keep the reviewer's public status line.

## Credit

- **The round-7 external reviewer:** all counterexamples answered here (items 1, 2 and 4), the Good-event route, the
  bound on J, the conditions D1 to D5, the per-query criterion and the suggested simplification.
- **Methods:** Bellare and Rogaway (2006) for the fundamental lemma; Zhandry (CRYPTO 2012; QIC 2015) for the bounds
  cited.
- **This check's own work:** the toys and the arithmetic. They are evidence on small instances, not proofs.
