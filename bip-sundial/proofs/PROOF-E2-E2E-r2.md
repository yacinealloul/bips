# Sealed epochs (E2): end-to-end items (wallet derivation, fallback, ledger)

Status: revision 2 (2026-12-05), written by an AI agent. **No human cryptographer or Bitcoin Core developer has
reviewed this note.** Revision 1 answered the "End-to-end work" section of the round-8 external review
(`REVIEW-R8.md`) of `PROOF-E2.md` revision 6 and `PROOF-E2-QROM.md` revision 4. An AI agent then checked revision 1
together with `PROOF-E2.md` revision 7 and `PROOF-E2-QROM.md` revision 5 (`PROOF-E2-CHECK5.md`: for this note one
error, three gaps and one synchronisation problem). Revision 2 answers that check (section 9), together with
`PROOF-E2.md` revision 8 and `PROOF-E2-QROM.md` revision 6, which point here for the seed analysis (W6') and for the
discharge of premise R of `PROOF-E2.md` 4.2 item 1. Revision 1 is kept as `PROOF-E2-E2E-r1.md`. Revision 2's own
changes have not been checked by anyone.

Round 8's verdict, for context: for the theorem's own terms, "GO after the local corrections" (eleven items, answered
in the two notes, not here); end to end, "not established", because the wallet-KDF reduction, concrete fallback
security, inner commitment widths, authenticated record inclusion and the ledger assumptions were missing. This note
supplies a specification and an argument for each. Statuses: **proved in draft** (a proof is written here, checked by
no one), **sketch** (the argument's shape is given, steps are missing), **specification** (a design choice, nothing to
prove), **assumption** (stated, not provable), **not met**.

What this note claims (numbers from `proof_e2_e2e.py`, output `proof_e2_e2e.out`, 25 of 25 checks, and for
revision 2 from `proof_e2_r8.py`, output `proof_e2_r8.out`):

- **(a) Wallet root and derivation: specification.** A 40-byte root computed once from entropy inputs carrying at
  least k_in = 320 bits of min-entropy, a new versioned 32-word backup (not BIP-39) with a 28-bit checksum, and one
  derivation function that reads the root directly for every secret (no 256-bit intermediate), with domain separation
  and fixed-length labels (section 2).
- **(b) Lemma W, the derivation lemma: proved in draft (QROM and classical), checked once by an AI agent in its
  revision 1 form.** Seed-derived secrets can replace the independent uniform t_alpha of Theorems 1-Q / 1-Q' at the
  cost `Pr_real <= ( sqrt(Pr_ideal) + 2 Q sqrt(eps_seed) )^2 + delta_seed` with eps_seed = N_W (2^-s + 2^-k_in)
  (section 3; revision 2 adds the root-generation inputs to the hidden set, hence the 2^-k_in term). With the
  single-chain D40 bound and s = k_in = 320: log2 of the composed bound at Q = 2^128 is **-23.97** (N_W = 2^32,
  budget I) and **-15.97** (N_W = 2^40, budget II), the per-query criterion is **met**; with 256 bits it is **not met**
  (the seed term alone is 2^35 / 2^43 at Q = 2^128, and still 2^3 with a public wallet tweak).
- **(c) Fallback: the ML-DSA bottleneck is real; the recommended fix is a hash-based fallback, status sketch.**
  FIPS 204 key generation from a 32-byte seed misses the per-query criterion for any exposed, still-spendable key:
  the Grover attack on the seed itself breaks it from about 2^126.15 queries for one key and from 2^(126 - log2 N_pk)
  for N_pk keys (2^94 at 2^32 keys). Recommended: a WOTS+ fallback with n = 40 bytes, w = 16, four one-time keys per
  leaf, every inner commitment 40 bytes and tweaked; the hurry path costs **921.00 vB per input, 1,033.50 vB for one
  input and two D40 outputs** (section 4). Its security is a sketch: about 2^-58.4 at Q = 2^128 under a generic
  estimate that now includes a hiding term, not a proof.
- **(d) Ledger: assumption, stated in its conditional form.** "128-bit cryptographic intent safety, conditional on
  authenticated-ledger and common-prefix assumptions." In Nakamoto's estimate (not a bound) no wait tier below
  M_T = 67 reaches 2^-128 against a 10 % attacker, and no tier up to 100 does against 25 %; Bitcoin's 256-bit
  block-content binding has a generic quantum crossover of about 2^118.5. A forged record-inclusion proof shown to the
  signer causes, we argue, only a freeze (Lemma IA, sketch) (section 5).
- **(e) End to end: still not established** (section 6). For the hash components (E2 delayed path, Lemma W at
  s = k_in = 320, the WOTS+ fallback) the composed displayed bound meets the criterion at both budgets, but the
  fallback part is a sketch, Lemma W has had one AI check and no human one, and the ledger is an assumption.

## 1. Notation and the criterion

`PROOF-E2.md` (revision 8) and `PROOF-E2-QROM.md` (revision 6) give the specification, the model, and the bounds used
here; their round-8 corrections change no figure used below. SH(d, m, n) is the first n bytes of SHAKE256(byte(len(d)) || d || m). B_E2(Q) is the whole displayed bound of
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

- **R**: 40 bytes (s = 320 bits of output).
- **Generation:** R = SH("QW1/root", u || e, 40), with u the wallet's 16-byte tweak (16 zero bytes in v1) and
  e = e_1 || e_2 || ... the concatenated output of at least two independent entropy sources, for example 64 bytes from
  the operating system and 64 bytes of raw output from the signer's hardware noise source, optionally dice.
  **Assumption A_ent:** given everything public and every other wallet's entropy input, e has min-entropy at least
  **k_in = 320 bits**; the inputs of different wallets are independent. **No single 256-bit generator state may
  produce e:** a NIST SP 800-90A DRBG has a security strength of at most 256 bits, and Linux's getrandom output comes
  from a ChaCha20 generator with a 256-bit key; such a source contributes at most 256 bits, and the generator state
  becomes the multi-target search space (sqrt(2^256 / N_W)), whatever the root's length. A_ent cannot be checked from
  outputs; it is an assumption on the device.
- **K0 (one use of the entropy input; revision 2).** e is hashed once, under the domain QW1/root, and then erased.
  No other computation reads e, and no other input is ever evaluated under QW1/root. The root R is computed with the
  same random oracle that every party queries, so Lemma W counts the QW1/root inputs among the hidden points (3.2,
  step 2): an adversary that guessed e could otherwise compute R itself (check 5, finding 11). The alternative, an
  extractor outside the oracle, would need its own standard-model argument (for example the leftover hash lemma, which
  costs extra source entropy); it is not used.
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
| QW1/root | none; the message is u (16) \|\| e (at least 128 bytes in the example above) | 40 | the root R (2.1, K0) |

Every derivation input is 68 to 82 bytes, one Keccak-f call (E6); the QW1/root input is longer than every Der
input, and the SH framings of different domains are prefix-free, so the two never coincide (K4). One test vector: R = bytes 00..27, v1, account 0,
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
- **W6' (the end-to-end seed condition; `PROOF-E2.md` 1.6 now states it beside W6).** Roots follow 2.1 to 2.3
  (K0 to K5, A_ent with k_in >= 320). 24-word BIP-39 seeds (256 bits) are not enough for an E2 address that claims
  128 bits end to end (Lemma W, 3.3). The theorems' own terms still take t_alpha independent and uniform and exclude
  seed guessing (W6 there); W6' is what Lemma W needs to remove that exclusion.

### 2.4 What the tweak buys

Without a tweak, one guess x of R is tested against every wallet's public derived data, so the search is
multi-target: about sqrt(2^s / N_W) (2^112 / 2^108 at 256 bits and 2^32 / 2^40 wallets; 2^144 / 2^140 at 320 bits).
With independent tweaks, a guess carries one u and can match only wallets with that u, so the target count is the
largest tweak multiplicity, 1 except with probability about N_W^2 2^-129. At s = k_in = 256 that still leaves the
seed term at 2^3 at Q = 2^128 (`proof_e2_r8.out` R2; revision 1 gave 4, before the 2^-k_in term): a tweak does not
rescue 256 bits under the per-query criterion. At s = 320 the term is
negligible either way. **Recommendation: v1 (320 bits, no tweak) as the default**; v2 adds margin at the price of a
44-word backup.

## 3. (b) Lemma W: from seed-derived values to the independent-uniform experiment

### 3.1 Statement. Status: proved in draft (QROM and classical); revision 1 checked once by an AI agent (`PROOF-E2-CHECK5.md`, which found the gap repaired here), revision 2 by no one.

Setting. N_W wallets; wallet w has tweak u_w (all zero in v1; independent uniform 16 bytes in v2), entropy input
e_w with min-entropy at least k_in given everything public, the tweaks and the other wallets' inputs (A_ent), and root
R_w = SH("QW1/root", u_w || e_w, 40), computed with the same oracle H as everything else (2.1). The honest population
(wallets and signers) follows K0 to K4 and the wallet rules W0 to W10 of `PROOF-E2.md`, with every owner secret and
every piece of post-quantum leaf data defined as a Der value. Validators and relays follow consensus. The adversary is the quantum
adversary of `PROOF-E2.md` 2.3 and makes q_D <= Q oracle calls (a parallel batch of k inputs counts as k calls).

- **Real experiment E_real:** the E2 experiment with these derived values, one random oracle H for everyone.
- **Ideal experiment E_ideal:** the same, except that every Der value (each wallet w, domain d, label lambda) is
  replaced by an independent uniform string of length out_len(d), drawn once and independent of the oracle. This is
  the hypothesis of Theorems 1-Q and 1-Q' ("the t_alpha are independent uniform n-bit strings") and the "fresh
  per-address leaf data" of W9.

**Lemma W.** For every event E of the run (in particular BAD and not Fork):

    Pr_real[E] <= ( sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed) )^2 + delta_seed            (quantum)
    Pr_real[E] <= Pr_ideal[E] + q_D eps_seed + delta_seed                                  (classical calls only)

    v1:  eps_seed = N_W (2^-s + 2^-k_in),                    delta_seed = N_W^2 (2^-(s+1) + 2^-(k_in+1))
    v2:  eps_seed = (1 + N_W^2 2^-129) (2^-s + 2^-k_in),     delta_seed = N_W^2 (2^-(s+129) + 2^-(k_in+129))

(The conditioning in step 0 multiplies eps_seed by at most 1 / (1 - delta_seed) <= 1 + 2^-200, omitted in the
numbers. Revision 1 had eps_seed = N_W 2^-s: it treated the roots as sampled outside the oracle, which 2.1 does not
do; check 5, finding 11.)

### 3.2 Proof

**Step 0 (distinct inputs and roots).** Let E_1 be E_real conditioned on: the pairs (u_w, e_w) pairwise distinct, and
the pairs (u_w, R_w) pairwise distinct. The first fails with probability at most N_W^2 2^-(k_in+1) (v1; with
independent 16-byte tweaks a further 2^-128), the second, given the first, is a collision of H at distinct points,
at most N_W^2 2^-(s+1) (v1; 2^-(s+129) in v2). So the statistical distance is at most delta_seed. In E_1, the root
inputs are distinct, so the roots are H at distinct points of the QW1/root domain, and K3 and distinct (u, R) pairs
make all honest derivation inputs pairwise distinct.

**Step 1 (only the adversary calls the oracle).** Rewrite E_1 as an oracle algorithm A whose input z holds the whole
function H, all honest randomness, the entropy inputs, the roots and the tweaks. Honest parties (owner, signers, validators, relays)
evaluate hashes classically from z; the only oracle calls are the adversary's q_D calls. Since honest evaluations are
classical and agree with H, this is the same experiment.

**Step 2 (one-way to hiding).** Let S be the union of two sets: the root inputs ("QW1/root", u_w || e_w) of the
N_W wallets, and the SH inputs in a derivation domain of D_QW1 whose (u, R) fields equal (u_w, R_w) for some wallet w
(all labels, used or not). (Revision 1 had only the second set; then an adversary that queries the root input of a
wallet in the G-run receives H there, which is R_w itself.) Let G equal H outside S and be an independent uniform function
on S. A^H(z) is E_1. In A^G(z), the adversary's oracle is G while honest parties still read H from z. The one-way to
hiding lemma of Ambainis, Hamburg and Unruh (CRYPTO 2019, "Quantum security proofs using semi-classical oracles",
Theorem 3; the lemma goes back to Unruh, "Revocable quantum timed-release encryption", EUROCRYPT 2014) gives

    | sqrt(P_left) - sqrt(P_right) | <= 2 q_D sqrt(P_guess),

where P_left = Pr[E] in A^H, P_right = Pr[E] in A^G, and P_guess is the probability that, running A^G(z) up to a
uniformly chosen adversary call and measuring that call's input, the outcome lies in S. (A is not unitary and z is
arbitrary; the theorem allows both.) Two features are used that, as we read it, Theorem 3 states: the square-root
form, and P_guess measured in the run with G instead of H. A check of this reading against the paper is owed: the
ePrint copy (2018/904) answered 403 to both the author of this note and the checker, so the reading rests on
recollection, which the checker's agrees with.

**Step 3 (P_guess <= eps_seed).** In the G-run, the adversary's view up to any call is independent of the entropy
inputs and of the root values:

- G is, for every fixed S, a uniformly random function, hence independent of S.
- The roots are H at the distinct root inputs, and the honest derivation values are H at distinct derivation points of
  S (step 0): independent uniform strings whatever the points are, independent of G and of everything else in z.
  Honest parties read e only to compute R (K0) and R only through Der (K1).
- Every other honest evaluation is at a point outside every D_QW1 domain (K4), where G = H, and H there is independent
  of H on S, of the entropy inputs and of the roots.

So the view is a function of G, honest randomness, the iid derivation values, H outside the D_QW1 domains, and the
tweaks, none of which depend on (e_w) or (R_w). Given the view, (i) each R_w is uniform on {0,1}^s apart from step 0's
distinctness (the conditional law of the roots is invariant under applying one permutation of {0,1}^s to all of them),
and (ii) each e_w keeps its min-entropy k_in, up to the factor 1 / (1 - delta_seed) from step 0's conditioning. A
measured input x lies in S only if either x is a QW1/root input equal to ("QW1/root", u_w || e_w) for some w, or x is
in a derivation domain and its root field equals R_w for some w whose tweak equals x's tweak field. Hence
Pr[x in S | view] <= mult(u(x)) (2^-s + 2^-k_in), where mult(u) is the number of wallets with tweak u. In v1
mult = N_W. In v2 the adversary sees the tweaks and may pick the most common one; mult_max - 1 is at most the number
of wallet pairs with equal tweaks, whose expectation is at most N_W^2 2^-129.

**Step 4 (the G-run is the ideal experiment).** In A^G(z), the adversary and every honest non-derivation evaluation
see one random function (G), and the honest derivation values are independent uniform strings independent of G. This
is E_ideal, and its distribution no longer depends on the entropy inputs or the roots, so P_right = Pr_ideal[E].

**Step 5.** Pr_real[E] <= Pr_1[E] + delta_seed, and sqrt(Pr_1[E]) <= sqrt(Pr_ideal[E]) + 2 q_D sqrt(eps_seed).
Squaring gives the quantum form. For classical adversaries, A^H and A^G are identical until the adversary queries a
point of S, which by step 3 happens with probability at most q_D eps_seed (union over calls). QED.

**What the lemma covers, item by item (the reviewer's list).** Shared seed across children: S holds every label of
every root, so one hybrid replaces all children at once. Adaptive creation: the ideal table is drawn for every label
up front; the owner's later choices (which index to create, e_0, P) read no hidden value (W10), so they act on the
ideal table exactly as in Theorem 1-Q'. Distinct labels: K3. Public fallback data from the same root: the public seed P
is a Der value; in the ideal run it is an independent uniform string, and in the real run its testability against a
guessed root is exactly what the term 2 q_D sqrt(eps_seed) pays for. Root generation through the oracle: the root inputs are in
S (revision 2). Domain separation: K4. Seed collisions: delta_seed. Query accounting: only the adversary's calls are
counted (q_D <= Q); honest evaluations are classical and free; a parallel batch is counted by its size.

**Min-entropy (revision 2).** Revision 1 assumed uniform roots and left non-uniform roots to a sketched remark.
Because the root is now an oracle output at a hidden input, the roots are uniform (given step 0) whatever the source's
distribution, and the source's min-entropy enters only through the term N_W 2^-k_in. The remark is withdrawn; the
statement above covers any source meeting A_ent.

**Not covered.** Side channels, fault attacks, a broken entropy source (A_ent), implementation bugs, and the
hardware's own key storage.

### 3.3 Composition with Theorem 1-Q' and the numbers

E_ideal satisfies the hypotheses of Theorem 1-Q' (AC: t_alpha, B_alpha and Lambda fixed at setup from the ideal table;
W9's fresh leaf data), so Pr_ideal[BAD and not Fork] <= B_E2(Q) + Adv_fb^Q. With q_D <= Q:

    Pr_real[BAD and not Fork] <= ( sqrt( B_E2(Q) + Adv_fb^Q ) + 2 Q sqrt(eps_seed) )^2 + delta_seed.

Single-chain D40, AC, Adv_fb^Q set apart (`proof_e2_r8.out` R2; revision 1's figures, without the 2^-k_in term,
are in `proof_e2_e2e.out` E2):

| Root | Wallets (budget) | Bound at Q = 2^128 | Crossover of the displayed bound | max log2(B/Q) | Verdict |
|---|---|---|---|---|---|
| s = k_in = 320, v1 | 2^32 (I) | **2^-23.9736** | 2^139.9868 | -152.0 | met |
| s = k_in = 320, v1 | 2^40 (II) | **2^-15.9745** | 2^135.9872 | -137.0 | met |
| s = 320, k_in = 384, v1 | 2^32 / 2^40 | 2^-24.1256 / 2^-16.1265 | 2^140.0628 / 2^136.0632 | -152.1 / -137.0 | met |
| s = k_in = 320, v2 | 2^32 / 2^40 | 2^-24.5292 / 2^-16.5303 (= B_E2 to four decimals) | 2^140.2646 / 2^136.2652 | -152.5 / -137.0 | met |
| s = k_in = 256, v1 | 2^32 / 2^40 | 2^35.0 / 2^43.0 | 2^110.5 / 2^106.5 | -93.0 / -85.0 | **not met** |
| s = k_in = 256, v2 | 2^32 / 2^40 | 2^3.0 / 2^3.0 | 2^126.5 / 2^126.5 | -125.0 / -125.0 | **not met** |

Revision 1's bold figures (-24.1256 / -16.1265, the round-8 illustration's -24.13 / -16.13) are now the row with
k_in = 384, where the entropy-input term is negligible; at the minimum k_in = 320 the term doubles eps_seed and the
bound rises by about 0.15 bits. With k_in = s the seed term alone meets the criterion exactly when
s >= 259 + log2 N_W (R2; one bit more than revision 1's 258 + log2 N_W, the round-8 form s >= 256 + log2 N_W + log2 c
with c = 8): 291 bits at 2^32 wallets, 299 at 2^40, so 320 bits leaves 29 and 21 bits of margin. delta_seed is 2^-240
at s = k_in = 320 and 2^40 wallets.

Classical Theorem 1 composes the same way: eps_cl + q N_W (2^-s + 2^-k_in) + delta_seed, whose seed terms are 2^-151.0
at q = 2^128, s = k_in = 320 and N_W = 2^40; the total is 2^-137.0, set by eps_cl's salt term N_A^3 2^-257 (R3;
revision 1 gave 2^-152.0 there and called it the total, which it was not: check 5, finding 13). At s = k_in = 256 the
seed terms are 2^-87.0.

### 3.4 Premise R of `PROOF-E2.md` 4.2 item 1, discharged for seed-derived wallets. Status: proved in draft (revision 2).

Premise R (revision 8 of that note) has two parts, and the salt term counts N_A as the **sum of per-wallet address
caps** fixed at setup:

- **(R-a) distinct inputs:** no two candidates of any wallets have the same candidate root input;
- **(R-c) owner-side choice:** each wallet's candidates are taken in a fixed order of derivation labels, each
  candidate's root input is fixed by the wallet's root and the label (no read of the tree oracle at it), and a
  candidate is discarded only for its own salt repeating one of the wallet's earlier salts or for a reason that reads
  only the candidate's own leaf data and the wallet's own coins (a failed self-test).

Revision 7 of that note, and revision 1 of this one, also asked (R-b) that no non-owner party evaluate a root input
before the owner, and bounded it here by N_T' 2^-256 per classical call. Check 5 (finding 5) observed that (R-b) is in
no bound, and that charged as a term, q_T N_T' 2^-256, it would be **2^-84 at q = 2^128**, far above the rest of
eps_cl (2^-137). (R-b) is dropped; what replaces it is the cap count, for the following reason. Under (R-a) and (R-c),
the salt that wallet w would accept as its k-th address is a fixed function of H at w's own candidate inputs and of
w's coins, whatever the adversary does. H at distinct points is i.i.d. uniform whoever evaluates it, so for three
fixed potential addresses of three wallets the probability that their salts are equal is at most p^2 with
p = 2^-128 (1 + 2^-63), with no condition on the adversary's view. Summing over triples of **potential** addresses
(index below the wallet's cap) gives N_A^3 2^-257 with N_A the sum of the caps; a triple of created addresses is one
of them. Without caps, an adversary that knew future salts (which (R-b) excluded) could choose which wallets create
addresses: `proof_e2_r8.out` R4 gives an exact toy (salt space 8, six wallets, three addresses created) where the
triple probability is 473/2048 against the bound 1/64, while with caps fixed at setup the bound holds exactly even
against an adversary that knows every salt.

Discharge for QW1 wallets with the fallback leaf of section 4.4: a candidate's root input is (0xC8, P || R_fb), where
P = Der("QW1/fbpub", account, c, idx, cand) and R_fb is computed from P and the secret chain starts. In E_ideal the
P values are independent uniform 32-byte strings, so (R-a) fails with probability at most N_T'^2 2^-257 (2^-185 at
budget I, 2^-169 at budget II; `proof_e2_e2e.out` E4). (R-c) holds by construction: the labels run in the order of
cand (K3), the input reads no tree-oracle value at itself, and F3's only discard reasons are a repeated salt and a
failed self-test. Lemma W carries the statement to the real wallets at the cost of 3.1. The entropy minimum alone (W6)
did not give this, as round 8 item 5 said: distinctness comes from the derivation's structure (K1 to K3) plus the
root's entropy, through Lemma W. In the quantum theorems B is fixed at setup, before the adversary's first call, so
the same count applies there.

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
generic upper bound for this search is 8 (Q + 1)^2 N_pk 2^-256 (E7). An upper bound above the criterion proves
nothing by itself, so the verdict rests on the attack: Grover's search over xi with N_pk marked seeds succeeds with
probability sin^2((2Q + 1) theta), theta = arcsin(sqrt(N_pk 2^-256)), which exceeds Q 2^-128 from the query counts
in the last column (`proof_e2_r8.out` R5; check 5, finding 15):

| Exposed, still-spendable keys N_pk | Upper bound reaches one at | Upper bound at Q = 2^128 | The attack breaks the criterion from |
|---|---|---|---|
| 1 | 2^126.5 | 2^3 | about 2^126.15 |
| 2^20 | 2^116.5 | 2^23 | 2^106.0 |
| 2^32 | 2^110.5 | 2^35 | 2^94.0 |
| 2^40 | 2^106.5 | 2^43 | 2^86.0 |

(For many keys the threshold is 2^(126 - log2 N_pk), where (2Q + 1)^2 theta^2 = Q 2^-128. Check 5 printed 2^126.19,
2^106.06, 2^94.06 and 2^86.06, the first points of its 1/16 grid above these values.)

Deriving xi from a 320-bit root does not help: xi is a 256-bit intermediate (K2). This is not a weakness in NIST's
own terms (ML-DSA-87 is category 5, defined against AES-256 key search, itself a 2^128-iteration Grover search); it
fails our stricter per-query criterion, with constants, and badly with many exposed keys sharing one key-generation
function. It bounds Adv_fb^Q, not E2's own terms.

### 4.3 Options

- **F1. Stock ML-DSA key generation, each key revealed once and the coin moved at once.** Shrinks the target set to
  keys in flight, but even one exposed key is found by the Grover attack above with success above Q 2^-128 from about
  2^126.15 queries, and the fallback becomes lattice-based. **Not met (by an attack, not only by a bound); not
  recommended.**
- **F2. ML-DSA with a 40-byte key-generation seed, stock verifier.** seed40 = Der("QW1/mldsa", ...);
  rho = SH("QFB/mldsa/rho", seed40, 32), rho' = SH("QFB/mldsa/rhop", seed40, 64), K = SH("QFB/mldsa/K", seed40, 32),
  then KeyGen_internal from its second step on. The verifier sees only (rho, t1), so it accepts these keys; rho is
  now independent of the secret, and a test needs seed40 (320 bits) or rho' (512): crossover 2^142.5 / 2^138.5 at
  2^32 / 2^40 exposed keys. This is not FIPS 204-conformant key generation. **F2 is an exception to K2:** K stays a
  32-byte secret (the format fixes its width), an intermediate shorter than 320 bits, which K2 forbids. We know of no
  public value that tests a guess of K, but have not proved there is none; until that is proved, F2 does not satisfy
  the wallet rules of section 2. Lattice security (MLWE, SelfTargetMSIS) is an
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
  next key (at most three bumps) or uses child-pays-for-parent. The signer stores the next unused o. **After a restore
  from backup (mandatory, revision 2):** the signer cannot know whether an earlier device signed, so it starts at
  o = 3 unless the chain shows the coin's fallback history; with h = 2 one restore therefore leaves at most one key,
  and fee bumps after it go through child-pays-for-parent only. If the signer cannot rule out that an earlier device
  already used key 3 (three fee bumps), it must not sign with the fallback at all: a freeze, not a risk. **The state
  problem stays open:** an earlier device's signature that was never broadcast cannot be ruled out from the chain or
  the mempool, so the rule lowers the risk of a second signature under one key without excluding it; a lost counter
  followed by two signatures with one key breaks that key.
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
multi-target factor disappears. The three search properties cost about 8 (Q + 1)^2 2^-320 each. **Hiding term
(revision 2; check 5, finding 16):** the chain values between a secret start and a signed position are hidden owner
points, like E2's own, and an adversary that queries one of them learns a value it should not have. In the one-way to
hiding form used by Lemma W this adds 2 Q sqrt(k 2^-320) inside the square, with k the largest number of hidden values
one query can hit; the tweak (P, o, k, j) makes k = 1 outside equal public seeds. The estimate is then

    Adv_fb^Q (sketch) <= ( sqrt(24 (Q + 1)^2 2^-320) + 2 Q sqrt(2^-320) )^2 + N_fb^2 2^-257:
                         2^-58.43 at Q = 2^128 (2^-59.42 without the hiding term);  2^-169 at Q = 1 (N_fb = 2^44).

The secret chain starts are independent uniform values in E_ideal, so no pseudorandom-function assumption enters
beyond the random oracle. **What is missing:** a QROM reduction for this exact scheme. Published reductions cover
related constructions: W-OTS+ (Hülsing, AFRICACRYPT 2013), tweaked hashing against multi-target attacks (Hülsing,
Rijneveld and Song, PKC 2016), the SPHINCS+ framework (Bernstein, Hülsing, Kölbl, Niederhagen, Rijneveld and Schwabe,
CCS 2019) and its tight proof (Hülsing and Kudinov, ASIACRYPT 2022). None is re-derived here for n = 40, w = 16,
h = 2; the constant 24 and the hiding term are our estimate, and revision 1's form without the hiding term was not an
upper bound even as an estimate. The tree hashes of the D40 output (Leaf40, Branch40) are already counted in
B_E2's tree term only if N_T' includes the fallback leaves' Leaf40 evaluations, which it does (one per candidate).

## 5. (d) Ledger

### 5.1 The honest form

Theorems 1 and 1-Q bound BAD **and not Fork**. Fork has no bound. Nakamoto's estimate (5.3), which ignores network
delay and selfish strategies and is not a bound, puts no tier below M_T = 67 under 2^-128 against a 10 % attacker,
and no tier up to 100 against 25 %; the deep tiers would need a network theorem with explicit constants (5.2) before
anything could be claimed. (Revision 1 said that no bound below 2^-128 exists at any of E2's wait tiers; its own table
gives 2^-191.6 at M_T = 100 against 10 %, so that was false: check 5, finding 14.) So the claim stays conditional:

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

In this estimate the smallest tier below 2^-128 is M_T = 67 against a 10 % attacker and M_T = 203 against 25 %
(`proof_e2_r8.out` R7). The tiers are economic (value caps, `vault_record_fixes.md` 4.1), not cryptographic, and the
estimate is not a bound. That is why Fork stays an assumption.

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
| E2 delayed path, D40, n_v = 40, single chain, AC (Theorem 1-Q') | proved in draft in `PROOF-E2-QROM.md` (revision 6); round 8: GO after local corrections; the corrections are made (that file's revision 5, checked once by an AI agent in `PROOF-E2-CHECK5.md`; revision 6 only synchronises); 2^-24.53 / 2^-16.53 at 2^128, met | human review |
| Classical Theorem 1 | proved in draft (`PROOF-E2.md` revision 8); round-8 items 3, 6 and 7 made in revision 7 and checked once (check 5); item 5 finished in revision 8 (premise R reduced, N_A counted as a sum of caps), unchecked | human review |
| Wallet root, backup, derivation (2) | specification; revision 2 adds K0 and the entropy-input requirement k_in >= 320 | implementation, test vectors, entropy-source assumption A_ent |
| Lemma W (3.1, 3.2) | proved in draft here, from Ambainis-Hamburg-Unruh 2019 Theorem 3 (cited, not re-derived); revision 1 checked once by an AI agent, the root-input gap it found repaired in revision 2 (unchecked) | Theorem 3 quoted from the paper (ePrint unreachable so far); human review |
| Composed bound, s = k_in = 320 (3.3) | 2^-23.97 (I), 2^-15.97 (II) at 2^128; met (2^-24.13 / 2^-16.13 if k_in >= 384) | follows the two items above |
| Composed bound, 256 bits (any 24-word seed) | **not met** (2^35 / 2^43 at 2^128; tweak: 2^3) | none: use 320-bit roots (W6') |
| Premise R of `PROOF-E2.md` 4.2 item 1 (3.4) | proved in draft for seed-derived wallets with the F3 leaf, in its revision 8 form (R-a, R-c, caps); failure <= 2^-169 | check together with Lemma W |
| Fallback F1 (stock ML-DSA keygen) | **not met, by an attack**: Grover on the seed breaks the criterion from about 2^126.15 queries for one exposed key, 2^94.0 for 2^32 | withdrawn as a 128-bit option |
| Fallback F2 (ML-DSA, 40-byte keygen) | sketch; crossover 2^142.5 / 2^138.5; adds a lattice assumption; an exception to K2 (32-byte K); about 1,868.5 vB | specification of the non-standard keygen, a proof that nothing public tests K, review |
| **Fallback F3 (WOTS40), recommended** | specification; security **sketch**: 2^-58.43 at 2^128 (hiding term included); 921.00 vB per input, 1,033.50 vB per payment (hurry path) | a QROM proof for these parameters; the restore-state problem (FB2, mitigated by the mandatory restart rule, not solved); a consensus rule for leaf 0xC8 under D40 |
| Inner commitments | all 40 bytes and tweaked in F3; a 32-byte SHA256(pk) commitment is not allowed under D40 | the Anchor leaf, if kept, needs a 40-byte commitment |
| Format D40 itself | specification only (`PROOF-E2.md` 1.5.2); needs a new witness version and activation | consensus specification, implementation |
| Fork / common prefix | **assumption**; not bounded; Nakamoto's estimate (not a bound) is 2^-8.2 at M_T = 3 against a 10 % attacker and first falls below 2^-128 at M_T = 67 (10 %) or 203 (25 %) | a network theorem with explicit constants (5.2); at the small tiers even the estimate is far above 2^-128 |
| Eclipse of the signer | assumption; header rule W2 raises its price; not computed | a price estimate |
| Record-inclusion proof (signer) | Lemma IA, sketch: a false proof only freezes | re-check Theorem 1's use of the view |
| Bitcoin content binding (SHA256d) | **assumption; generic crossover 2^118.5**, Bitcoin-wide | outside E2 |
| Liveness (Theorem 2) | proved under the unverifiable assumption h_b <= h_view + W | eps_lead, eps_cens bounds |
| Human review | none of the above | everything |

**Verdict.** For the hash components (E2's delayed path, Lemma W with 320-bit roots and k_in = 320, the F3 fallback
with its hiding term) the composed displayed bound meets the per-query criterion at both budgets: 2^-23.9736 (I) and
2^-15.9745 (II) at Q = 2^128, maximum of log2(B/Q) -152.0 and -137.0 (`proof_e2_r8.out` R6). End-to-end 128-bit
security is **still not established**: the fallback's bound is a sketch, Lemma W and premise R are drafts with at most
one AI check and no human one, the ledger is an assumption (and Bitcoin's own 256-bit content binding does not meet the
criterion), and format D40 does not exist on any network.

**Suggested public status line:** "E2's 40-byte path has a conditional quantum proof draft, under review, whose bound
meets our 128-bit target. The wallet derivation, a hash-based fallback and the ledger assumptions are now specified;
the fallback's security is still a sketch. End-to-end 128-bit security is not yet established."

## 7. Checks run

- `proof_e2_e2e.py` (revision 1, `python3 -I`, standard library only): 25 of 25 checks; output `proof_e2_e2e.out`,
  unchanged. It recomputes Theorem 1-Q / 1-Q' from the printed formulas in 60-digit decimals (E1), the composition and
  the per-query criterion (E2, E3), the classical counterpart and premise R (E4), round-trips both backup encodings
  with real SHAKE256 (E5), checks the framing and lengths (E6), the fallback parameters, bytes, vB and hash counts
  (E7), the ledger estimates (E8) and the end-to-end composition (E9). Its E2, E4 and E9 figures are revision 1's
  (eps_seed without the 2^-k_in term, premise R with clause (R-b), Adv_fb without the hiding term); they are kept as
  the record and superseded by `proof_e2_r8.out`.
- `proof_e2_r8.py` (new for revision 2 and the two main notes' revisions 8 and 6): output `proof_e2_r8.out`. R1 the
  single-chain rows with the 632 constant; R2 Lemma W with the root inputs in S; R3 the classical total; R4 the
  premise R toys; R5 the Grover thresholds; R6 the F3 hiding term and the end-to-end composition; R7 Nakamoto's
  smallest tiers; R8 the constant of Zhandry's Corollary 7.5; R9 the text of the three notes. Section 9 gives the
  count and the reruns.

## 8. Prior work and credit

- The round-8 external reviewer (summary in `REVIEW-R8.md`) set this work order and contributed: the 320-bit
  recommendation and the criterion s >= 256 + log2 N_W + log2 c; the observation that u_w = H(S_w) is a fingerprint and
  gives no tweak; the ML-DSA key-generation bottleneck (FIPS 204's 32-byte xi, rho in the public key); the illustrative
  composition and its figures -24.13 / -16.13, reproduced here (since revision 2 they are the k_in >= 384 row; at the
  minimum k_in = 320 they become -23.97 / -15.97); the list of ledger items; and, in round 7, the
  counterexamples that shaped the Good-event lemmas this note composes with.
- The fifth AI check (`PROOF-E2-CHECK5.md`) found the root-generation gap in Lemma W, the false ledger sentence,
  the missing hiding term in the F3 sketch, the uncharged clause of premise R (and computed that charging it would
  cost 2^-84 at q = 2^128), and the attack-based reading of F1; revision 2 answers each (section 9).
- One-way to hiding: Unruh, EUROCRYPT 2014; Ambainis, Hamburg and Unruh, CRYPTO 2019 (Theorem 3).
- FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), NIST SP 800-208 (LMS and XMSS), RFC 8391 (XMSS), NIST SP 800-90A (DRBGs).
- Hash-based signatures: Hülsing 2013 (W-OTS+); Hülsing, Rijneveld and Song 2016; Bernstein et al. 2019 (SPHINCS+);
  Hülsing and Kudinov 2022.
- Bitcoin: BIP-32, BIP-39, BIP-141, BIP-350 (bech32m), BIP 54 (Consensus Cleanup), CVE-2012-2459; Lerner 2018.
- Ledger: Nakamoto 2008; Garay, Kiayias and Leonardos 2015; Pass, Seeman and shelat 2017; Gaži, Kiayias and Russell
  2020; Dembo et al. 2020; Guo and Ren 2022; Grunspan and Pérez-Marco 2018; Heilman et al. 2015.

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
