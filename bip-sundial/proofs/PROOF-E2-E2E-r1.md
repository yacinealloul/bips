# Sealed epochs (E2): end-to-end items (wallet derivation, fallback, ledger)

Status: revision 1 (2026-12-05), written by an AI agent. **No human cryptographer or Bitcoin Core developer has
reviewed this note, and no one else has checked it.** It answers the "End-to-end work" section of the round-8 external
review (`REVIEW-R8.md`) of `PROOF-E2.md` revision 6 and `PROOF-E2-QROM.md` revision 4. It does not edit either note.
A revision 7 of `PROOF-E2.md` is being written in parallel and points here for the seed analysis and for premise R of
its section 4.2 item 1.

Round 8's verdict, for context: for the theorem's own terms, "GO after the local corrections" (eleven items, answered
in the two notes, not here); end to end, "not established", because the wallet-KDF reduction, concrete fallback
security, inner commitment widths, authenticated record inclusion and the ledger assumptions were missing. This note
supplies a specification and an argument for each. Statuses: **proved in draft** (a proof is written here, checked by
no one), **sketch** (the argument's shape is given, steps are missing), **specification** (a design choice, nothing to
prove), **assumption** (stated, not provable), **not met**.

What this note claims (numbers from `proof_e2_e2e.py`, output `proof_e2_e2e.out`, 25 of 25 checks):

- **(a) Wallet root and derivation: specification.** A 40-byte root with at least 320 bits of min-entropy, a new
  versioned 32-word backup (not BIP-39) with a 28-bit checksum, and one derivation function that reads the root
  directly for every secret (no 256-bit intermediate), with domain separation and fixed-length labels (section 2).
- **(b) Lemma W, the derivation lemma: proved in draft (QROM and classical).** Seed-derived secrets can replace the
  independent uniform t_alpha of Theorems 1-Q / 1-Q' at the cost
  `Pr_real <= ( sqrt(Pr_ideal) + 2 Q sqrt(N_W 2^-s) )^2 + N_W^2 2^-(s+1)` (section 3). With the single-chain D40
  bound and s = 320: log2 of the composed bound at Q = 2^128 is **-24.13** (N_W = 2^32, budget I) and **-16.13**
  (N_W = 2^40, budget II), the per-query criterion is **met**; with s = 256 it is **not met** (the seed term alone is
  2^34 / 2^42 at Q = 2^128, and still 4 with a public wallet tweak).
- **(c) Fallback: the ML-DSA bottleneck is real; the recommended fix is a hash-based fallback, status sketch.**
  FIPS 204 key generation from a 32-byte seed misses the per-query criterion for any exposed, still-spendable key
  (the generic bound is 8 at Q = 2^128 for one key; reaches one at 2^110.5 with 2^32 keys). Recommended: a WOTS+
  fallback with n = 40 bytes, w = 16, four one-time keys per leaf, every inner commitment 40 bytes and tweaked; the
  hurry path costs **921.00 vB per input, 1,033.50 vB for one input and two D40 outputs** (section 4). Its security
  is a sketch: about 2^-59.4 at Q = 2^128 under a generic estimate, not a proof.
- **(d) Ledger: assumption, stated in its conditional form.** "128-bit cryptographic intent safety, conditional on
  authenticated-ledger and common-prefix assumptions." No wait tier reaches 2^-128 for Fork under Nakamoto's own
  estimate even against a 10 % attacker below M_T = 50; Bitcoin's 256-bit block-content binding has a generic quantum
  crossover of about 2^118.5. A forged record-inclusion proof shown to the signer causes, we argue, only a freeze
  (Lemma IA, sketch) (section 5).
- **(e) End to end: still not established** (section 6). For the hash components (E2 delayed path, Lemma W at
  s = 320, the WOTS+ fallback) the composed displayed bound meets the criterion at both budgets, but the fallback part
  is a sketch, Lemma W is unchecked, and the ledger is an assumption.

## 1. Notation and the criterion

`PROOF-E2.md` (revision 6) and `PROOF-E2-QROM.md` (revision 4) give the specification, the model, and the bounds used
here. SH(d, m, n) is the first n bytes of SHAKE256(byte(len(d)) || d || m). B_E2(Q) is the whole displayed bound of
Theorem 1-Q (SP) or 1-Q' (AC) for format D40 at n_v = 40, constants included, with Adv_fb^Q (the post-quantum leaves)
kept apart. Q counts every oracle call made by anyone other than the owner. Budget I: N_A = 2^32 addresses,
N_T' = 2^36 tree-hash evaluations, N_I = 2^40 intents; budget II: 2^40, 2^44, 2^44. N_W is the number of wallets; the
tables pair N_W = 2^32 with budget I and N_W = 2^40 with budget II, as the round-8 illustration did.

**Per-query criterion** (QROM note, section 6): a bound B meets 128 bits if B(Q) <= Q 2^-128 for every
1 <= Q <= 2^128. Every bound in this note is built from polynomials in Q with nonnegative coefficients by square roots,
sums, products and squares, so log2(B(Q)/Q) is convex in log2 Q and the criterion is decided at Q = 1 and Q = 2^128
(the argument of the QROM note, section 6; `proof_e2_e2e.out` E2 also checks convexity on a grid).

The single-chain AC row (the 190.82 vB deployment) is the one composed below: B_E2(2^128) = 2^-24.5292 (I) and
2^-16.5303 (II), crossovers 2^140.2646 and 2^136.2652 (E1 reproduces all six D40 rows to four decimals).

## 2. (a) Wallet root, backup and derivation (specification "QW1")

### 2.1 The root

- **R**: 40 bytes. **Assumption A_ent:** given everything public and every other wallet's root, R has min-entropy at
  least s = 320 bits. Roots of different wallets are independent. Lemma W is stated for uniform roots (s = 320); the
  remark after it covers min-entropy.
- **Generation:** R = SH("QW1/root", e_1 || e_2 || ..., 40) over at least two independent sources, for example 64
  bytes from the operating system and 64 bytes of raw output from the signer's hardware noise source, optionally
  dice. The total must carry 320 bits of min-entropy. **No single 256-bit generator state may produce R:** a NIST
  SP 800-90A DRBG has a security strength of at most 256 bits, and Linux's getrandom output comes from a ChaCha20
  generator with a 256-bit key; a root drawn from one such state has at most 256 bits of entropy, and the generator
  state becomes the multi-target search space (sqrt(2^256 / N_W)), whatever the root's length. A_ent cannot be checked
  from outputs; it is an assumption on the device.
- **Not BIP-39.** BIP-39 mnemonics carry 128 to 256 bits of entropy; PBKDF2's 512-bit output adds none. The BIP-32
  path through a 256-bit key and chain code is not used for E2 secrets.

### 2.2 Backup encoding

| Format | Content | Length | Checksum |
|---|---|---|---|
| **QW1-32 (v1, default)** | version 1 (4 bits), then R (320 bits), then the checksum (28 bits): 352 bits | **32 words** of 11 bits | first 28 bits of SH("QW1/backup", m, 4), m = byte(1), 16 zero bytes, R |
| QW1-44 (v2, tweak mode) | version 2 (4 bits), R (320), u (128), checksum (32): 484 bits | 44 words | first 32 bits of SH("QW1/backup", m, 4), m = byte(2), u, R |
| QW1 machine form (v1 only) | bech32m (BIP-350), human-readable part "qw", data = byte(1) then R | 75 characters | bech32m's 6-character code |

(m is the concatenation of the listed fields.)

- The words are indices into a 2048-word list. Reusing the BIP-39 English list as an alphabet is allowed; the
  algorithm is not BIP-39 (no PBKDF2, a different checksum, and 32 or 44 words is not a BIP-39 length, so a BIP-39
  tool rejects the backup instead of deriving a wrong wallet).
- The checksum is a hash, so it detects a random error with probability 1 - 2^-28 (v1) or 1 - 2^-32 (v2), with no
  guaranteed class of errors. E5 round-trips 600 roots with real SHAKE256 and finds no undetected error among 90,583
  single-word substitutions and adjacent swaps (a sample, not a guarantee). bech32m's guarantee (any error in at
  most 4 characters, for strings up to 90 characters) applies to the 75-character v1 machine form only.
- **v1 has no passphrase.** A passphrase would add no counted entropy and a field to every derivation input; it is
  left out of this version.

### 2.3 The derivation function

    Der(d, lambda) = SH(d, byte(ver) || u (16) || R (40) || lambda, out_len(d)),   d in the set D_QW1 below,

with ver the backup version, u = 16 zero bytes in v1 and the stored public tweak in v2, and lambda a label of fixed
length per domain d.

| Domain d | Label lambda (fixed length) | Output | Use |
|---|---|---|---|
| QW1/e2addr | le32(account), byte(c), le32(idx): 9 bytes | 40 | t_alpha (n_v = 40) |
| QW1/fbpub | account, c, idx, le32(cand): 13 bytes | 32 | public seed P of the fallback leaf (section 4.4) |
| QW1/fbsk | account, c, idx, cand, byte(o), le16(k): 16 bytes | 40 | fallback one-time key o, chain k |
| QW1/mldsa | account, c, idx, cand: 13 bytes | 40 | only if the ML-DSA variant F2 is used (4.3) |
| QW1/backup | none | 4 | checksum (2.2) |

Every derivation input is 68 to 82 bytes, one Keccak-f call (E6). One test vector: R = bytes 00..27, v1, account 0,
c 0, idx 0 gives t_alpha = bce5f2e9...0734f15a (full value in `proof_e2_e2e.out` E6).

Rules:

- **K1 (one reader).** R is read only by Der. Nothing else hashes, stores in a hot device, or exports R or a function
  of R computed outside D_QW1. No "fingerprint" of R: if software needs a wallet identifier it is random, or a Der
  output (which Lemma W then covers).
- **K2 (no short intermediate).** Every secret is one Der call from R. No intermediate secret seed shorter than
  320 bits exists. This withdraws, for E2, `spec.md` 10.1, which splits a 64-byte account value into two 32-byte
  seeds (kseed, fseed): each half is a 256-bit intermediate and the multi-target search space of everything below it.
- **K3 (distinct labels).** A label of a domain names one value of one purpose. Under W9 a discarded tree candidate is
  replaced by the next cand value, never by a reused label.
- **K4 (domain separation).** Every SHAKE256 input evaluated by the wallet, the signer, validators or relays either
  uses the SH framing with a domain outside D_QW1, or has a length that no D_QW1 input has. The framings are
  prefix-free (E6), so SH inputs of different domains never coincide. The recommended fallback (4.4) uses SH framing
  throughout. FIPS 204's raw SHAKE256 inputs (for example the 34-byte key-generation input) matter only if the ML-DSA
  variant is used; the 34-byte case is excluded by length (E6), and message-dependent ones must be checked against
  the D_QW1 lengths in that variant's specification.
- **K5 (tweak).** In v2, u is 16 random bytes drawn independently of R and stored in the backup. **u = H(R) is not
  allowed:** a public function of R common to all wallets is exactly a fingerprint against which one guess of R is
  tested against every wallet at once (the round-8 reviewer's point), so it gives no separation.
- **W6' (replaces W6 for E2 addresses).** Roots follow 2.1 and 2.2. 24-word BIP-39 seeds (256 bits) are no longer
  enough for an E2 address that claims 128 bits (Lemma W, 3.3).

### 2.4 What the tweak buys

Without a tweak, one guess x of R is tested against every wallet's public derived data, so the search is
multi-target: about sqrt(2^s / N_W) (2^112 / 2^108 at 256 bits and 2^32 / 2^40 wallets; 2^144 / 2^140 at 320 bits).
With independent tweaks, a guess carries one u and can match only wallets with that u, so the target count is the
largest tweak multiplicity, 1 except with probability about N_W^2 2^-129. At s = 256 that still leaves the seed term
at 4 at Q = 2^128 (E3): a tweak does not rescue 256 bits under the per-query criterion. At s = 320 the term is
negligible either way. **Recommendation: v1 (320 bits, no tweak) as the default**; v2 adds margin at the price of a
44-word backup.

## 3. (b) Lemma W: from seed-derived values to the independent-uniform experiment

### 3.1 Statement. Status: proved in draft (QROM and classical), checked by no one.

Setting. N_W wallets; wallet w has root R_w and tweak u_w (all zero in v1; independent uniform 16 bytes in v2). Roots
are independent and uniform on {0,1}^s and independent of the tweaks. The honest population (wallets and signers)
follows K1 to K4 and the wallet rules W0 to W10 of `PROOF-E2.md`, with every owner secret and every piece of
post-quantum leaf data defined as a Der value. Validators and relays follow consensus. The adversary is the quantum
adversary of `PROOF-E2.md` 2.3 and makes q_D <= Q oracle calls (a parallel batch of k inputs counts as k calls).

- **Real experiment E_real:** the E2 experiment with these derived values, one random oracle H for everyone.
- **Ideal experiment E_ideal:** the same, except that every Der value (each wallet w, domain d, label lambda) is
  replaced by an independent uniform string of length out_len(d), drawn once and independent of the oracle. This is
  the hypothesis of Theorems 1-Q and 1-Q' ("the t_alpha are independent uniform n-bit strings") and the "fresh
  per-address leaf data" of W9.

**Lemma W.** For every event E of the run (in particular BAD and not Fork):

    Pr_real[E] <= ( sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed) )^2 + delta_seed            (quantum)
    Pr_real[E] <= Pr_ideal[E] + q_D eps_seed + delta_seed                                  (classical calls only)

    v1:  eps_seed = N_W 2^-s,                         delta_seed = N_W^2 2^-(s+1)
    v2:  eps_seed = (1 + N_W^2 2^-129) 2^-s,          delta_seed = N_W^2 2^-(s+129)

(v2's eps_seed carries a further factor at most 1 + 2^-200 from the conditioning in step 0, omitted in the numbers.)

### 3.2 Proof

**Step 0 (distinct roots).** Let E_1 be E_real with the pairs (u_w, R_w) conditioned to be pairwise distinct. Two
pairs are equal with probability at most 2^-s (v1) or 2^-(s+128) (v2), so the statistical distance is at most
delta_seed. In E_1, K3 and distinct pairs make all honest derivation inputs pairwise distinct.

**Step 1 (only the adversary calls the oracle).** Rewrite E_1 as an oracle algorithm A whose input z holds the whole
function H, all honest randomness, the roots and the tweaks. Honest parties (owner, signers, validators, relays)
evaluate hashes classically from z; the only oracle calls are the adversary's q_D calls. Since honest evaluations are
classical and agree with H, this is the same experiment.

**Step 2 (one-way to hiding).** Let S be the set of SH inputs in a D_QW1 domain whose (u, R) fields equal
(u_w, R_w) for some wallet w (all labels, used or not). Let G equal H outside S and be an independent uniform function
on S. A^H(z) is E_1. In A^G(z), the adversary's oracle is G while honest parties still read H from z. The one-way to
hiding lemma of Ambainis, Hamburg and Unruh (CRYPTO 2019, "Quantum security proofs using semi-classical oracles",
Theorem 3; the lemma goes back to Unruh, "Revocable quantum timed-release encryption", EUROCRYPT 2014) gives

    | sqrt(P_left) - sqrt(P_right) | <= 2 q_D sqrt(P_guess),

where P_left = Pr[E] in A^H, P_right = Pr[E] in A^G, and P_guess is the probability that, running A^G(z) up to a
uniformly chosen adversary call and measuring that call's input, the outcome lies in S. (A is not unitary and z is
arbitrary; the theorem allows both.) Two features are used that, as we read it, Theorem 3 states: the square-root
form, and P_guess measured in the run with G instead of H. A check of this reading against the paper is owed.

**Step 3 (P_guess <= eps_seed).** In the G-run, the adversary's view up to any call is independent of the root values:

- G is, for every fixed S, a uniformly random function, hence independent of S.
- Honest derivation values are H at distinct points of S (step 0): independent uniform strings whatever the points
  are, independent of G and of everything else in z.
- Every other honest evaluation is at a point outside every D_QW1 domain (K4), where G = H, and H there is independent
  of H on S and of the roots. Honest parties read R only through Der (K1).

So the view is a function of G, honest randomness, the iid derivation values, H outside the D_QW1 domains, and the
tweaks, none of which depend on (R_w). Conditioned on the tweaks and on step 0's distinctness, each R_w is still
uniform on {0,1}^s (the conditional law of the roots is invariant under applying one permutation of {0,1}^s to all of
them). A measured input x lies in S only if x is in a D_QW1 domain and its root field equals R_w for some w whose
tweak equals x's tweak field. Hence Pr[x in S | view] <= mult(u(x)) 2^-s, where mult(u) is the number of wallets with
tweak u. In v1 mult = N_W. In v2 the adversary sees the tweaks and may pick the most common one; mult_max - 1 is at
most the number of wallet pairs with equal tweaks, whose expectation is at most N_W^2 2^-129.

**Step 4 (the G-run is the ideal experiment).** In A^G(z), the adversary and every honest non-derivation evaluation
see one random function (G), and the honest derivation values are independent uniform strings independent of G. This
is E_ideal, and its distribution no longer depends on the roots, so P_right = Pr_ideal[E].

**Step 5.** Pr_real[E] <= Pr_1[E] + delta_seed, and sqrt(Pr_1[E]) <= sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed).
Squaring gives the quantum form. For classical adversaries, A^H and A^G are identical until the adversary queries a
point of S, which by step 3 happens with probability at most q_D eps_seed (union over calls). QED.

**What the lemma covers, item by item (the reviewer's list).** Shared seed across children: S holds every label of
every root, so one hybrid replaces all children at once. Adaptive creation: the ideal table is drawn for every label
up front; the owner's later choices (which index to create, e_0, P) read no hidden value (W10), so they act on the
ideal table exactly as in Theorem 1-Q'. Distinct labels: K3. Public fallback data from the same root: the public seed P
is a Der value; in the ideal run it is an independent uniform string, and in the real run its testability against a
guessed root is exactly what the term 2 q_D sqrt(eps_seed) pays for. Domain separation: K4. Seed collisions:
delta_seed. Query accounting: only the adversary's calls are counted (q_D <= Q); honest evaluations are classical and
free; a parallel batch is counted by its size.

**Remark (min-entropy).** If each root only has min-entropy k >= s given the others, step 3's symmetry argument is
not available. Without conditioning on distinctness, P_guess <= delta + N_W 2^-k / (1 - delta) with
delta = N_W^2 2^-(k+1), and the right-world distance gains another delta. Status: sketch.

**Not covered.** Side channels, fault attacks, a broken entropy source (A_ent), implementation bugs, and the
hardware's own key storage.

### 3.3 Composition with Theorem 1-Q' and the numbers

E_ideal satisfies the hypotheses of Theorem 1-Q' (AC: t_alpha, B_alpha and Lambda fixed at setup from the ideal table;
W9's fresh leaf data), so Pr_ideal[BAD and not Fork] <= B_E2(Q) + Adv_fb^Q. With q_D <= Q:

    Pr_real[BAD and not Fork] <= ( sqrt( B_E2(Q) + Adv_fb^Q ) + 2 Q sqrt(eps_seed) )^2 + delta_seed.

Single-chain D40, AC, Adv_fb^Q set apart (`proof_e2_e2e.out` E2):

| Root | Wallets (budget) | Bound at Q = 2^128 | Crossover of the displayed bound | max log2(B/Q) | Verdict |
|---|---|---|---|---|---|
| s = 320, v1 | 2^32 (I) | **2^-24.1256** | 2^140.0628 | -152.1 | met |
| s = 320, v1 | 2^40 (II) | **2^-16.1265** | 2^136.0632 | -137.0 | met |
| s = 320, v2 | 2^32 / 2^40 | 2^-24.5292 / 2^-16.5303 (= B_E2) | 2^140.2646 / 2^136.2652 | -152.5 / -137.0 | met |
| s = 256, v1 | 2^32 / 2^40 | 2^34.0 / 2^42.0 | 2^111.0 / 2^107.0 | -94.0 / -86.0 | **not met** |
| s = 256, v2 | 2^32 / 2^40 | 2^2.0 / 2^2.0 | 2^127.0 / 2^127.0 | -126.0 / -126.0 | **not met** |

The two bold figures match the round-8 illustration (about -24.13 and -16.13). The seed term alone meets the
criterion exactly when s >= 258 + log2 N_W (E3; the round-8 form s >= 256 + log2 N_W + log2 c with c = 4): 290 bits
at 2^32 wallets, 298 at 2^40, so 320 bits leaves 30 and 22 bits of margin. delta_seed is 2^-241 at s = 320 and 2^40 wallets.

Classical Theorem 1 composes the same way: eps_cl + q N_W 2^-s + N_W^2 2^-(s+1), which is 2^-152.0 at q = 2^128,
s = 320 and N_W = 2^40, and 2^-88.0 at s = 256 (E4).

### 3.4 Premise R of `PROOF-E2.md` 4.2 item 1, discharged for seed-derived wallets. Status: proved in draft.

Premise R (revision 7 of that note) asks that every candidate root input a wallet evaluates under W9 be fresh: no
other candidate of any wallet has the same input, and no non-owner party evaluated it first. With the fallback leaf of
section 4.4, a candidate's root input is (0xC8, P || R_fb), where P is the candidate's 32-byte public seed. In
E_ideal the P values are independent uniform strings, so:

- two candidates in the whole population have equal root inputs with probability at most N_T'^2 2^-257
  (2^-185 at budget I, 2^-169 at budget II);
- a classical non-owner call evaluates a given candidate's root input before the owner, while P is unpublished, with
  probability at most N_T' 2^-256 per call (2^-212 at budget II); in the quantum theorems B is fixed at setup, before
  the adversary's first call, so this clause does not arise there.

Both are below the criterion (E4). Lemma W carries the statement to the real wallets at the cost of 3.1. The entropy
minimum alone (W6) did not give this, as round 8 item 5 said: distinctness comes from the derivation's structure
(K1 to K3) plus the root's entropy, through Lemma W.

## 4. (c) Fallback leaves

### 4.1 Which fallback keys are targets

A fallback key is a target only while its public data are known **and** it still guards coins. Under B the tree
commits to the key through a hash, so a key whose leaf was never spent exposes nothing but that commitment. Targets
are therefore (i) the commitments themselves (a second preimage under the tree, the tree term (d) of the QROM
note, which is why the commitment must be 40 bytes wide), and (ii) keys whose public key or signatures are public
while coins remain behind them: reused keys, keys of a fallback spend still in the mempool, and keys of a fallback
spend that did not confirm.

### 4.2 The ML-DSA key-generation bottleneck (observation credited to the round-8 reviewer)

FIPS 204 (ML-DSA, 2024), Algorithm 1 (ML-DSA.KeyGen) draws a 32-byte seed xi; Algorithm 6 (ML-DSA.KeyGen_internal)
computes (rho, rho', K) = H(xi || IntegerToBytes(k, 1) || IntegerToBytes(l, 1), 128), and rho is part of the public
key. A guess of xi is therefore tested against every exposed rho, and finding xi gives the whole secret key. The
generic bound for this search is 8 (Q + 1)^2 N_pk 2^-256 (E7):

| Exposed, still-spendable keys N_pk | Bound reaches one at | Value at Q = 2^128 |
|---|---|---|
| 1 | 2^126.5 | 2^3 |
| 2^20 | 2^116.5 | 2^23 |
| 2^32 | 2^110.5 | 2^35 |
| 2^40 | 2^106.5 | 2^43 |

Deriving xi from a 320-bit root does not help: xi is a 256-bit intermediate (K2). This is not a weakness in NIST's
own terms (ML-DSA-87 is category 5, defined against AES-256 key search, itself a 2^128-iteration Grover search); it
fails our stricter per-query criterion, with constants, and badly with many exposed keys sharing one key-generation
function. It bounds Adv_fb^Q, not E2's own terms.

### 4.3 Options

- **F1. Stock ML-DSA key generation, each key revealed once and the coin moved at once.** Shrinks the target set to
  keys in flight, but even one key misses the criterion (factor 8 at 2^128), and the fallback becomes lattice-based.
  **Not met; not recommended.**
- **F2. ML-DSA with a 40-byte key-generation seed, stock verifier.** seed40 = Der("QW1/mldsa", ...);
  rho = SH("QFB/mldsa/rho", seed40, 32), rho' = SH("QFB/mldsa/rhop", seed40, 64), K = SH("QFB/mldsa/K", seed40, 32),
  then KeyGen_internal from its second step on. The verifier sees only (rho, t1), so it accepts these keys; rho is
  now independent of the secret, and a test needs seed40 (320 bits) or rho' (512): crossover 2^142.5 / 2^138.5 at
  2^32 / 2^40 exposed keys. This is not FIPS 204-conformant key generation. K stays 32 bytes (the format fixes it);
  we know of no public test for K, but have not proved there is none. Lattice security (MLWE, SelfTargetMSIS) is an
  extra assumption, so "hash-only" would no longer describe the fallback. Cost: about 1,868.5 vB per input (the
  project's 1,864.5 vB ML-DSA-87 figure plus 2 vB for a 40-byte commitment and 2 vB for a 40-byte path node; not
  re-serialised). **Status: sketch.**
- **F3. WOTS+ with 40-byte values under the D40 tree (recommended).** Hash-only, every value and commitment 320 bits,
  every hash tweaked. Specified in 4.4. **Status: specification; security sketch (4.6).**

Why not a standard set: FIPS 205 (SLH-DSA) and NIST SP 800-208 (LMS, XMSS) approve n = 16, 24 or 32 bytes only.
RFC 8391 (XMSS) also defines n = 64 sets, but with trees of height at least 10 and about 131 chains (w = 16), roughly
twice F3's bytes. F3 is therefore a new parameter set, not a standard one.

### 4.4 Specification of F3 (WOTS40, leaf version 0xC8 in its 40-byte profile)

Per address alpha (candidate cand), all from Der (section 2.3):

```
P          = Der("QW1/fbpub", account, c, idx, cand)                 32 bytes, public once the leaf is spent
x[o][k]    = Der("QW1/fbsk",  account, c, idx, cand, o, k)            40 bytes, o < 4 (one-time keys), k < 83
chain      F(o, k, j, v) = SH("QFB/chain", P || byte(o) || le16(k) || byte(j) || v, 40)      step j -> j+1, j < 15
y[o][k]    = 15 steps of F from x[o][k]
pkc[o]     = SH("QFB/pk",   P || byte(o) || y[o][0] || ... || y[o][82], 40)
node(l, i) = SH("QFB/node", P || byte(l) || byte(i) || left || right, 40)        h = 2: two levels
R_fb       = node(2, 0) over node(1, 0) = (pkc[0], pkc[1]) and node(1, 1) = (pkc[2], pkc[3])
S_fb       = P (32) || R_fb (40)                                       the leaf script, 72 bytes
B          = Leaf40(0xC8, S_fb)                                        the subtree is this one leaf; sigma = B[0:16]
digest     d[o] = SH("QFB/msg", P || byte(o) || R_fb || I, 40)          I = SH("SE2/intent", T, 64), ladder flag 0x00
digits     80 base-16 digits of d[o], then a 3-digit base-16 checksum of sum(15 - digit) (as in RFC 8391)
signature  byte(o) || 83 chain values at the digit positions (40 B each) || 2 path nodes (40 B each)   3,401 bytes
witness    [ signature , S_fb , control ]   control = control byte || Leaf40(0xC6, S_alpha) (40 B)
```

Validation (a D40 rule for leaf version 0xC8): parse; walk each chain from its digit to position 15; compute pkc[o];
climb the two path nodes to a root and require it to equal R_fb from S_fb; require
Branch40(Leaf40(0xC8, S_fb), node) to equal the program. Every chain input is 86 bytes (one Keccak-f); verification
costs at most 1,276 Keccak-f calls, close to the E2 hash path's own worst case of S_max = 1,024 chain steps (E7).

**Wallet and signer rules.**

- **FB1 (hurry path).** The fallback is used only when the delayed path cannot serve: no epochs left at the address,
  an attempt frozen too late to retry, a value above the address's tier cap, or an emergency. It is not the default
  spending path, and the cost headline of `PROOF-E2.md` excludes it.
- **FB2 (one signature per one-time key).** Key o signs one digest, ever. A fee bump signs a new transaction with the
  next key (at most three bumps) or uses child-pays-for-parent. The signer stores the next unused o. After a restore
  from backup the signer cannot know whether an earlier device signed with key 0; it must scan the chain and mempool
  for earlier fallback spends of the coin and, if it cannot rule them out, start at o = 3. **This state problem is
  open:** a lost counter followed by two signatures with one key breaks that key.
- **FB3 (move once).** A fallback transaction moves the whole coin to fresh addresses; the leaf is never relied on
  after one of its transactions confirms.
- **FB4.** Each address has its own fallback leaf (W7) with its own P; no key is shared across addresses.

**Inner commitments: widths and tweaks.**

| Value | Width | Tweak / separation |
|---|---|---|
| chain values x, y and signature values | 40 B | P, o, k, j, domain QFB/chain |
| one-time public key commitment pkc[o] | 40 B | P, o, domain QFB/pk |
| tree nodes and R_fb | 40 B | P, level, index, domain QFB/node |
| message digest d[o] | 40 B | P, o, R_fb, domain QFB/msg; it hashes the 64-byte E2 intent |
| leaf hash Leaf40(0xC8, S_fb) and Branch40, the program | 40 B | leaf version, sorted pair (`PROOF-E2.md` 1.5.2) |
| public seed P | 32 B | public, independent uniform in E_ideal; two equal with probability N^2 2^-257 |
| for comparison: the Anchor leaf's SHA256(pk) | 32 B | **not allowed under D40**: a 256-bit commitment reopens the 2^110.5 tree search; it must become a 40-byte SH commitment |

### 4.5 On-chain cost of the hurry path (marked: fallback, not the default)

Conventions of `vault_fix_costs.py`: per input 41 vB plus witness / 4; 2 D40 outputs at 51 vB each; 10.5 vB overhead.

| Fallback leaf | Signature | Input (vB) | 1 input, 2 D40 outputs (vB) | Verification (Keccak-f) |
|---|---|---|---|---|
| **F3, w = 16, h = 2 (recommended)** | 3,401 B | **921.00** | **1,033.50** | <= 1,276 |
| F3, w = 16, h = 0 (one key, fee bumps by CPFP only) | 3,320 B | 900.75 | 1,013.25 | <= 1,274 |
| F3, w = 256, h = 2 (smaller, about 8 times the hashing) | 1,761 B | 511.00 | 623.50 | <= 10,729 |
| F2, ML-DSA-87 with 40-byte keygen (lattice) | 4,627 B + 2,592 B key | about 1,868.5 | about 1,981 | not counted |
| for reference: E2 delayed path, D40 single chain | | 64.25 | 190.82 (with batch-100 registration) | about 1,030 |
| for reference: P2TR key path (not post-quantum) | | 57.50 | 154.00 | |

w = 16 is recommended because its worst-case hashing per input stays near the delayed path's; w = 256 halves the
bytes at about 8.4 times the hashing, a trade that a consensus validation budget would have to allow. The choice is
open.

### 4.6 Security of F3. Status: sketch.

A forgery on a new transaction must do one of:

1. produce a chain value below a signed digit for some chain: a preimage of F at a tweak (P, o, k, j) where only the
   output is public (the checksum forces at least one such chain for any new digest);
2. produce a different key, path or leaf under a published commitment: a second preimage of QFB/pk, QFB/node,
   Leaf40 or Branch40;
3. produce a different intent with the same digest d[o]: a second preimage of QFB/msg at a target that names P and o.

With a tweak unique per target (outside equal public seeds, N^2 2^-257), one oracle call tests one target, so the
multi-target factor disappears. The generic estimate, three properties at 8 (Q + 1)^2 2^-320 each, is

    Adv_fb^Q (sketch) <= 24 (Q + 1)^2 2^-320 + N_fb^2 2^-257:   2^-59.4 at Q = 2^128;   2^-169 at Q = 1 (N_fb = 2^44).

The secret chain starts are independent uniform values in E_ideal, so no pseudorandom-function assumption enters
beyond the random oracle. **What is missing:** a QROM reduction for this exact scheme. Published reductions cover
related constructions: W-OTS+ (Hülsing, AFRICACRYPT 2013), tweaked hashing against multi-target attacks (Hülsing,
Rijneveld and Song, PKC 2016), the SPHINCS+ framework (Bernstein, Hülsing, Kölbl, Niederhagen, Rijneveld and Schwabe,
CCS 2019) and its tight proof (Hülsing and Kudinov, ASIACRYPT 2022). None is re-derived here for n = 40, w = 16,
h = 2, and the constant 24 is our estimate. The tree hashes of the D40 output (Leaf40, Branch40) are already counted in
B_E2's tree term only if N_T' includes the fallback leaves' Leaf40 evaluations, which it does (one per candidate).

## 5. (d) Ledger

### 5.1 The honest form

Theorems 1 and 1-Q bound BAD **and not Fork**. Fork has no bound, and no bound below 2^-128 exists at E2's wait tiers
under any honest-majority analysis with a non-trivial attacker (5.3). So the claim stays conditional:

> **128-bit cryptographic intent safety, conditional on authenticated-ledger and common-prefix assumptions.** If the
> final chain agrees with the signer's checked chain at the coin's address (no Fork), and Bitcoin's block-content
> binding holds, then a coin is spent with an unreleased intent with probability at most the composed bound of 3.3
> plus Adv_fb^Q.

### 5.2 What a network theorem would need

A statement of the form Pr[BAD] <= B_comb(Q) + Adv_fb^Q + eps_cp + eps_ecl + eps_bind would need, each with explicit
parameters:

- **eps_cp(M_T):** common prefix at depth M_T + 1: the probability that the final chain differs from an honest node's
  chain below its tip minus M_T. Needs the adversary's hash-rate share, the network delay bound Delta, the block-time
  distribution and difficulty adjustment. Known results give errors decaying exponentially in the depth: Garay,
  Kiayias and Leonardos (EUROCRYPT 2015); Pass, Seeman and shelat (EUROCRYPT 2017); Gaži, Kiayias and Russell
  (CCS 2020, tight consistency bounds); Dembo, Kannan, Tas, Tse, Viswanath, Wang and Zeitouni (CCS 2020); Guo and
  Ren (AFT 2022). We have not evaluated their constants at E2's depths (4 to 101 blocks); Nakamoto's simpler
  estimate (5.3) already shows the order of magnitude.
- **eps_ecl:** the probability that the signer's view is not a prefix of an honest view despite the header rule of
  W2 (an eclipse; Heilman, Kendler, Zohar and Goldberg, USENIX Security 2015 show such attacks on the peer-to-peer
  layer). Its price is at least mining M_T + 1 blocks at full difficulty; not computed.
- **eps_bind(Q):** failure of Bitcoin's block-content binding (5.4).
- For liveness (Theorem 2) only: **eps_lead(W)** = Pr[h_b > h_view + W] (the final chain more than W blocks above what
  the wallet sees at broadcast), **eps_cens(C)** (a fee-competitive transaction not included within C blocks), and
  Delta.

### 5.3 Numbers: Nakamoto's estimate at the wait tiers

Probability that an attacker with the given hash-rate share catches up from z = M_T + 1 blocks behind, by the formula
of the Bitcoin white paper (Nakamoto 2008, section 11; an estimate in his model, without delay or selfish strategies;
Grunspan and Pérez-Marco, "Double spend races", 2018, give exact forms) (E8):

| Attacker share | M_T = 3 | 6 | 20 | 50 | 100 |
|---|---|---|---|---|---|
| 10 % | 2^-8.2 | 2^-13.9 | 2^-40.5 | 2^-97.1 | 2^-191.6 |
| 25 % | 2^-3.0 | 2^-5.0 | 2^-13.8 | 2^-32.6 | 2^-63.8 |
| 30 % | 2^-2.1 | 2^-3.3 | 2^-9.1 | 2^-21.1 | 2^-41.0 |

The tiers are economic (value caps, `vault_record_fixes.md` 4.1), not cryptographic. That is why Fork stays an
assumption.

### 5.4 The signer's record-inclusion proof and Bitcoin's content binding

The signer checks (W2) that the record is at (h_r, ord). The path from the record to proof of work is entirely
256-bit SHA256d: record in the annex -> wtxid -> witness Merkle tree -> the coinbase's witness commitment (BIP-141)
-> coinbase txid -> txid Merkle tree -> the header's Merkle root -> headers. Two known weaknesses of that tree apply
to proofs: the duplicate-element mutation (CVE-2012-2459) and the 64-byte-transaction ambiguity (an inner node read
as a transaction; Lerner, "Leaf-node weakness in Bitcoin Merkle tree design", 2018; the Consensus Cleanup proposal,
BIP 54, would make 64-byte transactions invalid). **Signer rules:** also check the coinbase's inclusion proof (it fixes
the tree depth), reject 64-byte transactions in a proof, and check the witness-commitment path.

**Lemma IA (a false inclusion proof only freezes). Status: sketch.** Assume (i) the headers of the signer's view are a
prefix of the final chain up to its tip (no header-level Fork, no eclipse) and (ii) Bitcoin's content binding holds:
the bodies of those blocks in the final chain are the ones their headers committed to when mined. Then a false
inclusion proof accepted by the signer causes at most a freeze of that attempt. Reason: the release happens at a tip
t >= (e + 1) P + M_T - 1, so every block of epoch e is already in the final chain with its body fixed. A theft needs a
record of epoch e that matches a key hidden when the record was mined, which is the hash event Theorem 1 already
bounds; if the claimed record is absent, the owner's spend fails V7 and the attempt dies. Theorem 1's proof should use
the view's record contents only for liveness; **that has to be re-checked line by line in `PROOF-E2.md` 4.1 to 4.3
before Fork can be narrowed to header divergence plus a content-binding failure.**

**Content binding is a 256-bit assumption of Bitcoin itself.** A quantum second preimage of one node of an epoch-e
block, found after the release, would let an attacker offer a different body (with a theft record) under the same
header. Nodes that already hold the original body reject it, so this is a consensus failure for all of Bitcoin, not
only E2. Its generic bound 8 (Q + 1)^2 N 2^-256 reaches one at 2^118.5 for N = 2^16 target nodes and at 2^114.5 for
2^24 (E8). The per-query criterion has no time limit, so the short window after a release does not enter it.
**Not met; outside E2; part of the authenticated-ledger assumption.**

## 6. (e) End-to-end status

| Component | Bound or status | What remains |
|---|---|---|
| E2 delayed path, D40, n_v = 40, single chain, AC (Theorem 1-Q') | proved in draft in `PROOF-E2-QROM.md`; round 8: GO after local corrections; 2^-24.53 / 2^-16.53 at 2^128, met | the eleven local corrections of round 8 (in the two notes); human review |
| Classical Theorem 1 | proved in draft (`PROOF-E2.md`) | round-8 items 3, 5, 6, 7; human review |
| Wallet root, backup, derivation (2) | specification | implementation, test vectors, entropy-source assumption A_ent |
| Lemma W (3.1, 3.2) | proved in draft here, from Ambainis-Hamburg-Unruh 2019 Theorem 3 (cited, not re-derived) | an independent check; the min-entropy remark is a sketch |
| Composed bound, s = 320 (3.3) | 2^-24.13 (I), 2^-16.13 (II) at 2^128; met | follows the two items above |
| Composed bound, s = 256 (any 24-word seed) | **not met** (2^34 / 2^42 at 2^128; tweak: 2^2) | none: use 320-bit roots |
| Premise R of `PROOF-E2.md` 4.2 item 1 (3.4) | proved in draft for seed-derived wallets with the F3 leaf; failure <= 2^-169 | check together with Lemma W |
| Fallback F1 (stock ML-DSA keygen) | **not met** (2^126.5 for one exposed key, 2^110.5 for 2^32) | withdrawn as a 128-bit option |
| Fallback F2 (ML-DSA, 40-byte keygen) | sketch; crossover 2^142.5 / 2^138.5; adds a lattice assumption; about 1,868.5 vB | specification of the non-standard keygen, K's width, review |
| **Fallback F3 (WOTS40), recommended** | specification; security **sketch**: 2^-59.4 at 2^128; 921.00 vB per input, 1,033.50 vB per payment (hurry path) | a QROM proof for these parameters; the restore-state problem (FB2); a consensus rule for leaf 0xC8 under D40 |
| Inner commitments | all 40 bytes and tweaked in F3; a 32-byte SHA256(pk) commitment is not allowed under D40 | the Anchor leaf, if kept, needs a 40-byte commitment |
| Format D40 itself | specification only (`PROOF-E2.md` 1.5.2); needs a new witness version and activation | consensus specification, implementation |
| Fork / common prefix | **assumption**; not bounded; Nakamoto's estimate is 2^-8.2 at M_T = 3 against a 10 % attacker | a network theorem (5.2) would still not reach 2^-128 at small tiers |
| Eclipse of the signer | assumption; header rule W2 raises its price; not computed | a price estimate |
| Record-inclusion proof (signer) | Lemma IA, sketch: a false proof only freezes | re-check Theorem 1's use of the view |
| Bitcoin content binding (SHA256d) | **assumption; generic crossover 2^118.5**, Bitcoin-wide | outside E2 |
| Liveness (Theorem 2) | proved under the unverifiable assumption h_b <= h_view + W | eps_lead, eps_cens bounds |
| Human review | none of the above | everything |

**Verdict.** For the hash components (E2's delayed path, Lemma W with 320-bit roots, the F3 fallback) the composed
displayed bound meets the per-query criterion at both budgets: 2^-24.1256 (I) and 2^-16.1265 (II) at Q = 2^128,
maximum of log2(B/Q) -152.1 and -137.0 (E9). End-to-end 128-bit security is **still not established**: the fallback's
bound is a sketch, Lemma W and premise R are unchecked drafts, the ledger is an assumption (and Bitcoin's own 256-bit
content binding does not meet the criterion), and format D40 does not exist on any network.

**Suggested public status line:** "E2's 40-byte path has a conditional quantum proof draft, under review, whose bound
meets our 128-bit target. The wallet derivation, a hash-based fallback and the ledger assumptions are now specified;
the fallback's security is still a sketch. End-to-end 128-bit security is not yet established."

## 7. Checks run

- `proof_e2_e2e.py` (new, `python3 -I`, standard library only): 25 of 25 checks; output `proof_e2_e2e.out`, identical
  on a second run. It recomputes Theorem 1-Q / 1-Q' from the printed formulas in 60-digit decimals (E1), the
  composition and the per-query criterion (E2, E3), the classical counterpart and premise R (E4), round-trips both
  backup encodings with real SHAKE256 (E5), checks the framing and lengths (E6), the fallback parameters, bytes, vB
  and hash counts (E7), the ledger estimates (E8) and the end-to-end composition (E9).
- Every existing `proof_e2_*.py` rerun unchanged. `proof_e2_bounds`, `check`, `check3`, `check4`, `qrom`, `qrom3`,
  `r3`, `r4`, `r5` and `sim` reproduce their saved outputs byte for byte; `proof_e2_lemmas.py` passes 14 of 14 (no
  saved output). `proof_e2_r6.py` passes 18 of 18, but its output differs from `proof_e2_r6.out` in one line: Y5
  prints the line count of `PROOF-E2.md`, which is being revised in parallel to revision 7 (1,730 lines at the time
  of the rerun, 1,626 when the output was saved). No check changed; this note touches neither file.

## 8. Prior work and credit

- The round-8 external reviewer (summary in `REVIEW-R8.md`) set this work order and contributed: the 320-bit
  recommendation and the criterion s >= 256 + log2 N_W + log2 c; the observation that u_w = H(S_w) is a fingerprint and
  gives no tweak; the ML-DSA key-generation bottleneck (FIPS 204's 32-byte xi, rho in the public key); the illustrative
  composition and its figures -24.13 / -16.13, reproduced here; the list of ledger items; and, in round 7, the
  counterexamples that shaped the Good-event lemmas this note composes with.
- One-way to hiding: Unruh, EUROCRYPT 2014; Ambainis, Hamburg and Unruh, CRYPTO 2019 (Theorem 3).
- FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), NIST SP 800-208 (LMS and XMSS), RFC 8391 (XMSS), NIST SP 800-90A (DRBGs).
- Hash-based signatures: Hülsing 2013 (W-OTS+); Hülsing, Rijneveld and Song 2016; Bernstein et al. 2019 (SPHINCS+);
  Hülsing and Kudinov 2022.
- Bitcoin: BIP-32, BIP-39, BIP-141, BIP-350 (bech32m), BIP 54 (Consensus Cleanup), CVE-2012-2459; Lerner 2018.
- Ledger: Nakamoto 2008; Garay, Kiayias and Leonardos 2015; Pass, Seeman and shelat 2017; Gaži, Kiayias and Russell
  2020; Dembo et al. 2020; Guo and Ren 2022; Grunspan and Pérez-Marco 2018; Heilman et al. 2015.
