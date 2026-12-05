# Sealed epochs (E2): Theorem 1-Q (quantum random oracle model), repaired

Status: revision 2 of this file (2026-12-05), written by an AI agent. Revision 1 replaced section 5 of
`PROOF-E2-r2.md` (Theorem 1-Q, Claim Q2.1, steps Q1 and Q3), which the external review summarised in `REVIEW-R6.md`
had refuted (blocking item 2). Revision 1 was then checked by a second AI agent (`PROOF-E2-CHECK3.md`: 1 error,
2 gaps, 6 unclear points, no break of the quantum argument); revision 2 answers that check (list in section 13).
**No human cryptographer has reviewed this file or the check.** Revision 2's new parts (the record-hash domain of
section 2, Theorem 1-Q' in section 9) have not been checked by anyone. The file uses `PROOF-E2.md` (revision 4) for
the specification (section 1), the ledger and the event Fork (2.2), the bad event BAD (2.4), Lemmas K(a), T, C and
Ret, and Lemmas H and S with the review's hypotheses H1 to H3 and S1 to S5 (5.2, 5.3).

Two population models (section 2). **SP (static population):** every address is fixed before the adversary's first
call. **AC (adaptive creation):** the salt-bearing part of every address (t_alpha, B_alpha, Lambda_alpha) is fixed at
setup, as a deterministic wallet does, and e_0, P and the tier are chosen when the address is created, at any time.
A wallet that creates addresses as it goes is in AC, not in SP. (Revision 1 called SP "A1"; renamed, because A1 is
also a case name in the proofs.)

| Claim | Status |
|---|---|
| Claim Q2.1 of revision 2 | **withdrawn** (false, reviewer's counterexample; reproduced exactly in check T1) |
| Lemma A: the auxiliary experiment, coupled to the real one until B_coll (SP) | proved |
| Lemma H in averaged form (revision 3's Lemma H plus one Minkowski step) | proved |
| Lemma L: deferred sampling in the masked run (the replacement for Claim Q2.1) | proved; toy-checked exhaustively (T2, T3; `proof_e2_check3.py` C4, C5) |
| Corollary P: per-call hidden-set mass <= eps_S, unconditionally | proved, for well-formed record-hash inputs (revision 2; revision 1 wrongly assumed every input has at most 64 member fields) |
| Lemma S': staged marked search with segments and withdrawals | proved from Zhandry's bound (cited, not re-derived) |
| Hypotheses of Lemma S' for the chain, record and tree searches | proved (tree: under SP in section 5, under AC in section 9) |
| **Theorem 1-Q** (section 0) | **proved under SP**; checked by `PROOF-E2-CHECK3.md`, no human review |
| **Theorem 1-Q'** (section 9) | **proved under AC** in revision 2; not checked by anyone yet; Lambda chosen at creation is not covered |
| 128 bits for E2's own terms, n_v = 40, two chains | **met** under SP (order one at 2^145.57) and under AC (2^145.53); Pr <= 2^-35.1 at Q = 2^128; constants <= 2^-137 |
| 128 bits for E2's own terms, n_v = 40, one chain | **met** under SP (2^145.57); under AC 2^142.78 (budget I), 2^138.98 (budget II) |
| 128 bits for E2's own terms, n_v = 32 | **not met**: 2^123.27 (SP), 2^118.49 (AC, two chains) |
| 128 bits including the tree term, format D40 (b = 320), n_v = 40 | **met for this theorem's terms**, SP and AC: 2^140.50 (budget I), 2^136.50 (budget II); Pr <= 2^-17.0 at Q = 2^128 (budget II); end to end **not established** (fallback leaves under a 40-byte tree unspecified, wallet seed excluded, Fork excluded) |
| 128 bits including the tree term, formats O and D32 (b = 256) | **not met**: 2^108.50 (budget I), 2^104.50 (budget II), SP and AC; inherited from the output type |

"Met" means (section 6): for every Q up to 2^128 the bound is at most Q 2^-128, and every term that does not shrink
with Q is at most 2^-128. It does not mean "negligible at 2^128 calls": at Q = 2^128 the D40 bound is 2^-17.

Check scripts (`python3 -I`, standard library): `proof_e2_qrom.py` (13 of 13; output `proof_e2_qrom.out`) and
`proof_e2_r4.py` (14 of 14; output `proof_e2_r4.out`), section 11.

## 0. Result

**Theorem 1-Q.** Status: proved under SP (revision 1; checked by `PROOF-E2-CHECK3.md`; revision 2 restricts the
record-hash domain, section 2). For every quantum adversary of `PROOF-E2.md` 2.3 and an owner following Pi (W0 to
W7), in format O, D32 or D40, either value profile and either chain variant, under assumption SP (section 2):

    Pr[BAD and not Fork] <= ( sqrt(eps_G) + 2 Q sqrt(eps_S) )^2 + Adv_fb^Q + Pr[B_salt] + Pr[B_coll] + Pr[B_treeown],

    eps_S = 64 m 2^-n,
    eps_G = 64 m Q 2^-n                       (a) a classical call inside the hidden set
          + 8 (Q + 1)^2 m 2^-n               (b) chain second preimage
          + 8 (Q + 1)^2 64 N_e 2^-320        (c) record search
          + 8 (Q + 1)^2 N_T' 2^-b            (d) tree search (inherited from the output type)
          + 216 (Q + N_I + 2)^3 2^-512       (e) intent collision (constant not traced, section 5.2)
    Pr[B_salt]    <= N_A^3 2^-257,     Pr[B_coll] <= (N_A K)^2 2^-(n+1),     Pr[B_treeown] <= N_T'^2 2^-(b+1),

with n = 8 n_v, m = 2 (addresses per salt outside B_salt), K = 2L + Lambda L + 3 <= 3,072, N_e <= 943,632 < 2^19.85,
b the tree width (256 in formats O and D32, 320 in D40), N_A the owner addresses, N_T' the owner tree-hash
evaluations (discarded candidates included), N_I the owner intents, and Q every oracle call made by anyone other
than the owner (the adversary's quantum calls, relays' and validators' classical calls, and one call per chain value
the adversary outputs, as in `PROOF-E2.md` 2.1). Adv_fb^Q is the forgery advantage of a Q-call quantum adversary
against the post-quantum leaves under B. Excluded, as in the classical theorem: Fork (it suffices to exclude
Fork_alpha, the releases at the spent coin's address, `PROOF-E2.md` 4), seeds below 256 bits (W6), trees with a
classical leaf (W7).

**Theorem 1-Q'.** Status: proved under AC in revision 2 (section 9; not checked by anyone yet). For the same
adversaries, owner, formats and variants, under assumption AC (section 2):

    Pr[BAD and not Fork] <= ( sqrt(eps_G') + 2 Q sqrt(eps_S') )^2 + Adv_fb^Q + Pr[B_salt] + Pr[B_coll],

    eps_S' = max( 64 m L 2^-n , N_A 2^-2n )   (two chains);    max( 64 m L 2^-n , N_A 2^-n )   (one chain),
    eps_G' = Q eps_S' + (b) + (c) + (d) + (e) + N_T'^2 2^-(b+1),

with (b) to (e) as above and L = 1,023. The owner tree-collision term moved inside eps_G' (it is bounded in the masked
run, not at setup). The factor L is the price of masking every candidate epoch key from setup (Corollary P',
section 9.3).

**Where it reaches order one** (`proof_e2_qrom.out` B for SP, `proof_e2_r4.out` R2 for AC):

| | n_v = 32 (n = 256) | n_v = 40 (n = 320) |
|---|---|---|
| hiding term 2 Q sqrt(eps_S) alone, SP | 2^123.50 | 2^155.50 |
| (b) chain second preimage alone | 2^126.00 | 2^158.00 |
| (c) records alone | 2^145.58 | 2^145.58 |
| (e) intent collisions alone | 2^168.08 | 2^168.08 |
| **E2's own terms together, SP** | **2^123.27** | **2^145.57** |
| E2's own terms, AC, two chains | 2^118.49 | 2^145.53 |
| E2's own terms, AC, one chain, budget I / II | 2^110.94 / 2^107.00 | 2^142.78 / 2^138.98 |
| same as SP row, naive two-call simulation in Lemma S' | 2^123.06 | 2^144.58 |
| with the tree term, b = 256, budget I / II (SP and AC) | 2^108.50 / 2^104.50 | 2^108.50 / 2^104.50 |
| with the tree term, b = 320, budget I / II, SP and AC two chains | 2^123.27 / 2^123.27 (SP) | **2^140.50 / 2^136.50** |
| E2's own terms at Q = 2^128, SP / AC two chains | above 1 | 2^-35.1 / 2^-35.1 |
| with the tree term, b = 320, at Q = 2^128, budget I / II | above 1 | 2^-25.0 / 2^-17.0 |
| E2's own terms at Q = 2^64, constants included, budget I / II | 2^-118.5 / 2^-118.5 | 2^-160.7 / 2^-137.0 |

Budgets are those of `PROOF-E2.md` 4.3: budget I is N_A = 2^32, N_T' = 2^36, N_I = 2^40; budget II is N_A = 2^40,
N_T' = 2^44, N_I = 2^44. The constants are B_salt 2^-161 (I) and 2^-137 (II), B_coll at most 2^-153.8, and
B_treeown 2^-185 / 2^-169 (b = 256) or 2^-249 / 2^-233 (b = 320). At budget II and Q = 2^64 the salt constant
(2^-137) dominates every query-dependent term at n_v = 40, as the review noted; it is included in the table.

The SP numbers equal revision 2's figures (2^123.27 and 2^145.57) because the shape of the bound is the same. Two
changes do not move them: the blind-guess term is now 64 m Q 2^-n instead of 2 m Q 2^-n, and the intent constant is
the explicit 216 instead of an untracked C_Z. The difference is that the inequality is now proved: revision 2 rested
on Claim Q2.1, which is false. If the record-hash domain were not restricted (finding 2 of `PROOF-E2-CHECK3.md`,
up to 255 member fields per input), the n_v = 32 figure would be 2^122.38 and the n_v = 40 figure would not move
(`proof_e2_r4.out` R1).

## 1. What was wrong, and the route chosen

### 1.1 The counterexample (`REVIEW-R6.md` item 2; `PROOF-E2.md` 5.1)

Revision 2 compared the real run with a "G-run" that answers every record-hash input (Hc input) with an independent
function R while one of its member fields holds a still-hidden owner key, and with the true oracle H afterwards.
Take two hidden owner keys a and b, and non-owner two-member inputs (x, y, t) with x in a's member field and y in
b's. Before a is exposed, (x, y, t) gets R if x = a or y = b. After a is exposed and while b is still hidden, it gets
R only if y = b. An adversary that queries every (x, y, t) before and every (a, y, t) after sees the answer at
(a, y, t) stay the same exactly for y = b (R both times) and change for every other y (R, then H). So b is
identified while still hidden, and the next call can contain it: that call's hidden-set mass is about one, not
64 m 2^-n. The attack costs about 2^(2n+1) calls, so it is not an efficient attack on E2; it refutes Claim Q2.1, the
proof that used it, and the blind-output step Q3(a) that relied on it.

The root cause is a mask that is **joint** over all the owner keys in one input: whether an input's answer changes
when a is exposed depends on whether it also contains the hidden b.

### 1.2 Three routes, weighed

- **(a) A different simulator, masking per key. Chosen.** Each Hc input carries a counter: the number of owner
  keys in it that are already exposed. The masked oracle answers with a fresh value per counter value, and with H
  once every owner key in the input is exposed (section 3). Exposing a moves **every** input that contains a to a
  fresh answer, whether or not the input also contains b, so which answers change is a function of a alone. Lemma L
  proves that the masked run never depends on hidden values at all, before or after any event, so the per-call bound
  holds unconditionally. It uses only Lemma H (accepted by the review under H1 to H3), Zhandry's marked-search and
  collision bounds, and a deferred-sampling argument.
- **(b) A compressed-oracle argument** (Zhandry 2019; Chung, Fehr, Huang and Liao 2021). Not chosen. The owner's
  chain values and keys are oracle outputs that are programmed and later disclosed, and a database-based progress
  measure meets the same multi-key question when one field of a stored input is exposed. We did not complete it,
  and route (a) needs no new tool.
- **(c) A design change: one owner key per record-hash input.** Not needed. Two variants:
  - Per-member commitments on chain, one 40-byte commitment per member: the simple single-key mask of revision 2
    would then be sound. Cost: +40 (n - 1) bytes per n-member group record at witness weight, +10 (n - 1) vB; none
    for single-coin records.
  - Per-member digests inside one commitment, c = Hcomb(d_1 .. d_n) with d_k = Hmem(kappa_k, sigma_k, e_k, op_k, I):
    this does **not** remove the problem. The combining input then holds several hidden digests, and the same
    joint-masking question returns there.
  Route (a) works for the specified one-commitment record at zero on-chain cost.

## 2. Model, scope and the assumptions SP and AC

Oracles, counts and the convention on output chain values are those of `PROOF-E2.md` 2.1, with quantum calls: the
adversary queries any oracle in superposition (the oracles are domain-separated parts of one oracle); blocks,
records, witnesses and releases are classical; validators' and relays' calls are classical, written as unitaries
that copy their inputs into environment registers (deferred measurement). The owner's own evaluations are classical
and are not counted in Q. Ledger, Fork, BAD and tx_o(I, j) are as in `PROOF-E2.md` 2.2, 2.4 and 1.4 (revision 4).

**Well-formed record-hash inputs (revision 2, check-3 finding 2).** The record commitment is
`SH("SE2/rec", byte(n) || members || I, 40)` and byte(n) can say up to 255, while V7 limits groups to 64 members. An Hc
input x is **well-formed** if its length is exactly 1 + n (n_v + 16 + 3 + 36) + 64 bytes with n = its first byte and
1 <= n <= 64; it then has n **member fields** (kappa', sigma', e', op') and an intent. These 64 lengths are distinct
(`proof_e2_r4.out` R1), so well-formedness is a function of x alone. Every other Hc input has **no member fields**.
Validators evaluate only well-formed inputs (V7) and every owner record input is well-formed, so the case analysis
never meets the others; the masked oracle answers them with H (section 3), they are never in the hidden set, and they
are outside the record search (c). Revision 1 said "at most 64 member fields" of every input, which was false.

**Owner objects and exposure.** For each owner address alpha: t_alpha, the chain values f_0 .. f_L and g_0 .. g_N,
and the keys kappa_{alpha,i} (i < L). As in `PROOF-E2.md` 4.1, at time tau an object is **exposed** if it is F = f_L
or G = g_0 (public), a chain value computable at tau (Lemma K(a)), or the key of a pair (alpha, i) computable at
tau; otherwise it is **hidden**. t_alpha is never exposed. Exposure grows only at releases, which are classical
events. **Owner points:** the top inputs (t_alpha || sigma) under the two Hs oracles, the chain points
(f_i, sigma, i) under Step_f and (g_q, sigma, q) under Step_g, and the key points
(sigma || le24(e_0 + i) || f_i || g_{q(i,0)}) under Hk. A chain point is **unexposed** while its input value is
hidden, a key point while its key is hidden, and a top point always. An **owner key field** of a well-formed Hc input
is a member field (kappa', sigma', e') equal to (kappa_{alpha,e}, sigma_alpha, e) for some owner key, which is then
**in** the input. The **hidden set** S(tau) is the set of unexposed owner points together with every well-formed Hc
input, owner or not, that contains an owner key hidden at tau.

**Assumption SP (static population; "A1" in revision 1).** Before the adversary's first call, the owner fixes every
address: t_alpha, the subtree B_alpha (hence sigma_alpha), e_0 and pcode, and so every leaf script and every owner
tree node. The adversary may be given every public part (programs, F, G, B) at time 0; giving it more cannot lower
its success. Records, intents, outpoints and release times stay adaptive. SP is used for the tree search (d) and to
program the owner's values before any call (Lemma A). Sections 3 to 5 assume SP.

**Assumption AC (adaptive creation), used in section 9.** Before the adversary's first call, the owner fixes, for
each of its N_A address indices, t_alpha, B_alpha (hence sigma_alpha) and Lambda_alpha. At a later classical time of
its choice, the **creation** of alpha, it chooses e_0 and the rest of pcode (P and the tier) and publishes the
program. A deterministic wallet fixes t_alpha and B_alpha from its seed anyway; Lambda must be a wallet policy fixed
per index (choosing Lambda at creation is not covered). The owner's creation times and choices depend on the
transcript and its own coins, never on the bits of hidden values. Records of alpha come after its creation. The
adversary is given every B_alpha at time 0, and F_alpha, G_alpha from alpha's creation (in reality F and G appear at
the first spend; giving them earlier cannot lower its success).

**Assumption on secrets** (as `PROOF-E2.md` 3): the t_alpha are independent uniform n-bit strings; the wallet seed's
own guessing advantage is excluded (W6).

**Setup events** (decided before the first call, under SP): B_salt (three owner addresses share a salt, at most
N_A^3 2^-257, `PROOF-E2.md` 4.2 item 1) and B_treeown (two distinct owner tree-hash inputs with equal outputs, at
most N_T'^2 2^-(b+1), item 7's owner-owner part; under SP every owner tree evaluation happens at setup, so this is a
plain birthday bound). The proof halts the experiment at setup if B_salt occurs; outside it, a tweak (sigma, pos) or
(sigma, e) names at most m = 2 addresses. Under AC, B_salt is still a setup event (the salts come from B), and
B_treeown is bounded inside the masked run (section 9).

## 3. The auxiliary experiment and the masked run

### Lemma A (unconditioned coupling). Status: proved.

**Aux.** At setup, sample a table V of owner values, every entry independent and uniform: t_alpha, f_0 .. f_L,
g_0 .. g_N, every key. Sample H uniform. Let H* be H reprogrammed at the owner points: the top points to f_0 and g_N,
(f_i, sigma, i) to f_{i+1}, (g_q, sigma, q) to g_{q-1}, and the key points to the keys. The record, intent and tree
oracles are not reprogrammed. Everyone (owner, adversary, validators) then uses H*. Let B_coll be the event that two
entries of V are equal (at most (N_A K)^2 2^-(n+1), K values per address).

**Claim.** The real experiment and Aux have the same joint law on the event "not B_coll". Hence, for every event X,
Pr_real[X] <= Pr_Aux[X and not B_coll] + Pr[B_coll].

*Proof.* Fix the setup data of SP. In the real experiment the owner's values are outputs of the uniform oracle at
the owner points, computed along the chains from t_alpha. If the entries of a candidate table v are pairwise
distinct, then so are the owner points it determines: points of one oracle and one tweak differ in a value field,
and points of different tweaks or oracles differ in the tweak or the domain. Then
Pr_real[owner values = v] = 2^-(n |v|) = Pr_Aux[V = v]. Conditioned on that, the real oracle is uniform among the
functions taking the values v at those points, and so is H*. B_coll has the same probability in both experiments,
because its complement does. Under SP, all of this is fixed before the first call, so no adversarial call, classical
or quantum, precedes the programming. That is the review's requirement for step Q1. QED.

### The masked run (G-run)

Fix independent uniform tables R (one value per owner point) and W(x, s) (one value per well-formed Hc input x and
each s in {0, ..., 64}), sampled at setup, independent of V and H. For a well-formed Hc input x, let r(x) be the
number of distinct owner keys in x and s_tau(x) the number of them exposed at tau; for any other Hc input,
r(x) = s_tau(x) = 0. The masked oracle at time tau is:

- **top, chain and key oracles:** R(x) at an owner point unexposed at tau; H*(x) everywhere else, which is the
  owner's value at an exposed owner point and H(x) at a non-owner point;
- **record oracle Hc:** W(x, s_tau(x)) if s_tau(x) < r(x); H(x) if s_tau(x) = r(x), which includes every input
  with no owner key and every input that is not well-formed;
- **intent and tree oracles:** H.

The **G-run** is Aux with every non-owner call answered by the masked oracle at the time of the call. The owner's own
evaluations still use H*; in particular each owner commitment is c = H(X_o).

Outside S(tau) the masked oracle equals H*: an input outside S(tau) is either not an owner point, an exposed owner
point, or an Hc input whose owner keys are all exposed (s = r). This is the hypothesis of Lemma H (checked on toys
in T2).

**Why a counter, not a single mask.** Exposing a key a raises s(x) by one at every input x that contains a, so
every such x gets a fresh value, and no other x changes. The pattern of changes is a function of a alone: it does
not depend on whether x also contains a hidden b. Revision 2's single mask changed exactly the inputs whose last
hidden key was a, and that set depends on b.

### Lemma H (adaptive hybrid, averaged form). Status: proved.

Let omega be all the classical randomness of Aux and the masked run: setup data, V, H, R, W and the owner's coins.
The adversary's coins and measurements are purified, so for each fixed omega both runs are pure states. Apply
`PROOF-E2.md` 5.2 with S_k = S(t_k) and G_k = the masked oracle at t_k:

- **H1.** S_k is a function of V, the setup data and the exposure record, which are computational-basis registers
  that no call writes.
- **H2.** Pi_k depends only on call k's input register and those registers.
- **H3.** The release steps and the masked oracle's controlled circuits are the same in every hybrid. R and W are
  sampled at setup in every hybrid.

So for each omega, |sqrt(p_H(omega)) - sqrt(p_G(omega))| <= 2 sum_k ||Pi_k phi_k(omega)||. Taking the L2 norm over
omega and using Minkowski's inequality:

    sqrt(Pr_Aux[E]) <= sqrt(Pr_G[E]) + 2 sum_k sqrt( mu_k ),     mu_k = E_omega ||Pi_k phi_k(omega)||^2,

and mu_k is the probability that measuring call k's input in the G-run gives an element of S(t_k). QED.
(T3 checks this inequality exactly, for every basis event, in a toy with superposition calls.)

### Lemma L (deferred sampling in the masked run). Status: proved.

*Statement.* In the G-run, for every call k: given the classical transcript up to call k (the chain, every release
and exposed value, every published commitment, every classical answer), the owner values hidden at t_k are
independent, uniform, and independent of the joint state of every register outside the owner's secret registers.
In density-matrix form: the state is sum_tau p(tau) |tau><tau| (x) U_hid(tau) (x) rho_tau, where tau is the classical
transcript, U_hid(tau) is the uniform distribution on the values hidden under tau, and rho_tau does not depend on
the hidden values.

*Proof.* We rewrite the G-run as a process driven by randomness that does not involve V, then defer each value's
sampling to its exposure.

1. **Tables free of V.** Let W_pt(x) = R(x) at owner points and H(x) at other points of the top, chain and key
   oracles, and W_c(x, s) = W(x, s) for s < r(x) and H(x) for s = r(x) (unused entries s > r(x) are extra fresh
   values). For every fixed V these tables are uniform and independent, because H and R, W are independent and
   uniform. So (W_pt, W_c) is independent of V.
2. **The masked oracle in these terms.** At time tau, the top, chain and key oracles answer W_pt(x), except at
   exposed owner points, which answer the owner's value there: the next chain value or the key. Each of these is
   itself exposed, since f is upward closed, g is downward closed, and a key is exposed exactly when its key point is.
   Hc answers W_c(x, s_tau(x)), and s_tau(x) counts exposed keys only. Intent and tree answers come from H, which is
   independent of V. So every answer is a function of the tables and of the exposed values alone.
3. **The only other use of hidden values.** The owner publishes each commitment c = H(X_o) = W_c(X_o, r(X_o)) at the
   moment it creates the record. At that moment X_o depends on hidden keys: rule W1 makes every key of a new record
   hidden, by Lemma K(a). The entry (X_o, r(X_o)) is read by no call before every key of X_o is exposed, because a
   call reads it only when s = r. So c is uniform and independent of everything earlier. In the deferred process, c
   is drawn fresh at creation and written into the entry (X_o, r(X_o)) when the last key of X_o is exposed. That
   entry was unread, so its law and the joint law are unchanged. Two identical owner inputs get one value, since the
   owner caches. The owner's other choices (members, intents, release times) depend on the chain, the stored
   commitments and the wallet's schedule, never on the bits of hidden values. Validators use the masked oracle.
4. **Deferred decisions.** After steps 1 to 3, no step before an object's exposure reads that object's value, and V
   is independent of the tables. So each owner value can be sampled at the moment it is exposed (a release), and
   values never exposed at the end. This **lazy run** has the same joint law as the G-run, including the quantum
   state at every call. In the lazy run, the values hidden at t_k have not been drawn when call k is made. QED.

The statement is unconditional: it holds after any earlier call, including calls that hit the hidden set. This is
what Claim Q2.1 lacked.

### Corollary P (per-call mass). Status: proved.

For every call k, mu_k <= eps_S = 64 m 2^-n.

*Proof.* By Lemma L, mu_k = sum_x p_k(x) Pr[x in S(t_k) | tau], where p_k is the law of call k's input given the
transcript tau, and the probability is over the hidden values only. For each fixed x:

- **Top point** (t' || sigma): equal to an owner top point of the at most m addresses with salt sigma; t_alpha is
  hidden and uniform, so at most m 2^-n.
- **Chain point** (y, sigma, pos): y must equal a hidden owner value at that tweak, at most m 2^-n.
- **Key point** (sigma, e, f, g): x must equal an unexposed owner key point at (sigma, e), and that point has a
  hidden component, so at most m 2^-n.
- **Hc input**: if x is well-formed, at most 64 member fields, each matching one of at most m hidden keys at its
  (sigma, e), so at most 64 m 2^-n. If x is not well-formed it has no member fields and is never in S (section 2).

Inputs of other oracles are never in S. QED. (Revision 1 applied "at most 64 fields" to every Hc input, which is
false: byte(n) allows 255. Counting 255 instead would give 2^122.38 at n_v = 32; the domain restriction keeps 64.)

With Lemma H: sqrt(Pr_Aux[E]) <= sqrt(Pr_G[E]) + 2 Q sqrt(eps_S). If Hc calls are counted apart (Q_c of them), the
hiding term is 2 sqrt(m 2^-n) (Q - Q_c + 8 Q_c).

### The reviewer's counterexample, against the masked run

Run the review's adversary on the masked run. Before a is exposed, the call at (a, y, t) is answered W((a, y, t), 0)
for every y, an independent table value (revision 1 wrongly said "H((a, y, t)) itself for y != b"; the code was
right). After a is exposed, s rises to 1 at every (a, y, t), so the answer is a fresh value for every y. It is W((a, b, t), 1) when y = b (r = 2) and H((a, y, t))
otherwise (r = s = 1, a value no earlier call has read). Every column changes, each to a value independent of
everything seen, and an answer coincides with its earlier one with probability 2^-320 whatever y is. No column is
distinguished, so the next call contains b with probability at most m 2^-n per field, as Corollary P says. In
general: the set of inputs whose answer changes at a's exposure is {x : a is in x}, a function of a, and every new
answer is fresh (Lemma L).

Exact toy figures (T1, Fractions, every table enumerated; the bound is max_x Pr[x in S] = 1/K):

| K, output bits | revision 2's mask | this file's mask |
|---|---|---|
| 3, 1 bit | 7/12 = 0.583 | 1/3 |
| 3, 2 bits | 37/48 = 0.771 | 1/3 |
| 4, 2 bits | 175/256 = 0.684 | 1/4 |

T2 enumerates three keys (two in one slot, as with m = 2), a published owner commitment and four exposure phases.
For this file's mask the view's law depends only on the exposed keys in every phase and every assignment. For
revision 2's mask it depends on a hidden key in 20 groups of 69. T3 does the same with superposition calls and
adaptive unitaries, averaged exactly over every table: the state's dependence on the hidden key is 2.2e-16 here
against 2.9e-2 for revision 2's mask, whose per-call mass exceeds the a-priori bound (ratio 1.019).

## 4. Lemma S' (staged marked search, with segments and withdrawals). Status: proved from Zhandry's bound.

This is `PROOF-E2.md` 5.3 with two extensions that E2's record search needs: several "segments" of independent
answers before a point opens, and owner inputs that are **withdrawn** before they open.

*Setting.* A quantum experiment with Q oracle calls (some classical), randomness rho, and a uniform F: D -> {0,1}^l
independent of rho. Hypotheses:

- **S1'.** D is fixed by rho. Each x in D has an opening time t(x) and possibly a withdrawal time w(x) < t(x), both
  classical stopping times decided by rho and the transcript.
- **S2'.** No advice depends on F.
- **S3'.** Before t(x), and from w(x) on, every answer at x and every other use of x is computed from rho (any number
  of segment values). From t(x) on, if x is not withdrawn, calls at x are answered by F(x), and F(x) is used nowhere
  else.
- **S4'.** T(x) has |T(x)| <= lambda 2^l (an integer), is computed at t(x) from the transcript and rho, and never
  changes.
- **S5'.** The experiment is unitaries and computational-basis steps, runnable coherently from rho with oracle
  access to F at open points.

*Claim.* The probability that some classical call at an open, non-withdrawn x returns F(x) in T(x) is at most
8 (Q + 1)^2 lambda.

*Proof.* Reduce to distinguishing b: D -> {0,1} with independent Bernoulli(lambda) values from b = 0, which has
advantage at most 8 lambda q^2 with q calls (Zhandry 2012, the Bernoulli bound; in the form Hulsing, Rijneveld and
Song use, PKC 2016). The distinguisher samples rho and r1(x) uniform in [0, lambda 2^l), r2(x), r3(x). When x opens,
it sets u_1(x) = element r2(x) of T(x) if r1(x) < |T(x)|, else element r3(x) of the complement, and
u_0(x) = element r3(x) of the complement. It answers F_b(x) = u_{b(x)}(x). Every y has probability 2^-l given T(x),
for each x independently, and T(x) is fixed before F_b(x) is used (S4'). So, by induction over openings, the run
with F_b has the law of the run with F when b is Bernoulli(lambda). Unopened and withdrawn points never touch b
(S3'). With b = 0, u_0(x) is outside T(x), so the event never happens. The distinguisher outputs 1 when a classical
call at an open, non-withdrawn x has b(x) = 1, which every success implies. Its advantage is at least the success
probability.

**One call to b per call to F, so (Q + 1)^2 and not (2Q + 1)^2.** For a call in superposition:

1. Apply y ^= u_0(x).
2. Apply a Hadamard transform to the l-bit response register y. XOR by b(x) d(x), with d(x) = u_0(x) ^ u_1(x), then
   becomes the phase (-1)^(b(x) c), where c is the inner product of the transformed register k with d(x).
3. Produce that phase with one standard call to b on an ancilla prepared in |+> or |-> according to c (phase
   kickback), then return the ancilla to |0>.
4. Undo the Hadamard transform.

For unopened or withdrawn x, set d(x) = 0. A classical call measures x and makes one standard call, which also
reveals b(x). T4 verifies this on every basis input for every b (40 random tables, l = 2). The review noted that
such a construction exists; revision 3 left it unwritten. QED.

## 5. Proof of Theorem 1-Q

### 5.1 From the real run to the masked run

Split BAD into BAD_fb (a spend of an owner coin through a leaf under the owner's B without a valid owner signature)
and BAD_rest (the rest of BAD). In the real experiment, Pr[BAD_fb] <= Adv_fb^Q. The forger samples E2's values
itself; the fallback leaves' oracles are separate. Halt at setup on B_salt. By Lemma A,

    Pr_real[BAD_rest and not Fork] <= Pr[B_coll] + Pr[B_salt] + Pr[B_treeown] + Pr_Aux[E''],
    E'' = BAD_rest and not Fork and not B_coll and not B_treeown,

and E'' is decided by a final measurement of classical registers. By Lemma H and Corollary P,

    Pr_Aux[E''] <= ( sqrt(Pr_G[E'']) + 2 Q sqrt(eps_S) )^2.

It remains to show Pr_G[E''] <= eps_G.

### 5.2 Five events in the G-run, and their bounds

- **(a) A classical call inside the hidden set.** Some classical call (a validator's, a relay's, or the call that
  the convention attaches to each chain value the adversary outputs) has its input in S at its time. By Lemma L,
  each classical call's input is independent of the values hidden then, so by Corollary P,
  **Pr <= Q eps_S = 64 m Q 2^-n**. This replaces revision 2's blind-guess step Q3(a).
- **(b) Chain second preimage.** A classical call at a non-owner chain point x = (y, sigma, pos) returns an owner
  chain value at the next position for an address with salt sigma (f_{pos+1} for Step_f, g_{pos-1} for Step_g).
  Apply Lemma S' with D = every non-owner point of Step_f and Step_g, fixed by V under SP; F = H on D; rho = V, the
  setup, R, W and every other oracle; t(x) = 0; no withdrawals; T(x) = the at most m owner values at the next
  position, fixed from V. These hypotheses hold:
  - S3': non-owner points are never in S, so the masked oracle is H there.
  - S4': T(x) comes from V, which is independent of H on D.
  With lambda = m 2^-n: **Pr <= 8 (Q + 1)^2 m 2^-n**. This matches a real attack: after a release, a Grover search
  for another preimage of the released g at the next position opens the next, still open epoch (`PROOF-E2.md` 5.4).
- **(c) Record search.** A classical call at a non-owner well-formed Hc input X, every owner key of which is exposed,
  returns an element of T(X) (Lemma C of `PROOF-E2.md`; |T(X)| <= 64 N_e, since X has at most 64 member fields).
  Apply Lemma S' with:
  - D = every well-formed Hc input containing at least one owner key, fixed by V; F = H on D.
  - rho: V, W(x, s) for s < r(x), and everything else.
  - Opening time t(x): the exposure of the last owner key in x.
  - Withdrawal: each owner record input X_o, at the record's creation. That is before it opens, because W1 makes
    its keys hidden then. In the experiment the lemma is applied to, c is drawn from rho; by step 3 of Lemma L this
    has the G-run's law.

  The hypotheses hold:
  - S3': before t(x) the G-run answers W(x, s), part of rho; afterwards H(x) = F(x), used nowhere else.
  - S4': T(X) is the union over X's owner keys a of the commitments in V(tau_g(a)) at heights of a's epoch.
    tau_g(a) <= exposure of a <= t(X), so T(X) is fixed by then, from a transcript in which F(X) has not been used.
  With lambda = 64 N_e 2^-320: **Pr <= 8 (Q + 1)^2 64 N_e 2^-320**. This closes the review's point that Lemma S's
  hypotheses had not been shown for honest owner calls, the owner/non-owner split and adaptive disclosure: the
  first two are the withdrawals, and the third is the classical opening times with T fixed at opening.
- **(d) Tree search (under SP).** A classical call at a non-owner tree-hash input returns an owner tree node value.
  Apply Lemma S' with D = every tree-hash input except the owner's, fixed at setup by SP; F = H on D; t(x) = 0;
  T = the at most N_T' owner node values, computed at setup from H at the owner's own inputs, which are outside D.
  With lambda = N_T' 2^-b: **Pr <= 8 (Q + 1)^2 N_T' 2^-b**. This is the term every b-bit script-committed output has.
- **(e) Intent collision (revision 2: defined over classical evaluations).** Two distinct templates that are
  evaluated **classically** under HI (by the owner, a validator or a relay; these evaluations are recorded in
  classical registers) have equal intents. The adversary's superposition calls are not "evaluations" here; they enter
  only through the collision finder. The case analysis needs only this event (case A1 of 5.3: the owner's stored
  template against the validator's classical template). Reduction: the G-run, with HI as its only external oracle
  (everything else simulated), is a quantum algorithm making at most Q + N_I calls to HI (the owner's N_I classical
  evaluations count as calls, so owner-owner pairs are included, `REVIEW-R6.md` item 5); when the event happens it
  outputs the two recorded templates, a collision of HI. Zhandry's quantum collision bound (QIC 2015: a q-query
  algorithm finds a collision of a random function with N outputs with probability O((q + 1)^3 / N)) gives
  **Pr <= C_Z (Q + N_I + 2)^3 2^-512**. We use C_Z = 216, the explicit constant the review gave; we have **not**
  traced it to a numbered published statement (check-3 finding 6). Nothing depends on it: with any C_Z <= 2^60 this
  term reaches one above 2^150, beyond the record term's 2^145.6.

The sum is eps_G.

### 5.3 Case analysis in the G-run

Assume, in the G-run, BAD_rest, not Fork, not B_coll, not B_treeown, and none of (a) to (e). Take the BAD spend tx
in `C_inf` at height s, spending owner coin op at address alpha, in a block created at tau_b. Its validators make
classical calls at times tau_v > tau_b, and the adversary first output its witness at tau_w < tau_b.

1. **Tree.** Walk the validator's tree evaluations down from the program. At each node the output equals an owner
   node value. If the input differs from the owner's input at that node, it is either another owner input with that
   output (B_treeown) or a non-owner input returning an owner value (d). So the opening is the owner's own: a leaf
   under B (then the spend is BAD_fb, not BAD_rest) or the hash-path leaf with S_alpha and B_alpha. In format O, the
   literal S equals S_alpha. In formats D32 and D40, the reconstructed S' does. Either way the salt and the anchors
   F, G are alpha's (review item 4's premise for Lemma K(c)).
2. **Chains.** Let y be the validator's f-walk from the witness value at position i up to F. If y_i != f_i, let j*
   be the last position with y_{j*} != f_{j*}. The call at (y_{j*}, sigma, j*) returned f_{j*+1}. That point is:
   - a non-owner point: event (b);
   - an exposed owner point of another address with this salt: two equal owner values at one tweak, B_coll;
   - an unexposed owner point: a classical call in S, event (a).

   So the f value is f_i. The g-walk is the same, so the g value is g_{q(i,j)}.
3. **Exposure.** By the convention, the adversary called Step at (f_i, sigma, i) and (g_{q(i,j)}, sigma, q(i,j)) at
   tau_w. Outside (a) both points were exposed then, so (alpha, i, j) was computable at tau_w.
4. **Key.** The validator's Hk call is at alpha's key point, exposed, so it returns kappa_{alpha,e}. The record input
   X it computes (V7) contains (kappa_{alpha,e}, sigma_alpha, e, op) and I(tx). If some owner key in X is hidden at
   tau_v, the validator's Hc call is in S: event (a). Otherwise the answer R is H(X), or c if X is an owner input.
5. **Case A: X is an owner record input X_o** with intent I_o. Then I(tx) = I_o.
   - A1: (alpha, e) was released at a level >= j. Then (I_o, j) is authorised, and tx = tx_o(I_o, j) unless the
     validator's template differs from the owner's stored one with the same intent: event (e). Not BAD.
   - A2: otherwise. As in `PROOF-E2.md` 4.3 step 5, a release rho_2 of an epoch e_2 > e precedes tau_w. The spend's
     height satisfies floor(s / P) = e + 1 <= e_2, in a block created after tau_2, so Lemma T(ii) and F1 give
     Fork(rho_2).
6. **Case B: X is not an owner input.** Every owner key in X is exposed at tau_v, and X contains alpha's key, so
   X is in D_c, open and not withdrawn, and R = H(X). rho_g(alpha, e) exists by step 3 and Lemma K(a).
   - B1: `C_inf` and V(tau_g) agree at h_r. Then R is a commitment of V(tau_g) at a height of epoch e, so R is in
     T(X), and the validator's classical call is event (c).
   - B2: they differ at h_r. That is Fork(rho_g).

Every case contradicts the assumption. So Pr_G[E''] <= eps_G, and the theorem follows from 5.1. The only releases
used are rho_2 (case A2) and rho_g (case B2), both at the spent coin's address alpha, so the theorem holds with Fork
replaced by Fork_alpha (the union over releases at alpha) for BAD restricted to coins of alpha (`PROOF-E2.md` 4). The case analysis
and every step that uses the ledger are classical and the same as in `PROOF-E2.md` 4.3. Nothing rewinds the
adversary, measures its state or extracts from it.

## 6. The 128-bit target

**Convention (revision 2, check-3 finding 9).** "128 bits met" means: at the stated population budget, for every
Q <= 2^128 the bound is at most Q 2^-128 (success per oracle call at most 2^-128), and every term that does not shrink
with Q is at most 2^-128. For these bounds, which grow like Q^2, this is the same as "the bound stays below one for
every Q < 2^128" (`proof_e2_r4.out` R3 checks the two forms agree on every row). It is **not** "negligible at 2^128
calls": the value at Q = 2^128 is printed beside each verdict. The bounds limit success probability for a given
number of oracle calls; they are not lower bounds on the cost of every attack.

| Deployment | n_v = 32 | n_v = 40 |
|---|---|---|
| E2's own terms, SP | not met: 2^123.27 | **met**: 2^145.57; Pr(2^128) = 2^-35.1 |
| E2's own terms, AC, two chains | not met: 2^118.49 | **met**: 2^145.53; Pr(2^128) = 2^-35.1 |
| E2's own terms, AC, one chain, budget I / II | not met: 2^110.94 / 2^107.00 | **met**: 2^142.78 / 2^138.98; Pr(2^128) = 2^-29.6 / 2^-22.0 |
| Ordinary P2MR, format O (b = 256), SP or AC, budget I / II | not met: 2^108.50 / 2^104.50 | not met: 2^108.50 / 2^104.50 |
| Format D32 (b = 256) | as format O | as format O |
| Dedicated 40-byte program D40 (b = 320), SP or AC two chains, budget I / II | not met: 2^123.27 (SP), 2^118.49 (AC) | **met for this theorem's terms**: 2^140.50 / 2^136.50; Pr(2^128) = 2^-25.0 / 2^-17.0 |
| D40, AC, one chain, budget I / II | not met | **met for this theorem's terms**: 2^140.26 / 2^136.27 |

- **n_v = 32: not met.** E2's own terms reach order one at 2^123.27 (SP), set by the hiding term and the chain
  second-preimage term. The best attack we know costs about 2^128: a Grover preimage of a 256-bit chain value. The
  gap is the constants: 2 sqrt(64 m) = 2^4.5 in the hybrid, 8 in Zhandry's bound. No bound of this shape reaches
  2^128 with 256-bit hidden values. Under AC the candidate-key factor L lowers it to 2^118.49.
- **n_v = 40, E2's own terms: met**, under SP and under AC. Order one at 2^145.57 (SP), set by the record term. The
  matching attack, a Grover search over 64 N_e record targets, costs about 2^147.1. At Q = 2^128 the bound is
  2^-35.1. The constants are at most 2^-137 (B_salt at budget II).
- **Including the tree term:**
  - Formats O and D32 (b = 256): not met, 2^108.50 (budget I) and 2^104.50 (budget II). This is the output type's
    term, and a real multi-target search matches it (`PROOF-E2.md` 5.5).
  - Format D40 (b = 320) with n_v = 40: met for every term of this theorem, at 2^140.50 (budget I) and 2^136.50
    (budget II), under SP and under AC.
  - End to end it is **not established**. Adv_fb^Q for post-quantum leaves under a 40-byte tree is not specified
    or analysed. The wallet seed's multi-target search, about 2^112 at 2^32 wallets, is excluded (W6, `PROOF-E2.md`
    section 9). Fork is excluded and not bounded. Format D needs a new witness version. Theorem 1-Q' (AC) has not
    been checked by anyone.
- **Lemma S' simulated naively** (two calls to b per call): the record term reaches order one at 2^144.58, still
  above 2^128. The conclusions do not depend on the one-call construction.

## 7. Optional: the whole of B as the salt (n_v = 40)

At budget II the salt constant 2^-137 is the largest constant. If sigma is the whole of B (32 bytes in format O and
D32, 40 in D40) instead of its first 16 bytes:

- **Salts.** Two addresses with the same salt then have the same B, which is B_treeown (owner tree outputs
  coincide). So m = 1 outside B_treeown, and B_salt disappears.
- **Bounds.** E2's own terms at Q = 2^64 become 2^-163.2 at both budgets, and the hiding term reaches order one at
  2^156.0 instead of 2^155.5 (`proof_e2_qrom.out` B, "salt = all of B").
- **Cost.** Nothing on chain: sigma is read from the control block already. Hash work grows only where sigma is
  absorbed, and every hash stays one Keccak-f call:

  | n_v = 40, 40-byte salt (D40) | bytes absorbed |
  |---|---|
  | chain step | 1 + 5 + 40 + 40 + 4 = 90 |
  | key | 1 + 7 + 40 + 3 + 40 + 40 = 131 |

  Both are below SHAKE256's 136-byte rate. Each record member grows by 16 bytes (O, D32) or 24 bytes (D40) of
  record-hash input, which costs validation work but no chain bytes.
- **n_v = 32.** It does not fit: a 32-byte salt makes the chain step 68 bytes, two SHA-256 compressions.

This is an option for the design, not adopted, and not needed for any statement above.

## 8. Relation to the classical proof

`PROOF-E2.md` 4.1 uses a classical lazy experiment G' whose change (1) answers unexposed owner points from a separate
table. For multi-key record inputs it relies on "the first evaluation" (B_pre is paid once and runs after it are
discarded). A quantum proof cannot condition on a first evaluation, so the masked run must be independent of
hidden values unconditionally, and the per-key counter provides that. The classical theorem is unaffected by this
file.

## 9. Theorem 1-Q': addresses created adaptively (assumption AC)

Status: proved in revision 2 (this section), AI-written, **not checked by anyone yet**. It answers check-3 finding 3:
Theorem 1-Q needs SP, and a wallet that keeps creating addresses (each one must be used within L epochs of its e_0:
43 days at P = 6, Lambda = 1, up to 1,023 days at P = 144) does not satisfy SP.

### 9.1 What changes

Under AC the chain tops and chain values depend only on (t_alpha, sigma_alpha, Lambda_alpha), fixed at setup, so they
are programmed at setup exactly as in Lemma A. Three owner objects are fixed only at creation: the epoch keys (the key
point holds le24(e_0 + i)), the leaf script S_alpha (it holds e_0 and pcode), and the root (it holds the leaf hash).
Programming any of them at creation would not be sound: an earlier superposition call may already have touched the
point that the owner then chooses. The proof below programs nothing after setup. It masks, from setup, every point the
owner might later choose, and pays for that in the hidden-set mass.

### 9.2 Candidates

- **Candidate keys.** For an address alpha, an absolute epoch e' < 2^24 and an index i < L with i <= e', the
  **candidate key point** is (sigma_alpha || le24(e') || f_i || g_{q(i,0)}) (one chain: without f_i), and
  (alpha, e', i) is a **candidate identity**. After creation the key of (alpha, e) is the value at the identity
  (alpha, e, e - e_0); the other identities are never used by the owner. Distinct identities have distinct points
  whenever alpha's chain values are distinct (they differ in e', or in i and hence in f_i).
- **Aux'.** As Aux (Lemma A), with V extended by an independent uniform value U(alpha, e', i) for every candidate
  identity, and H* reprogrammed at every candidate key point to it. **Lemma A'** (status: proved): the real experiment
  and Aux' have the same law outside B_coll, where B_coll now concerns t_alpha and the chain values only
  (K <= 3,072 per address still bounds them). Proof: that of Lemma A; every programmed point is fixed at setup by
  (t_alpha, sigma_alpha, Lambda_alpha), and outside B_coll the points are pairwise distinct.
- **Exposure of an identity.** (alpha, e', i) is exposed when its key point is, that is when f_i and g_{q(i,0)} are
  computable (one chain: g_{q(i,0)}); otherwise hidden. Before alpha's creation there is no release at alpha, so all
  its identities are hidden. A member field (kappa', sigma', e') of a well-formed Hc input **contains** an identity
  (alpha, e', i) if kappa' = U(alpha, e', i) and sigma' = sigma_alpha. r(x) counts the identities contained in x, and
  s_tau(x) those exposed at tau.
- **Candidate leaf inputs.** Those of alpha are the leaf inputs of the tree family with leaf version 0xC6 and a script
  of 2 n_v + 4 bytes beginning with F_alpha || G_alpha (one chain: n_v + 4 bytes beginning with G_alpha). The chosen
  one is c*_alpha = (0xC6, S_alpha). They are exposed at alpha's creation (F and G are handed out then, section 2).

### 9.3 The masked run under AC

The hidden set S'(tau) is: the unexposed top and chain points (as before); every unexposed candidate key point; every
well-formed Hc input that contains a hidden identity; and every candidate leaf input of an address not yet created.
The masked oracle answers R at the first, second and fourth kinds, W(x, s_tau(x)) or H(x) on Hc as in section 3 with
the counter over identities, and H* everywhere else (on the tree oracle that is H, including the candidate leaf inputs
of created addresses). Outside S'(tau) it equals H*, the hypothesis of Lemma H; S'(tau) is a function of V, the setup,
the creation record and the exposure record (H1 to H3 hold as in section 3).

**Lemma L' (deferred sampling under AC). Status: proved.** The statement of Lemma L holds, with "owner values" now
meaning t_alpha, the chain values and every U(alpha, e', i). *Proof.* That of Lemma L, with three additions.
(i) The merged tables now hold R at candidate key points and at candidate leaf inputs of uncreated addresses.
Membership of a candidate leaf input depends on F_alpha and G_alpha, which are hidden before creation, but the merged
table is uniform and independent of them whatever they are, because R and H are. Answers at exposed candidate key
points are values of exposed identities; answers at candidate leaf inputs of created addresses come from the tree
table, which is independent of V. (ii) The counter counts identities, so a release changes the answers of exactly the
inputs that contain an identity it exposes, and a creation changes exactly the candidate leaf inputs of that address:
both are functions of values exposed at that moment. (iii) The owner's commitment c = H(X_o) is drawn as in step 3:
X_o contains a chosen identity, hidden at the record's creation by W1 and Lemma K(a), so its entry is unread until
every identity in X_o is exposed. The owner's creation choices read no hidden bits. QED. (`proof_e2_r4.py` R4: with
every candidate masked from setup, 0 of 30 groups of a toy view depend on a hidden key; masking only the chosen keys
from creation on, the natural alternative, leaks in 5 of 30.)

**Corollary P' (per-call mass under AC). Status: proved.** For every call, mu_k <= eps_S'.
- Top point: m 2^-n. Chain point: m 2^-n (one f chain and one g chain per address, since Lambda is fixed at setup).
- Key point (sigma, e', f, g): it can equal the candidate key point of at most L identities of each of the at most m
  addresses with salt sigma, one per i; each is in S' only if a component is hidden, and that component must equal x's:
  at most m L 2^-n.
- Well-formed Hc input: each of at most 64 member fields can contain at most m L hidden identities (one per address and
  i at its (sigma, e')), each of value uniform given the transcript: at most 64 m L 2^-n.
- Tree input: in S' only if it is a candidate leaf input of an uncreated address, whose script then begins with the
  hidden F_alpha || G_alpha of one of at most N_A addresses: at most N_A 2^-2n (one chain: N_A 2^-n).

So eps_S' = max(64 m L 2^-n, N_A 2^-2n), and max(64 m L 2^-n, N_A 2^-n) with one chain. The factor L is the price of
masking every candidate key from setup; we did not find an argument without it.

### 9.4 Events and the tree step

Events (a), (b), (c) and (e) are those of 5.2, with three changes: (a) is Q eps_S'; in (b), D is still fixed by V at
setup; in (c), D is the well-formed Hc inputs containing at least one identity, the opening time of x is the exposure of
the last identity in x (some never open), owner record inputs are withdrawn at the record's creation, and T(X) is the
union, over the fields of X that contain a **chosen** identity, of the commitments in V(tau_g) at heights of that
epoch (fields that contain only unchosen identities add no target; |T(X)| <= 64 N_e still). The hypotheses of Lemma S'
are checked as in 5.2. The tree search needs one more step.

**Lemma D (the chosen leaf value can be drawn at setup). Status: proved.** In the AC masked run, no call before alpha's
creation reads the tree table at a candidate leaf input of alpha (they are masked), and the owner's choice of c*_alpha
reads no hidden value. So at creation the tree values at alpha's candidate leaf inputs are uniform and independent of
everything before: the transcript, the quantum state, V and the rest of the tree table. The run therefore has the same
law as the run in which l_alpha is drawn uniformly at setup and the tree oracle answers l_alpha at c*_alpha from
creation on. *Proof:* deferred decisions, as step 4 of Lemma L. (`proof_e2_r4.py` R5: exact on a toy; without the
mask, the chosen leaf value is fixed by the earlier view.)

In that run, the owner's root input (the branch over l_alpha and B_alpha) is fixed at setup, so every owner tree input
other than the chosen leaf inputs is a setup input.

- **(d) Tree search under AC.** Apply Lemma S' to that run, with D = every tree input except the owner's setup inputs
  (the subtrees B and the roots); F = H on D. A candidate leaf input of alpha opens at alpha's creation (before that the
  masked run answers it from R, part of rho), and c*_alpha is withdrawn at that moment (from then on it answers
  l_alpha, part of rho). Every other point of D opens at time 0. T = the owner tree values: the values of the subtrees
  B and of the roots (H at owner setup inputs, outside D) and every l_alpha (rho), all fixed at setup, independent of
  F, at most N_T' of them. S1' to S5' hold, and **Pr <= 8 (Q + 1)^2 N_T' 2^-b**, the same term as under SP.
- **(f) Owner tree collisions.** B_treeown (two distinct owner tree inputs, the c*_alpha included, with equal outputs)
  is no longer a setup event of the real experiment, because c*_alpha is chosen late. In the run of Lemma D every
  owner tree value is fixed at setup (the subtrees B may be generated adaptively at setup, discarded candidates
  counted), so **Pr <= N_T'^2 2^-(b+1)** there, hence in the AC masked run, which has the same law. It is part of
  eps_G'.

### 9.5 Proof of Theorem 1-Q'

As 5.1 with Aux' and Lemma A': Pr_real[BAD_rest and not Fork] <= Pr[B_coll] + Pr[B_salt] + Pr_Aux'[E''], with
E'' = BAD_rest and not Fork and not B_coll. Lemma H with Corollary P' gives
Pr_Aux'[E''] <= ( sqrt(Pr_G[E'']) + 2 Q sqrt(eps_S') )^2, and Pr_G[E''] <= eps_G' by the case analysis of 5.3 with
these changes:
- Step 1 (tree), in the run of Lemma D: the validator's leaf evaluation, if not at (0xC6, S_alpha), is at a candidate
  leaf input of an uncreated address (a call in S', event (a)), at another open point of D returning an owner value
  (event (d)), or at another address's chosen leaf with an equal value (event (f)). Branch evaluations are as in 5.3.
- Step 4 (key): the validator's Hk call is at the chosen candidate key point of (alpha, e), exposed, and returns
  alpha's key; if X contains a hidden identity at tau_v, the validator's Hc call is in S' (event (a)).
- Steps 2, 3, 5 and 6 are unchanged.

So Pr[BAD and not Fork] <= ( sqrt(eps_G') + 2 Q sqrt(eps_S') )^2 + Adv_fb^Q + Pr[B_salt] + Pr[B_coll]. QED.

**Values** (`proof_e2_r4.out` R2): see sections 0 and 6. With two chains and n_v = 40 AC costs nothing visible
(2^145.53 against 2^145.57; D40 unchanged at 2^140.50 and 2^136.50). With one chain, the candidate leaf mass N_A 2^-n
lowers E2's own terms to 2^142.78 (budget I) and 2^138.98 (budget II), still above 2^128. At n_v = 32 the factor L
lowers 2^123.27 to 2^118.49.

### 9.6 Not covered by AC

- **Lambda chosen at creation.** The two possible g chains share their top value (g_N = SH("SE2/gtop", ...) for both
  N), so the unused chain can never be handed out, and both must stay masked. We expect a factor at most 2 on the
  g-point and key-point masses, but we have not written it.
- **Address secrets or subtrees chosen after the first call** (a wallet that is not deterministic): not covered.

## 10. What is not covered

- **Fork** is excluded, as in `PROOF-E2.md`; its probability is not bounded. Neither is the price of an eclipse.
- **Adv_fb^Q** is a parameter. For format D40 its leaves are not specified.
- **Seed guessing** (W6) is excluded; it is about 2^112 at 2^32 wallets with 256-bit seeds.
- **Cited, not re-derived here:**
  - Zhandry's Bernoulli bound 8 lambda q^2 (CRYPTO 2012; the review cites Theorem 7.2 of the full version; we did
    not recheck the number).
  - Zhandry's collision bound (QIC 2015), O((q + 1)^3 / N); the explicit constant 216 is the review's and is not
    traced (5.2 (e)); any constant up to 2^60 leaves every verdict unchanged.
  - Lemma H's core, from `PROOF-E2.md` 5.2.

  This file adds the averaging step, the segment and withdrawal extensions of Lemma S, the one-call construction,
  Lemmas A, A', L, L' and D, and Corollaries P and P'.
- **Other review items.** Items 1 (formats), 3 (Theorem 2), 4 to 8 and 10 to 13 are answered in `PROOF-E2.md`,
  not here. This proof uses its formats O, D32 and D40, its tx_o definition, its Lemma T and its Fork.
- **Checking.** Revision 1 (SP) was checked by one AI agent (`PROOF-E2-CHECK3.md`). Revision 2's changes, and
  Theorem 1-Q' in particular, have not been checked. No human has checked any of it.

## 11. Checks run

All rerun for revision 2 with `python3 -I`, standard library only.

`proof_e2_qrom.py`: 13 of 13 pass, in about 1.5 s; output in `proof_e2_qrom.out`, unchanged by revision 2.

- **T1.** The reviewer's counterexample, exact over every table. Revision 2's mask leaks b (7/12, 37/48, 175/256
  against the bound 1/3 or 1/4). This file's mask meets the bound exactly.
- **T2.** Exhaustive equality patterns: K = 4, three keys (two in one slot), an owner commitment, four phases, the
  adversary querying every point in every phase. This file's mask: the view's law depends on exposed keys only
  (0 of 69 groups depend on a hidden key), and it equals H at every point outside S. Revision 2's mask: 20 of 69
  groups depend on a hidden key.
- **T3.** Exact density matrices, dimension 16: six superposition calls, unitaries that depend on the exposed key,
  averaged over every table and key.
  - This file's mask: the state is independent of the hidden key to 2.2e-16; the per-call mass equals
    sum_x p(x) Pr[x in S] to 4.6e-15 and never exceeds max_x Pr[x in S].
  - Lemma H in averaged form holds for every basis event, under both masks.
  - Revision 2's mask: the state depends on the hidden key (2.9e-2) and the per-call bound fails (ratio 1.019).
- **T4.** The one-call construction of Lemma S' equals the oracle of F_b on every basis input, for every b and 40
  random tables.
- **B.** Every figure of sections 0 and 6, for both value profiles, both salt options, both tree widths and both
  budgets.

`proof_e2_r4.py` (new in revision 2): 14 of 14 pass, output in `proof_e2_r4.out`.

- **R1.** The 64 well-formed record-hash lengths are distinct for both value profiles; the rejected alternative
  (counting 255 fields) would give 2^122.38 at n_v = 32 and no change at n_v = 40.
- **R2.** Every bound of sections 0, 6 and 9, under SP and AC, both chain variants, both value profiles, both tree
  widths, both budgets, constants included.
- **R3.** The "met" convention of section 6: for every row, max over Q <= 2^128 of log2(bound / Q) and the bound at
  Q = 2^128; the two forms of the convention agree on every row.
- **R4.** Lemma L' on a toy: candidate keys masked from setup, a creation, two releases, an owner commitment, every
  point read in every phase: 0 of 30 groups depend on a hidden key; masking only the chosen keys from creation: 5 of 30.
- **R5.** Lemma D on a toy, exact: with candidate leaf inputs masked before creation the candidate leaf values are
  uniform and independent of the earlier view and of the branch table; without the mask they are not.
- **R6.** The classical single-chain key term under adaptive creation (`PROOF-E2.md` 4.2 item 3).

`proof_e2_check3.py` (the checker's script for revision 1): 12 of 12, output `proof_e2_check3.out`.

The toys check instances. They are exact for their sizes (no sampling), but they do not prove Lemmas L, L', D, H or S'
in general. The proofs are the prose above.

## 12. Prior work and credit

- **The external reviewer** (`REVIEW-R6.md`): the counterexample to Claim Q2.1, the hypotheses H1 to H3 and S1 to
  S5, the requirement of an unconditioned coupling for Q1, the explicit collision constant 216, the remark that a
  one-call phase-query construction exists, and the salt-residual and population points.
- **Hybrid and one-way to hiding:** Bennett, Bernstein, Brassard and Vazirani (1997); Unruh (2014, J. ACM 2015);
  Ambainis, Hamburg and Unruh (CRYPTO 2019).
- **Marked search and collisions:** Zhandry (CRYPTO 2012), the Bernoulli distinguishing bound; Hulsing, Rijneveld
  and Song (PKC 2016), its marked-search use and tweakable hashing against multi-target attacks; Zhandry (QIC 2015),
  quantum collisions.
- **The alternative route, not used:** Zhandry (CRYPTO 2019), the compressed oracle; Chung, Fehr, Huang and Liao
  (2021), per-query progress bounds.
- **Phase kickback**, used in the one-call construction: Cleve, Ekert, Macchiavello and Mosca (1998).
- **Game playing, lazy sampling, deferred decisions:** Bellare and Rogaway (EUROCRYPT 2006), the fundamental lemma,
  used in Lemma A; the principle of deferred decisions (for example Motwani and Raghavan, Randomized Algorithms,
  1995), used in Lemma L.
- **The per-key counter mask** is a direct use of lazy sampling. We have not traced a published source for this
  exact form and claim nothing for it beyond its use here.
- **Project sources:** `PROOF-E2.md` (revision 4) for everything outside the quantum step; `PROOF-E2-r2.md` section 5
  for the replaced text; `PROOF-E2-CHECK.md` for the earlier findings (the chain second-preimage term, (b) here);
  `PROOF-E2-CHECK3.md` (an AI checker) for the 255-field error, the SP gap and the corrections of revision 2.

## 13. Revision 2: the check-3 findings that concern this file

| Check-3 finding | What was done |
|---|---|
| 2 (error): record inputs can have 255 member fields | **Fixed.** Member fields are defined only for well-formed inputs (exact length, 1 <= n <= 64); other inputs are answered by H and are never in S nor in D_c (sections 2, 3, Corollary P, 5.2 (c)). Figures unchanged; the alternative is printed (`proof_e2_r4.out` R1). |
| 3 (gap): the theorem needs SP; adaptive creation was a sketch | **Fixed.** SP is named in every claim (status table, sections 0 and 6). Theorem 1-Q' under AC written and proved in section 9 (Lemmas A', L', D, Corollary P'), not yet checked by anyone; Lambda chosen at creation remains uncovered. |
| 5 (unclear): one wrong sentence in section 3 | **Fixed** ("W, not H, before a is exposed"). |
| 6 (unclear): intent event and the constant 216 | **Fixed in part.** Event (e) is now over classically evaluated templates and the reduction outputs them. The constant 216 is **left untraced**, said so, and shown not to matter (any constant up to 2^60). |
| 9 (unclear): what "met" means | **Fixed.** Convention stated in section 6 (bound <= Q 2^-128 for every Q <= 2^128, constants <= 2^-128) and Pr at Q = 2^128 printed beside every verdict; checked in `proof_e2_r4.out` R3. |
| 10 (c): "A1" used for two things | **Fixed.** The assumption is now SP. |
| 15, 16, 17 (ok) | No change. |

Findings 4, 7, 8, 10 (a), (b), (d) concern `PROOF-E2.md` (its section 14). Nothing was disputed.
