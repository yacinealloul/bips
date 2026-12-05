# Sealed epochs (E2): end-to-end items (wallet derivation, fallback, recovery, ledger)

Status: revision 4 (2026-12-05), written by an AI agent. **No human cryptographer or Bitcoin Core developer has
reviewed this note.** Revision 1 answered the "End-to-end work" section of the round-8 external review
(`REVIEW-R8.md`). An AI agent checked revision 1 (`PROOF-E2-CHECK5.md`); revision 2 answered that check (section 9).
The round-9 external review (`REVIEW-R9.md`) examined revision 2 together with `PROOF-E2.md` revision 8 and
`PROOF-E2-QROM.md` revision 6. Revision 3 answers the round-9 items that belong to this note, in the reviewer's
priority order (section 10): the F3 fallback is repaired and given a proof draft, a recovery specification is added,
Lemma W gets the four local repairs, the ML-DSA statements are corrected, and the ledger wording is fixed. Revisions
1 and 2 are kept as `PROOF-E2-E2E-r1.md` and `PROOF-E2-E2E-r2.md`. The main notes were revised in parallel by
another author (`PROOF-E2.md` revision 9, `PROOF-E2-QROM.md` revision 7); they answer the round-9 main-theorem remarks and do not
depend on this note. A sixth AI check (`PROOF-E2-CHECK6.md`, 16 findings) examined revision 3 with those two revisions
and found no break of F3 revision 3, one gap in its validation rule, one false justification in Lemma W (the inequality
survives) and several gaps of wording. **Revision 4** (this file; revision 3 is kept as `PROOF-E2-E2E-r3.md`) answers
every finding that concerns this note (section 11), together with `PROOF-E2.md` revision 10 and `PROOF-E2-QROM.md`
revision 8. No figure moves. **Revision 4's own changes have not been checked by anyone.**

Round 9's verdict on revision 2, for context: theorem's own terms **GO** ("as a conditional proof draft for D40,
n_v 40, including the single-chain AC row, with the stated population budgets and fallback advantage left symbolic");
**end to end NO-GO**: the F3 estimate was invalid (a chosen-message collision attack), Lemma W needed local formal
repairs, recovery needed invariants (a rebasing attack), and the ledger stays conditional. Statuses used here:
**proved in draft** (a proof is written here, checked by no one), **sketch** (the shape of the argument, steps
missing), **specification** (a design choice), **assumption** (stated, not provable), **withdrawn**, **not met**.

What this note claims (numbers from `proof_e2_e2e3.py`, output `proof_e2_e2e3.out`, 20 of 20 checks; earlier
figures from `proof_e2_e2e.out` and `proof_e2_r8.out`):

- **(a) Wallet root and derivation: specification** (section 2). A 40-byte root computed once from entropy inputs
  with at least k_in = 320 bits of min-entropy, under a repaired assumption A_ent (sources independent of the oracle,
  entropy measured against the adversary's side information); a versioned 32-word backup; one derivation function
  with a new domain QW1/fbrnd for the fallback randomiser.
- **(b) Lemma W: proved in draft, with the four round-9 repairs** (section 3): projected conditioning with
  p = Pr[G_seed], a restricted independence claim with a simulation relation, a stated class of events (BAD and not
  Fork belong to it), and delta_R charged. Revision 4 replaces step 4's false independence claim (tweak mode) by a coupling; the
  inequality used, and every figure, are unchanged. Composed with the single-chain D40 bound at s = k_in = 320:
  **2^-23.973593 (budget I) and 2^-15.974477 (budget II) at Q = 2^128**, max log2 B(Q)/Q = -151.974 / -137.000
  (the reviewer's recomputation, reproduced in A6); with the optional max form, 2^-24.125560 / 2^-16.126493.
- **(c) F3 fallback: revision 2's estimate is withdrawn; the repaired scheme has a QROM proof draft** (section 4).
  The round-9 attack finds a claw in about 2^106.7 calls and breaks the per-query criterion from about 2^96 (A1 runs
  it on a toy with real SHAKE256). Revision 3 adds a 40-byte signer randomiser R_o to the message hash (3,441-byte
  signature, **931.00 vB per input, 1,043.50 vB per one-input, two-output payment**) and proves, in the framework of
  `PROOF-E2-QROM.md` (Lemma H and Lemma S'), **Theorem F: Adv_fb^Q <= 2^-59.46 at Q = 2^128, 2^-185 (I) / 2^-169 (II)
  at Q = 1**, criterion met, multi-target over the whole fallback population included. Revision 4 adds the key-index
  range rule o < 2^h to validation (check 6, finding 1) and states the device assumption A_dev (no undetected clone or
  rollback of the signing state) as a hypothesis: F3 is a **stateful** fallback, and its bound holds only on signers
  that meet A_dev. One AI check found no break of revision 3; revision 4 is unchecked.
- **(d) Recovery: specification** (section 5). The round-9 rebasing attack is written out (A10 runs it) and forbidden
  by one fail-closed policy (RC1 to RC6): immutable creation descriptors, a single creator per label range, a restored
  root never creates addresses, ambiguous labels freeze, F3 keys used only under durable non-rollback state, never
  after a restore. Revision 2's mixed FB2 restart rule is withdrawn. Clones cannot be detected by any rule: revision 4
  states "no other live device acts on the root, and signing state is never copied or rolled back" as the device
  **assumption** A_dev (2.1), not as a rule.
- **(e) ML-DSA: corrected** (section 4.2, 4.3). The exact one-key conclusion (2^126.15) is withdrawn; the multi-key
  weakness stays qualitatively. F2 needs hedged signing; it is no longer a candidate here.
- **(f) Ledger: assumption, wording corrected** (section 6). Nakamoto's Poisson estimate is labelled as such; binding
  crossovers are bound crossovers, not attacks; Lemma IA is restated with actual immutable targets T*(X).
- **(g) End to end: still not established** (section 7).

## 1. Notation and the criterion

`PROOF-E2.md` (revision 9; revision 8 was the one round 9 reviewed) and `PROOF-E2-QROM.md` (revision 7) give the
specification, the model and the bounds used here. SH(d, m, n) is the first n bytes of SHAKE256(byte(len(d)) || d || m).
B_E2(Q) is the whole displayed bound of Theorem 1-Q (SP) or 1-Q' (AC) for format D40 at n_v = 40, constants
included, with Adv_fb^Q kept apart. **Q counts every oracle call made by anyone other than the owner** (the
adversary's quantum calls and the validators' and relays' classical calls; `PROOF-E2-QROM.md` section 0). Budget I:
N_A = 2^32 (sum of address caps assigned at setup), N_T' = 2^36 tree-hash evaluations, N_I = 2^40 intents; budget II:
2^40, 2^44, 2^44. N_W wallets: 2^32 with budget I, 2^40 with budget II. N_fb, the number of F3 leaves, is at most
N_T' (one per candidate).

**Per-query criterion:** B(Q) <= Q 2^-128 for every 1 <= Q <= 2^128. Every bound here is built from polynomials in Q
with nonnegative coefficients by square roots, sums, products and squares, so log2(B(Q)/Q) is convex in log2 Q and
the endpoints decide (`PROOF-E2-QROM.md` section 6; each script also checks convexity on a grid).

The single-chain AC row (the 190.82 vB deployment) is the one composed below: B_E2(2^128) = 2^-24.529242 (I) and
2^-16.530315 (II).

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
     or signs); after a restore, no device that held the root before the restore acts again.
  2. *No rollback or copy of signing state.* The non-volatile state that records which F3 keys have signed (RC5) is
     never restored to an earlier value or copied to another device.

  No rule can enforce A_dev: a device cannot observe another live device that holds the same root, and it cannot detect
  that its own non-volatile memory was rolled back (NIST SP 800-208 treats the same problem as a property of the
  cryptographic module). Like A_ent, A_dev is an assumption on the hardware and on how the owner handles it. It is
  used by Theorem F (4.7) and by the recovery argument (5.4); Lemma W and the delayed-path theorems do not use it.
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
descriptors**; section 5 says what a restore does without them.

### 2.3 The derivation function

    Der(d, lambda) = SH(d, byte(ver) || u (16) || R (40) || lambda, out_len(d)),   d in the set D_QW1 below,

with ver the backup version, u = 16 zero bytes in v1 and the stored public tweak in v2, and lambda a label of fixed
length per domain d.

| Domain d | Label lambda (fixed length) | Output | Use |
|---|---|---|---|
| QW1/e2addr | le32(account), byte(c), le32(idx): 9 bytes | 40 | t_alpha (n_v = 40) |
| QW1/fbpub | account, c, idx, le32(cand): 13 bytes | 32 | public seed P of the fallback leaf (4.5) |
| QW1/fbsk | account, c, idx, cand, byte(o), le16(k): 16 bytes | 40 | fallback one-time key o, chain k |
| **QW1/fbrnd** (revision 3) | account, c, idx, cand, byte(o): 14 bytes | 40 | fallback randomiser R_o of one-time key o (4.5) |
| QW1/mldsa | account, c, idx, cand: 13 bytes | 40 | only for the ML-DSA variant F2 (4.3), not recommended |
| QW1/backup | none | 4 | checksum (2.2) |
| QW1/root | none; the message is u (16) \|\| e (at least 128 bytes) | 40 | the root R (2.1, K0) |

Every derivation input is 77 to 82 bytes, one Keccak-f call; every QW1/root input is at least 153 bytes; the SH
framings of the domains are prefix-free, so inputs of different domains never coincide (`proof_e2_e2e3.out` A11).

Rules:

- **K1 (one reader).** R is read only by Der. Nothing else hashes, stores in a hot device, or exports R or a function
  of R computed outside D_QW1. No fingerprint of R: a wallet identifier is random, or a Der output.
- **K2 (no short intermediate).** Every secret is one Der call from R. No secret intermediate shorter than 320 bits
  exists (this withdraws, for E2, `spec.md` 10.1's split of a 64-byte account value into two 32-byte seeds).
- **K3 (distinct labels).** A label of a domain names one value of one purpose. Under W9 a discarded tree candidate
  is replaced by the next cand value, never by a reused label. Section 5 adds the recovery rule that makes K3 hold
  across restores (RC1 to RC3).
- **K4 (domain separation).** Every SHAKE256 input evaluated by the wallet, the signer, validators or relays either
  uses the SH framing with a domain outside D_QW1, or has a length that no D_QW1 input has. F3 uses SH framing
  throughout. FIPS 204's raw SHAKE256 inputs matter only for F2.
- **K5 (tweak).** In v2, u is 16 random bytes drawn independently of R and stored in the backup. u = H(R) is not
  allowed: a public function of R common to all wallets is a fingerprint against which one guess of R is tested
  against every wallet at once.
- **W6' (the end-to-end seed condition; `PROOF-E2.md` 1.6 states it beside W6).** Roots follow 2.1 to 2.3 (K0 to
  K5, A_ent with k_in >= 320). 24-word BIP-39 seeds (256 bits) are not enough for an E2 address that claims 128 bits
  end to end (3.3). The theorems' own terms still take t_alpha independent and uniform and exclude seed guessing (W6
  there); W6' is what Lemma W needs to remove that exclusion.

### 2.4 What the tweak buys

Without a tweak, one guess of R is tested against every wallet's public derived data: about sqrt(2^s / N_W) (2^112 /
2^108 at 256 bits and 2^32 / 2^40 wallets; 2^144 / 2^140 at 320 bits). With independent tweaks the target count is the
largest tweak multiplicity, 1 except with probability about N_W^2 2^-129. At s = k_in = 256 the seed term is still
2^3 at Q = 2^128 (`proof_e2_r8.out` R2): a tweak does not rescue 256 bits under the per-query criterion. At s = 320
the term is negligible either way. **Recommendation: v1 (320 bits, no tweak) as the default.**

## 3. (b) Lemma W: from seed-derived values to the independent-uniform experiment

### 3.1 Statement. Status: proved in draft (revision 3 adds the four round-9 repairs; unchecked).

Setting. N_W wallets; wallet w has tweak u_w (zero in v1; independent uniform 16 bytes in v2), entropy input e_w
satisfying A_ent (2.1), and root R_w = SH("QW1/root", u_w || e_w, 40), computed with the same oracle H as everything
else. The honest population (wallets and signers) follows K0 to K5, the recovery policy of section 5, and the wallet
rules W0 to W10 of `PROOF-E2.md`, with every owner secret and every piece of post-quantum leaf data a Der value.
Validators and relays follow consensus. The adversary is the quantum adversary of `PROOF-E2.md` 2.3 and makes
q_D <= Q oracle calls (a parallel batch of k inputs counts as k calls).

- **E_real:** the E2 experiment with these derived values, one random oracle H for everyone.
- **E_ideal:** the same, except that every Der value (each wallet w, domain d, label lambda) is replaced by an
  independent uniform string of length out_len(d), drawn once and independent of the oracle; there are no roots.

**The event class (round-9 repair 3).** An event E is **admissible** if it is decided by the final public classical
transcript (the chain, the mempool history, every released value), the adversary-accessible registers, the owner's
Der values and its own randomness, and H outside the D_QW1 domains. BAD and not Fork are admissible: BAD is decided by
the final chain and the owner's intents, keys and releases (functions of Der values, owner randomness and H outside
D_QW1); Fork is decided by the final chain and the signer's views (public transcript and owner state). Revision 2 stated
the lemma for all events of the run; that was too broad (an event such as "R_1 starts with a zero byte" is not preserved by
the replacement of the roots).

**Lemma W.** For every admissible event E:

    Pr_real[E] <= ( sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed) )^2 + delta_seed            (quantum)
    Pr_real[E] <= Pr_ideal[E] + q_D eps_seed + delta_seed                                  (classical calls only)

    eps_seed = mult (2^-s + 2^-k_in)      (sum form; the max form mult max(2^-s, 2^-k_in) is also proved, step 5)
    v1: mult = N_W,  delta_seed = N_W^2 (2^-(s+1) + 2^-(k_in+1))
    v2: mult = 1 + N_W^2 2^-129 (expected), delta_seed = N_W^2 (2^-(s+129) + 2^-(k_in+129))

Revision 2's factor 1 / (1 - delta_seed) is gone: the projected conditioning of step 6 makes the statement exact.

### 3.2 Proof

**Step 0 (the distinctness event).** G_seed: the pairs (u_w, e_w) are pairwise distinct and the pairs (u_w, R_w) are
pairwise distinct. Write **p = Pr[G_seed]**. By A_ent clause 2 the first fails with probability at most
N_W^2 2^-(k_in+1) (v1); given the first, the roots are H at distinct points, so the second fails with probability at
most N_W^2 2^-(s+1). Hence 1 - p <= delta_seed. On G_seed, K3 and distinct (u, R) pairs make every honest derivation
input distinct.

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

**Step 5 (the guessing probability).** p P_guess|G = Pr_G[x in S and G_seed] <= Pr_G[x in S], where x is the measured
input of a uniformly chosen call in the unconditioned G-run. By step 3 (unconditioned form), the adversary's state at
that call is independent of (e_w) and, given the equality pattern, of the root values. x lies in exactly one domain:

- if x is a QW1/root input, it is in S only if it equals ("QW1/root", u_w || e_w) for some w with u_w = u(x):
  probability at most mult 2^-k_in (A_ent clause 2: the view holds Z and the tweaks, and is independent of e);
- if x is a derivation input, it is in S only if its root field equals R_w for some w with u_w = u(x): probability at
  most mult 2^-s (each R_w is H at its root input, uniform and never read by Sim).

So Pr_G[x in S] <= mult max(2^-s, 2^-k_in) <= mult (2^-s + 2^-k_in) = eps_seed. (The max form is the round-9
reviewer's optional tightening; the sum form is kept for the headline figures.)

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

### 3.3 Composition with Theorem 1-Q' and Theorem F (repair 4)

E_ideal satisfies the hypotheses of Theorem 1-Q' except premise R (a): its failure, two equal candidate fallback-leaf
inputs, has probability **delta_R <= N_T'^2 2^-257** (3.4), and revision 2 did not charge it. So
Pr_ideal[BAD and not Fork] <= B_E2(Q) + delta_R + Adv_fb^Q, and with q_D <= Q:

    Pr_real[BAD and not Fork] <= ( sqrt( B_E2(Q) + delta_R + Adv_fb^Q ) + 2 Q sqrt(eps_seed) )^2 + delta_seed.

Single-chain D40, AC (`proof_e2_e2e3.out` A6; Adv_fb^Q either symbolic, set to 0, or Theorem F of 4.7, which changes
no printed digit):

| Root and form | Wallets (budget) | Bound at Q = 2^128 | Crossover | max log2(B/Q) | Verdict |
|---|---|---|---|---|---|
| s = k_in = 320, v1, sum form | 2^32 (I) | **2^-23.973593** | 2^139.9868 | -151.974 | met |
| s = k_in = 320, v1, sum form | 2^40 (II) | **2^-15.974477** | 2^135.9872 | -137.000 | met |
| s = k_in = 320, v1, max form | 2^32 / 2^40 | 2^-24.125560 / 2^-16.126493 | 2^140.0628 / 2^136.0632 | -152.126 / -137.000 | met |
| s = k_in = 256, v1 (revision 2, `proof_e2_r8.out` R2) | 2^32 / 2^40 | 2^35.0 / 2^43.0 | 2^110.5 / 2^106.5 | -93.0 / -85.0 | **not met** |
| s = k_in = 256, v2 | 2^32 / 2^40 | 2^3.0 / 2^3.0 | 2^126.5 / 2^126.5 | -125.0 / -125.0 | **not met** |

The first two rows are the round-9 reviewer's recomputation (-23.973593 / -15.974477), reproduced to six decimals.
At Q = 1 the bound is 2^-161.00 (I) and 2^-137.00 (II). With k_in = s the seed term alone meets the criterion exactly
when s >= 259 + log2 N_W (sum form; `proof_e2_r8.out` R2): 291 bits at 2^32 wallets, 299 at 2^40.

Classical Theorem 1 composes the same way: eps_cl + delta_R + q N_W (2^-s + 2^-k_in) + delta_seed,
whose seed terms are 2^-151.0 at q = 2^128, s = k_in = 320 and N_W = 2^40; the total is 2^-137.0, set by eps_cl's
salt term N_A^3 2^-257 (`proof_e2_r8.out` R3; delta_R is 2^-169 there).

### 3.4 Premise R of `PROOF-E2.md` 4.2 item 1, discharged for seed-derived wallets with the F3 leaf. Status: proved in draft (revision 3 states the independence used).

Premise R (`PROOF-E2.md` revision 8 and 9) has two parts: **(R-a)** no two candidates of any wallets have the same
candidate root input; **(R-c)** each wallet takes its candidates in a fixed order of derivation labels, each
candidate's root input is fixed by the wallet's root and the label, and a candidate is discarded only for its own
salt repeating an earlier salt of the wallet or for a failed self-test that reads only the candidate's own leaf
data (not the chain, messages or the wallet's UTXOs; revision 4 aligns this with `PROOF-E2.md` revision 10, W9).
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

Discharge (round-9 wording; revision 2's general sentence "H at distinct points is i.i.d. uniform whoever evaluates
it" is withdrawn, because with shared or nested subtrees an input can contain an earlier root output and so reveal an
earlier salt):

1. Work in E_ideal and condition on every Der output and on every F3 computation (chains, key commitments, nodes,
   domains QFB/*), which are all separate from the Leaf40 domain SE2D/leaf.
2. A candidate's fallback-leaf input is then fixed: (0xC8, P || R_fb), with P = Der("QW1/fbpub", account, c, idx,
   cand). The P values are independent uniform 32-byte strings, so all candidate inputs are distinct except with
   probability **delta_R <= N_T'^2 2^-257** (2^-185 at budget I, 2^-169 at budget II).
3. The subtree B is this one leaf (no nesting), so on distinct inputs the candidates' Leaf40 outputs B, and hence the
   salts sigma = B[0:16], are independent and uniform.
4. W9's duplicate rejection inside a wallet makes its accepted salts a sample without replacement (probability of a
   given next salt at most 2^-128 (1 + 2^-63)).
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
digits     80 base-16 digits of d[o], then a 3-digit base-16 checksum of sum(15 - digit) (as in RFC 8391)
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

### 4.7 Theorem F (F3 revision 3 in the QROM). Status: proved in draft (new in revision 3; unchecked).

**Setting.** The ideal experiment E_ideal of Lemma W: every Der value (P, x[o][k], R_o) is an independent uniform
string. There are N_fb <= N_T' F3 leaves (one per tree candidate, discarded candidates included). Hypotheses:

- **RC5 (one signature per key):** each one-time key (leaf, o) signs at most one intent, ever (section 5).
- **A_dev (devices and signing state; revision 4):** no undetected clone of a signer and no rollback or copy of its
  non-volatile signing state (2.1). RC5 is a rule the signer follows; A_dev is what makes the rule effective, and no
  rule can check it. Without A_dev a key may sign twice and the bound below says nothing.
- **FB-R** (4.5), including the rule that the owner never evaluates QFB/msg on a real key's prefix before that key
  signs.
- **Validation as in 4.5**, including the index rule o < 2^h (revision 4).
- **Chosen messages:** the adversary chooses, adaptively, every intent the owner signs.
- **Q** counts every non-owner oracle call, validators' and relays' included (section 1).

**Forge:** validators accept, for the committed S_fb of some leaf, a fallback spend with intent I* that the owner
never signed with that leaf. (A different transaction with an owner-signed intent is the intent-collision event B_I,
charged in B_E2 with N_I counting fallback-signed intents too; a spend through a leaf other than the committed one is
the tree event, charged in B_E2's tree term, whose N_T' counts every F3 Leaf40 evaluation.)

**Theorem F.** In E_ideal, for every adversary making Q non-owner calls,

    Pr[Forge] <= ( sqrt( 8 (Q + 1)^2 2^-320 + B_mask ) + 2 Q 2^-160 )^2 + N_fb^2 2^-257,
    B_mask <= 4,987 N_fb 2^-320.

At Q = 2^128 this is **2^-59.4569** at both budgets; at Q = 1 it is **2^-185.00 (I) and 2^-169.00 (II)**; it reaches
one at 2^157.73; max log2(Adv/Q) is -185.0 (I) and -169.0 (II), so the per-query criterion is met
(`proof_e2_e2e3.out` A5). Multi-target over the whole population is inside the statement: N_fb enters only through
B_mask and the seed-collision term, because every target has its own tweak and one call carries one tweak, so it can
match at most one target. (Tweaking every hash by its position is the idea behind the tweakable hashes of the SPHINCS+
line of work; revision 3 credited it to Hülsing, Rijneveld and Song, PKC 2016, a paper we have not read, so that
attribution is from memory only. The argument here does not depend on it.) Intent collisions between a
fallback-signed intent and another template are B_E2's intent term, with N_I counting fallback-signed intents too;
even N_I = 2^60 moves no printed digit of B_E2 (`proof_e2_check6.out` K9).

**Proof.** It reuses two lemmas of `PROOF-E2-QROM.md`: Lemma H (the adaptive hybrid in its projected form: if the
oracle at call k differs from H only on a set S_k fixed by the setup data and the release record, then
sqrt(Pr_H[E and Good]) <= sqrt(Pr_G[E and Good]) + 2 sum_k sqrt(mu_k^Good)) and Lemma S' (staged marked search with
openings and withdrawals: at most 8 (Q + 1)^2 lambda, from Zhandry's bound).

*Step 0 (distinct public seeds).* Good_P: all P values are distinct. Pr[not Good_P] <= N_fb^2 2^-257. On Good_P every
owner point of F3 has its own domain and tweak: chain points (P, o, k, j), key-commitment points (P, o), node points
(P, l, i), and digest points (P, o).

*Step 1 (the hidden set and the masked run).* At time t, S(t) holds:

- the chain point (P, o, k, j, c_j) whenever the owner value c_j is not yet public (below the signed digit if key o
  has signed, every position if it has not);
- the key-commitment point of a key whose chain ends are not yet public, and every node point whose input holds a
  value not yet public;
- for each key o that has not signed, the whole prefix set Pre_o = { digest inputs beginning P || o || R_fb || R_o }.

S(t) is a function of the setup data and of the release record (which keys have signed, with which digits); no call
writes it. The **masked run** answers every non-owner call at x in S(t) with R(x), from an independent uniform table
R sampled at setup, and every other call with H; the owner evaluates with H. Lemma H's hypotheses (`PROOF-E2.md` 5.2),
written out for this S(t) (revision 4, check 6 finding 2):

- **H1.** S_k = S(t_k) is a function of computational-basis registers: the setup data (every Der value, hence P, the
  owner chain values, key commitments, nodes and R_o, all fixed at setup in E_ideal) and the **release record** (for
  each key that has signed: its index, the signed intent, its digits). The release record is written only by the
  owner's classical signing steps, between calls; the intent it records is a classical message the adversary output
  and the owner measured. During call k these registers are read-only controls.
- **H2.** Pi_k decides "x in S(t_k)" from call k's input register (its domain, tweak and value fields) compared with
  those registers: a chain input is in S(t_k) iff its value field equals a hidden owner value at its tweak; a
  key-commitment or node input iff it equals an owner input that holds a value not yet public; a digest input iff it
  begins with the prefix P || byte(o) || R_fb || R_o of a key that has not signed. Pi_k does not read the response
  register.
- **H3.** The masked oracle at t_k is one controlled circuit, the same in every hybrid: it reads the same registers and
  the table R, sampled at setup in every hybrid; the owner's signing step is the same classical procedure, with H, in
  every hybrid.

Good_P is a function of the setup data, part of the classical randomness omega, so the projection works as in the QROM
note's Lemma H (multiply the per-omega inequality by 1_Good_P and apply Minkowski's inequality). Lemma H, projected on
Good_P, gives

    sqrt(Pr[Forge and Good_P]) <= sqrt(Pr_G[Forge and Good_P]) + 2 sum_k sqrt(mu_k),
    mu_k = Pr_G[Good_P and call k's measured input is in S(t_k)].

*Step 2 (Lemma F-L: hidden values stay uniform; proved in draft).* In the masked run, on Good_P, given the public
transcript up to t and the adversary-accessible registers, every owner value that is hidden at t (a chain value
c_j, a key commitment or node value whose input is hidden, a randomiser R_o of a key that has not signed) is uniform
on {0,1}^320. Reasons, as in the QROM note's Lemma L but without its event Good, which is not needed here:

1. at an owner point, non-owner calls get R, independent of everything;
2. at another point with the same tweak, a call gets H; for a fixed value a of the hidden input, the oracle at that
   tweak (H away from a, R at a) is a uniform function independent of a and of H(a);
3. a released value is H at an owner point whose own input stays hidden, and H's value at a point is independent of
   the point;
4. on Good_P each owner point has its own tweak, so no hidden value is the input of two owner points, and a release
   at one chain reveals nothing about another.

Induction over the releases gives the claim, and with it **mu_k <= 2^-320**: a call input of a given domain and tweak
lies in S(t_k) only if one 320-bit field of it equals one specific hidden value (for a key-commitment point, all 83
chain ends must match).

*Step 3 (the randomised target).* In the masked run nobody reads H on Pre_o before key o signs: the adversary and
validators get R there, and the owner first evaluates at signing (FB-R forbids any earlier owner evaluation on Pre_o,
self-tests included; 3.4, 4.5). The owner's input x_o = P || o || R_fb || R_o || I_s
is a function of the history, which is independent of H on Pre_o. Replacing d_o = H(x_o) by an independent uniform
value t_o sampled at setup, and keeping H everywhere else, therefore leaves the law of the masked run unchanged. This
is the randomised-target analysis: the claw of 4.4 needs the target function before the signature, and here the
target is a fresh uniform value tied to a prefix that was hidden until the message was fixed.

*Step 4 (marked search, Lemma S').* Domain D: every non-owner input of the four F3 domains, plus x_o. Target set
T(x), one element (lambda = 2^-320): the owner value at x's tweak (c_{j+1}; pkc[o]; the node value; t_o). Openings:
at setup for chain, key-commitment and node points and for digest points outside Pre_o; at key o's signing time for
the points of Pre_o, which the masked run answers from R before (S3''s segments); x_o is withdrawn at that time,
withdrawal processed first (S1'). T(x) is fixed at setup from rho (S4'), no advice depends on H at the open points
(S2'), and they are used only at open non-owner points (S3'). Hence, in the masked run,
Pr[some classical call at an open, non-withdrawn point returns its target] <= 8 (Q + 1)^2 2^-320.

*Step 5 (extraction; deterministic).* In the masked run on Good_P, Forge implies one of: **(M)** some validator call
at an open non-owner point returns its target; **(B_mask)** some hidden owner point x has R(x) equal to its owner
value. Take an accepted spend with key o*, intent I* and randomiser R*. By the index rule of 4.5, o* < 4, so every
tweak on the verification path (chains (P, o*, k, j), key commitment (P, o*), nodes (P, 1, o* >> 1) and (P, 2, 0)) is
one at which an owner value exists. (Revision 3's rule did not bound o*, and with o* >= 4 the path ends at node
tweaks without an owner value, a case this extraction did not cover; check 6, finding 1.)

1. *The path.* The climbed root equals R_fb. Take the lowest level whose computed value equals the owner value. If it
   is above the key level, the call there had an input different from the owner's (the level below differs), so it
   is a non-owner point that returned its target: (M). If the owner input is hidden and was called, its masked
   answer had to equal the owner value: B_mask.
2. *The key level.* If the computed chain ends differ from the owner's, the key-commitment call is at a non-owner
   point and returned pkc[o*]: (M). Otherwise every walked chain ends on the owner's chain end.
3. *Key o* signed before the evaluation, with intent I_s.* If the validator's digest equals d_o*, its input differs
   from x_o (I* != I_s by Forge), so it is an open non-owner digest point that returned t_o: (M). Otherwise, by the
   checksum lemma, some chain k has a forged digit below the signed digit (A4 (i)).
4. *A chain below its signed digit, or any chain of a key not yet signed.* The walk starts below every public value
   of the chain and ends on the owner's end. Take the first position where the walked value equals the owner value.
   If it is after the start, the call just before it was at a non-owner point and returned the next owner value:
   (M). If it is the start, the forged value is a hidden owner value, the validator's call there was masked, and
   either its answer equals the next owner value (B_mask) or the walk leaves the chain and must rejoin it later
   through (M). (A4 (ii) checks this case split exhaustively on a toy chain: 1,294 accepted walks.)

Pr[B_mask] <= (number of owner points) 2^-320, since R is independent of the owner values. Per leaf there are
4 x 83 x 15 chain points, 4 key-commitment points and 3 node points, 4,987 in all, so B_mask <= 4,987 N_fb 2^-320.
The digest prefix sets are not counted: their masked answers are given only before the key signs, when no target is
attached to them.

*Step 6.* Pr_G[Forge and Good_P] <= 8 (Q + 1)^2 2^-320 + B_mask; with mu_k <= 2^-320, the hybrid term is
2 Q 2^-160 (the **hiding term**); add Pr[not Good_P]. QED.

**Composition.** Theorem F bounds Adv_fb^Q in E_ideal; Lemma W carries it to real wallets inside the composed bound
of 3.3, where QW1/fbrnd is one of the hidden derivation domains. At Q = 2^128 it changes no printed digit of 3.3.

### 4.8 What is open in F3

- **Review.** Theorem F and Lemma F-L were checked once, by an AI agent (`PROOF-E2-CHECK6.md`): no break found under
  adaptive chosen messages, a forger-chosen randomiser, multi-target search over the population, the case where the
  forged chain start equals a hidden owner value, and the per-query criterion; one gap (the index rule, fixed in
  revision 4). No human and no external reviewer has examined Theorem F. It leans on Lemma H and Lemma S' of
  `PROOF-E2-QROM.md`, which an external reviewer examined in rounds 8 and 9, and through Lemma S' on Zhandry's
  bound as cited there.
- **The hidden-start case.** Step 5.4's case "the forged chain start equals a hidden owner value" is paid for by the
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
  address. A stateless recovery leaf is not specified (5.3, RC6).
- **Consensus.** Leaf version 0xC8 under D40, its validation budget, and D40 itself are specifications only.
- **NIST conformance.** NIST SP 800-208 section 8.1 forbids exporting private keying material of stateful
  hash-based keys; a seed backup is such an export. F3 under a backed-up root is not SP 800-208-conformant, and RC5
  and RC6 are our substitute for that rule.

## 5. (d) Recovery (new in revision 3)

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
A10 runs both effects with real SHAKE256 (the new key from public g_4; B equal for both births) and shows that the
alternative below (birth epoch in the label) blocks them.

### 5.2 Why a static backup cannot carry one-time state

The 32-word backup is the same before and after any number of signatures. A restore cannot tell from it which labels
were used, with which descriptors, or which F3 keys signed. The chain shows confirmed funding, registrations and
fallback spends, but not an address that was shown to a payer and not yet funded, nor a fallback signature that was
released and withheld. So no rule that reads only the backup and the chain can resume one-time state safely; and a
reserved recovery key bounds one recovery, not repeated restores from the same backup (the reviewer's point).
NIST SP 800-208 reaches the same conclusion for stateful hash-based keys: its section 8.1 requires the module to store
the incremented index in non-volatile storage before exporting a signature and forbids exporting private keying
material; its section 9.1 warns that two signatures under one one-time key allow forgeries.

### 5.3 Policy QW1-REC: one fail-closed policy for E2 and F3. Status: specification.

A **creation descriptor** D_alpha = (version, account, c, idx, cand, e_0, pcode, tier) holds the public parameters of
an address; it contains no secret.

- **RC1 (create once, never rebase).** A label (account, c, idx) receives at most one descriptor, ever, across all
  devices and restores. The descriptor is written to durable storage before the program is shown to anyone, and it is
  never edited: no new e_0, no new pcode, no new cand for a label that has, or may have, a descriptor.
- **RC2 (one creator per label range).** At any time at most one device may create addresses in a given (account, c)
  range; the assignment is part of that device's durable state. Devices that share a root have disjoint ranges or no
  creation right (watch-only, or signing for given descriptors only). RC2 is a rule about how the owner assigns
  ranges; that no unassigned device (a clone) acts anyway is the assumption A_dev, not part of RC2.
- **RC3 (a restored root never creates).** A wallet restored from the backup creates no address under the restored
  root. It rebuilds descriptors by scanning: for each label below a gap limit it computes the parts of the program that
  do not depend on the birth epoch once, then tries each e_0 from E2's activation height to the current height (a few
  hashes per candidate), and binds every label found on chain to its descriptor (kept in durable device storage, as in
  RC1; the backup holds none, 2.2). It spends found coins, by their own
  descriptors, to addresses of a **fresh root** (a new backup), and keeps scanning the old labels for late funds.
  Reason: a lost or cloned device may have used labels in ways the chain does not show, and the only way never to
  reuse a label is never to create under that root again.
- **RC4 (ambiguity fails closed).** If a label shows two or more programs on chain (two births), or a coin's
  descriptor cannot be determined uniquely, the wallet signs nothing for any coin of that label, through either path,
  and reports it. The coin is frozen; that is the price of not guessing.
- **RC5 (F3 state).** A signer uses fallback key o of an address only if its durable, non-rollback state records o as
  unused, and it records o as used in non-volatile storage before the signature leaves the device (the SP 800-208
  section 8.1 rule; a monotonic counter where the hardware has one). The private material is never exported in a form
  that carries no state, except the root backup, which RC6 handles. (Revision 3 added "a signer that may have been
  cloned counts as ambiguous". No device can tell that it was cloned, so that sentence was not a rule anyone can
  follow; revision 4 replaces it by the device assumption A_dev of 2.1, check 6 finding 7.)
- **RC6 (no fallback after a restore).** A restored or imported signer never uses an F3 key of any address that
  existed before the restore: the state of those keys is unknown (5.2). Coins of such addresses move by the delayed
  path while epochs remain (5.4). An address may also commit, beside F3, a **separately committed stateless recovery
  leaf** for this case; no such leaf is specified here. We know of no proved hash-only stateless scheme near 3.4 kB at
  this target; a SPHINCS+-style scheme at n = 40 would be much larger. The reviewer points to SHRINCS as exploring a
  compact stateful key with a larger stateless recovery; we have not read it, and the reviewer notes that it targets
  NIST category 1 and that its proof is unfinished. Without such a leaf, a pre-restore address whose epochs are
  exhausted is frozen.

**Revision 2's FB2 is withdrawn.** It mixed fail-closed wording ("must not sign") with risk reduction (restart at
o = 3, "lowers the risk ... without excluding it"); RC5 and RC6 replace it with one rule: no fallback signature without
known durable state.

*Alternative, not adopted (as in `PROOF-E2.md` revision 9).* Putting the birth parameters into the secret
derivation (t_alpha and the fallback labels derived from labels that include e_0 and pcode) makes a rebased address
an independent one at no on-chain cost (A10). It moves the fixing of t_alpha from setup to creation, so the AC proof
(Lemmas L', D and the candidate counting) would need an update; and it does not remove F3's state problem. Not done.

### 5.4 Is the delayed path safe for a restored wallet? Status: argued, not proved.

Under RC1 and RC3 the restored wallet spends a pre-restore address only with that address's own descriptor, so no
rebasing happens. What a lost device may have released and withheld is a release for some epoch e, made only after
epoch e's records were fixed (W2), and a release reveals keys of its own and earlier epochs only (Lemma K of
`PROOF-E2.md`). The restored wallet registers only in epochs that start after the restore, whose keys no earlier
release reveals. So the combined behaviour of the lost device (before the restore) and the restored wallet (after it)
is one owner following W0 to W10, if the lost device is no longer acting, which is clause 1 of A_dev (2.1). A live
clone cannot be observed by the restored wallet, so no rule of RC1 to RC6 can stop it; A_dev excludes it, and with a
live clone two devices act on one address and the theorems' single-owner model does not apply. RC4 covers only the
ambiguity the chain shows (two births of one label). This is an argument in one paragraph under A_dev, not a proof.

### 5.5 What the policy does not cover

Loss of the durable state itself (the signer dies with no state copy) is handled by RC6: fallback keys of that
signer's addresses are given up. Hardware faults that roll back non-volatile memory, and clones, are excluded by the
assumption A_dev, not handled by the policy. The scan
in RC3 can miss a funding that arrives after the scan; RC3 keeps scanning, and RC1 guarantees the label is never
recreated meanwhile.

## 6. (e) Ledger

### 6.1 The honest form

Theorems 1 and 1-Q bound BAD **and not Fork**; Fork has no bound. So the claim stays conditional:

> **128-bit cryptographic intent safety, conditional on authenticated-ledger and common-prefix assumptions.** If the
> final chain agrees with the signer's checked chain at the coin's address (no Fork), and Bitcoin's block-content
> binding holds, then a coin is spent with an unreleased intent with probability at most the composed bound of 3.3
> (which includes Adv_fb^Q).

### 6.2 What a network theorem would need

A statement Pr[BAD] <= B_comb(Q) + eps_cp + eps_ecl + eps_bind would need, each with explicit parameters:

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
at a height of the released epoch is the header of a block whose body was published before tau_g (its creation body),
and the final chain carries that body at that height. A header with no such body, or a final-chain body different
from it, is Fork(rho_g). This needs actual valid block bodies fixed, and published, before every relevant release.
(Revision 3 said "created", and `PROOF-E2.md` revision 9 allowed a body "kept private". A body that exists only in the
adversary's own registers, possibly never measured, is not a function of the public transcript, which the quantum
record search needs; check 6, finding 11. With "published", such a body gives a placeholder, hence Fork if the final
chain has a block there. This puts one more case inside Fork (a header the signer accepted whose body nobody honest
saw before the release); it does not narrow Fork.)

*Targets.* For an owner key (alpha, e), T*(alpha, e) is the set of commitments with ordinals below 6,553 in the
creation bodies at the heights of epoch e: the actual bodies, not the record contents that the signer's checked view
claims (the signer checks headers and its own record's inclusion, not every record). |T*(alpha, e)| <= N_e whatever
the bodies contain; a record input has at most 64 owner-key fields, so |T*(X)| <= 64 N_e, the count Theorem 1 already
uses. T*(X) is fixed once every owner key in X is exposed, so the record search of Theorem 1 runs against it unchanged
and no bound moves.

*Claims.* (a) A theft needs a record of epoch e in T* that matches a key hidden when its block was created: the record
event Theorem 1 bounds. (b) A false inclusion proof that the signer accepts (claiming the owner's record at (h_r, ord)
when the actual body holds something else) makes the owner's own spend name a commitment that is not the owner's, so
it fails V7. **"Only freezes" is an intent-safety statement only:** such a proof can still burn the attempt, its
epoch, and possibly the address's remaining epochs, or force the owner to the fallback; that is a liveness and cost
effect, outside Theorem 1 and not bounded here.

*Do not narrow Fork silently.* Fork keeps both header divergence and content-binding failure, and since revision 4
(with `PROOF-E2.md` revision 10) also an accepted header whose body was not published before the release. This
section stays a sketch; the version used by Theorem 1 is the main note's (proved in draft, checked once by an AI agent
in its revision 9 form).

**Content binding is a 256-bit assumption of Bitcoin itself.** A quantum second preimage of one node of an epoch-e
block found after the release would let an attacker present a different body under the same header; nodes that hold
the original body reject it, so this is a consensus failure for all of Bitcoin. The generic upper bound
8 (Q + 1)^2 N 2^-256 reaches one at 2^118.5 for N = 2^16 target nodes and at 2^114.5 for 2^24 (`proof_e2_e2e.out` E8).
These are **bound crossovers**: from there on the bound **fails to certify** the target. They are not demonstrated
attacks: a second preimage of one Merkle node does not by itself give a valid alternative block body (the replaced
subtree would have to parse as valid transactions). **Not certified; outside E2; part of the authenticated-ledger
assumption.**

## 7. (f) End-to-end status

| Component | Bound or status | What remains |
|---|---|---|
| E2 delayed path, D40, n_v = 40, single chain, AC (Theorem 1-Q') | proved in draft (`PROOF-E2-QROM.md`); round 9: **GO** for the theorem's own terms; 2^-24.529242 / 2^-16.530315 at 2^128 | human review |
| Classical Theorem 1 | proved in draft (`PROOF-E2.md`); round 9 GO; revision 9 (Lemma C with T*(X), DESC) checked once by an AI agent (check 6: counts and case split right); revision 10 (published creation bodies) unchecked | human review |
| Wallet root, backup, derivation (2) | specification; A_ent repaired (oracle independence, side information); QW1/fbrnd added | implementation, test vectors, A_ent on real devices; quantum side information open |
| Device assumption A_dev (2.1): no live clone, no rollback or copy of signing state | **assumption** (revision 4; no rule can enforce it); used by Theorem F and 5.4 | hardware with monotonic counters; owner procedure |
| Lemma W (3.1, 3.2) | proved in draft, with the four round-9 repairs; checked once by an AI agent (check 6: one false justification in step 4, replaced in revision 4 by a coupling; the inequality used is unchanged); rests on Ambainis-Hamburg-Unruh Theorem 3 as confirmed by the reviewer (we could not read it) | review; a reading of AHU 2019 Theorem 3 |
| Composed bound, s = k_in = 320, delta_R charged (3.3) | **2^-23.973593 (I), 2^-15.974477 (II)** at 2^128; max log2 B/Q -151.974 / -137.000; met | follows the items above |
| Composed bound, 256-bit seeds | **not met** (2^35 / 2^43 at 2^128; tweak: 2^3) | none: use 320-bit roots |
| Premise R (3.4) | proved in draft; failure delta_R <= N_T'^2 2^-257 (2^-185 / 2^-169), now charged | review |
| F3 revision 2 | **withdrawn**: chosen-message claw, about 2^106.7 to success, criterion broken from about 2^96 (4.4) | none |
| **F3 revision 3 (randomised, adopted; stateful)** | specification, with the index rule o < 4 (revision 4); **Theorem F proved in draft under RC5 and A_dev**: 2^-59.46 at 2^128, 2^-185 / 2^-169 at Q = 1, met; checked once by an AI agent, no break; 3,441 B, 931.00 vB per input, 1,043.50 vB per payment (hurry path) | external and human review of Theorem F and Lemma F-L; consensus rule for 0xC8 under D40; the published reductions (unread) |
| Recovery (5) | specification: QW1-REC, RC1 to RC6, fail closed; rebasing attack written and run (A10); checked once by an AI agent (RC1 to RC4 block the attack); clones excluded by assumption A_dev, not by a rule | implementation; a stateless recovery leaf (unspecified); 5.4 is an argument under A_dev, not a proof |
| Fallback F1 (stock ML-DSA keygen) | one key: undecided (the exact 2^126.15 conclusion is withdrawn); many keys: not met, qualitatively | not a candidate |
| Fallback F2 (ML-DSA, 40-byte keygen) | sketch; needs hedged signing (deterministic signing gives a public test of K); exception to K2; lattice | dropped from the candidates |
| Inner commitments | all 40 bytes and tweaked in F3; R_o 40 bytes; a 32-byte SHA256(pk) commitment is not allowed under D40 | the Anchor leaf, if kept, needs a 40-byte commitment |
| Format D40 | specification only; needs a new witness version and activation | consensus specification, implementation |
| Fork / common prefix | **assumption**; Poisson estimate (comparison only) below 2^-128 from M_T = 67 (10 %), 203 (25 %) | a network theorem with explicit constants |
| Eclipse of the signer | assumption; not computed | a price estimate |
| Record inclusion (Lemma IA, T*(X)) | sketch here; in `PROOF-E2.md` (Lemma C, 4.3) proved in draft, checked once (check 6); revision 10 defines a creation body as a published one (Fork gains the unpublished-body case) | review |
| Bitcoin content binding (SHA256d) | **assumption; the generic bound stops certifying at 2^118.5**; not an attack; Bitcoin-wide | outside E2 |
| Liveness (Theorem 2) | proved under h_b <= h_view + W; a false inclusion proof can burn attempts (6.4) | eps_lead, eps_cens bounds |
| Human review | none of the above | everything |

**Verdict.** For the hash components (E2's delayed path, Lemma W with 320-bit roots, premise R with delta_R charged,
and F3 revision 3 under Theorem F) the composed displayed bound meets the per-query criterion at both budgets:
2^-23.973593 (I) and 2^-15.974477 (II) at Q = 2^128, maximum of log2(B/Q) -151.974 and -137.000. End-to-end 128-bit
security is **still not established**: Theorem F, Lemma W and the recovery policy are drafts checked once by an AI
agent and by no human; F3 is a stateful scheme whose bound holds only under RC5 and the device assumption A_dev (no
undetected clone or rollback), and pre-restore fallback keys are given up; the ledger is an assumption, and Bitcoin's
own 256-bit content binding is not certified at this target; format D40 does not exist on any network.

**Suggested public status line (revision 4):** "E2's 40-byte delayed path has a conditional quantum proof draft, under
review, whose bound meets our 128-bit target; its stateful hash-based fallback, repaired after an attack, has a proof
draft that assumes signing devices cannot be cloned or rolled back. End-to-end 128-bit security is not yet
established."

## 8. Checks run, prior work and credit

### 8.1 Checks

- `proof_e2_e2e3.py` (new, `python3 -I`, standard library only): 20 of 20 checks; output `proof_e2_e2e3.out`.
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

- **The round-9 external reviewer** (summary in `REVIEW-R9.md`) found the chosen-message collision attack on F3
  revision 2 and proposed the randomiser repair with its costs; found the rebasing attack and the recovery invariants;
  gave the four Lemma W repairs (the A_ent counterexample, projected conditioning, restricted independence with an
  event class, delta_R) and recomputed the composed figures -23.973593 / -15.974477; corrected the ML-DSA query
  accounting and found the deterministic-signing tester for K; gave the Poisson labelling, the bound-crossover
  wording and the T*(X) route for Lemma IA. The reviewer also confirmed AHU 2019 Theorem 3 from an author-hosted copy.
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
