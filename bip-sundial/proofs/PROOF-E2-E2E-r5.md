# Sealed epochs (E2): end-to-end items (wallet derivation, fallback, recovery, ledger)

Status: revision 5 (2026-12-05), written by an AI agent. **No human cryptographer or Bitcoin Core developer has
reviewed this note.** Revision 1 answered the "End-to-end work" section of the round-8 external review
(`REVIEW-R8.md`). An AI agent checked revision 1 (`PROOF-E2-CHECK5.md`); revision 2 answered that check (section 9).
The round-9 external review (`REVIEW-R9.md`) examined revision 2; revision 3 answered it (section 10). A sixth AI check
(`PROOF-E2-CHECK6.md`) examined revision 3; revision 4 answered it (section 11). The round-10 external review
(`REVIEW-R10.md`) examined revision 4 together with `PROOF-E2.md` revision 10 and `PROOF-E2-QROM.md` revision 8.
**Revision 5** (this file; revision 4 is kept as `PROOF-E2-E2E-r4.md`, revisions 1 to 3 as `-r1`, `-r2`, `-r3`) answers
the round-10 items that belong to this note, in the reviewer's priority order (section 12): recovery first (the
reviewer's alternative-birth attack is written out and run, then repaired by **birth binding** with a recovery theorem),
then the Theorem F repairs, then Lemma W. The main notes are revised by another author; where this revision needs a
change there (the DESC wording, the counts of Lemma BB in the AC proof), it says so and does not make it. A draft of
revision 5 (kept as `PROOF-E2-E2E-r5-draft.md`) was checked once by an AI agent, `PROOF-E2-CHECK7B.md`: no break, no
error, three gaps (the reason given for not counting the restore scan's tree values as targets, the time-dependent
masked set of Theorem RC, the unquantified recovery window) and several unclear points. The **final pass** of
revision 5 answers every finding (section 13, script `proof_e2_r11b.py`); no figure moves. **The final pass's own
changes have not been checked by anyone, and no human has checked any of it.**

Round 10's verdict on revision 4, for context: the theorem's own terms, **conditional GO retained**; Theorem F **"not
yet correct as written"** (no forgery found, arithmetic right; hypothesis, coupling, extraction and timing repairs
needed); **end to end NO-GO**: the recovery scan does not discharge DESC (a counterexample), the optional v2 form of
Lemma W is false under its written entropy premise, and recovery and ledger composition are incomplete. Statuses used
here: **proved in draft** (a proof is written here, checked by no one), **sketch** (the shape of the argument, steps
missing), **specification** (a design choice), **assumption** (stated, not provable), **withdrawn**, **not met**.

What this note claims (numbers from `proof_e2_e2e5.py`, output `proof_e2_e2e5.out`, and for the final pass
`proof_e2_r11b.out`; earlier figures from
`proof_e2_e2e3.out`, `proof_e2_r10.out`, `proof_e2_e2e.out` and `proof_e2_r8.out`):

- **(a) Wallet root and derivation: specification** (section 2). A 40-byte root computed once from entropy inputs
  with at least k_in = 320 bits of min-entropy, under assumption A_ent; a versioned 32-word backup; one derivation
  function. **Revision 5:** the address secret's label now includes the address's birth (e_0, pcode, chain variant),
  rule RC0 (2.3, 5.4); no on-chain byte changes.
- **(b) Lemma W: proved in draft** (section 3). Revision 5 rewrites step 5 through the step-4 coupled query x' (the
  round-10 repair); the v1 sum form and its figures are unchanged. **Revision 4's v2 form and the max form are
  withdrawn** under A_ent as stated (the reviewer's counterexample: real 2^-289 against about 2^-315 claimed; a toy
  where the max form fails, 23/128 > 1/8); v2 is restated with N_W kept in the source-input term, and both old forms
  are restated under a stronger pointwise premise A_ent^pw. Composed with the single-chain D40 bound at
  s = k_in = 320: **2^-23.973593 (budget I) and 2^-15.974477 (budget II) at Q = 2^128** for revision 4's design (the
  round-9 reviewer's recomputation); with revision 5's birth binding (Lemma BB's re-count), the recovery event Spoof
  and Theorem F's terminal calls charged, **2^-23.972237 and 2^-15.974472**; max log2 B(Q)/Q = -151.972 / -137.000;
  criterion met.
- **(c) F3 fallback: Theorem F repaired, figures unchanged** (section 4). Revision 5 writes out the
  independent-coordinate coupling behind Lemma F-L, adds the policy premise W10-F3 (no choice may depend on an
  unreleased F3 value; the reviewer's counterexample gives a hit probability 3/(2N) instead of 1/N), makes the
  randomised target a consistent programming, fixes Lemma S''s domain, makes every key's extraction use a chain of
  positive length (checksum chain k = 80), and states the theorem for a terminal verification with the signing
  history fixed, charging its V_F = 1,237 calls (the draft said 1,236 and missed the intent hash; check 7B):
  **Pr[Forge] <= B_F(Q + V_F)**, still **2^-59.46 at Q = 2^128 and 2^-185 (I) / 2^-169 (II) at Q = 1**, criterion met.
  F3 stays a **stateful** fallback under A_dev.
- **(d) Recovery: specification and a recovery theorem proved in draft** (section 5). The round-10 attack (the attacker
  funds A' = Branch40(Leaf40(0xC6, G || le24(90) || pcode), B) with the public anchor G of an unfunded genuine address
  of birth 100; the restored scan adopts A'; its release of g_12 opens epoch 102 of A) is written out and runs at full
  size (V1). **Repair: birth binding (RC0).** With the birth in the secret label, a program built from public anchors
  with another birth matches nothing the restored wallet computes, so **Theorem RC: RecoveredDesc = OriginallyIssuedDesc
  for every label the scan binds, except on an event Spoof of probability 2^-222.5 (I) / 2^-214.5 (II) at Q = 1 and
  2^-30 / 2^-22 at Q = 2^128** (criterion met). Lemma BB carries Theorem 1-Q' to birth-bound secrets by a re-count (headline
  +0.0014 bit at budget I); a slot coupling that a first draft of this revision said left every constant unchanged
  doubles one per-call mass once the restore scan is counted, and is not used (5.6). Outstanding records are excluded by a rule W1' and a first restored epoch e_R, under a
  network premise NV(W); RC2 is aligned with A_dev (one active device per root); section 5.7 proves in draft that the
  recovery trace satisfies the main theorem's premises, under A_dev and NV(W). **What a restore recovers (final pass,
  check 7B finding 4):** only coins of addresses whose delayed-path window is still open, since RC6 forbids the
  fallback after a restore. The window is L P_alpha blocks from birth: **42.6 days at Lambda = 1, P = 6 and 10.6 days
  at Lambda = 4, P = 6** (up to 2.8 years at P = 144); a later restore freezes that address's coins for good, late
  payments included. A sweep rule (RC8) bounds the exposure; liveness after a restore is still not proved.
- **(e) ML-DSA: corrected in revision 3** (section 4.2, 4.3); unchanged.
- **(f) Ledger: assumption** (section 6). Revision 5 corrects the wording about Fork: it is **redefined** with the
  first valid published body (not merely enlarged), body availability (AV) and content binding (CB) are separate
  premises, and only under both is Fork a reorganisation or an eclipse (Fact F2 of `PROOF-E2.md` 2.2).
- **(g) End to end: still not established** (section 7).

## 1. Notation and the criterion

`PROOF-E2.md` (revision 10, the one round 10 reviewed; revision 11 for Fork, AV, CB and the DESC wording) and
`PROOF-E2-QROM.md` (revision 8; revision 9's section 9.7 for birth binding) give the specification, the model and
the bounds used here. SH(d, m, n) is the first n bytes of SHAKE256(byte(len(d)) || d || m).
B_E2(Q) is the whole displayed bound of Theorem 1-Q (SP) or 1-Q' (AC) for format D40 at n_v = 40, constants
included, with Adv_fb^Q kept apart. **Q counts every oracle call made by anyone other than the owner** (the
adversary's quantum calls and the validators' and relays' classical calls; `PROOF-E2-QROM.md` section 0). Budget I:
N_A = 2^32 (sum of address caps assigned at setup), N_T' = 2^36 tree-hash evaluations, N_I = 2^40 intents; budget II:
2^40, 2^44, 2^44. N_W wallets: 2^32 with budget I, 2^40 with budget II. N_fb, the number of F3 leaves, is at most
N_T' (one per candidate). Revision 5 adds N_beta, the number of births per label fixed at setup (2.3, RC0):
N_beta <= 2^20 x 44 = 2^25.46, and N_X <= 2^40, the number of distinct D40 programs that restore scans compare, over
**every chain view any scan reads** (blocks later reorganised away included; final pass, check 7B finding 7; 5.5).

**Per-query criterion:** B(Q) <= Q 2^-128 for every 1 <= Q <= 2^128. Every bound here is built from polynomials in Q
with nonnegative coefficients by square roots, sums, products and squares, so log2(B(Q)/Q) is convex in log2 Q and
the endpoints decide (`PROOF-E2-QROM.md` section 6; each script also checks convexity on a grid).

The single-chain AC row (the 190.82 vB deployment) is the one composed below: B_E2(2^128) = 2^-24.529242 (I) and
2^-16.530315 (II). With revision 5's birth binding, Lemma BB (5.6) changes three counts of that theorem and adds Spoof,
and the same row becomes 2^-24.527598 (I) and 2^-16.530308 (II) (`proof_e2_e2e5.out` V5).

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
     or signs); after a restore, no device that held the root before the restore acts again. Revision 5 (round 10,
     point b): RC2 now says the same thing as a rule, **one active device per root**; revision 4's RC2 allowed several
     devices with disjoint label ranges, which this clause does not allow.
  2. *No rollback or copy of signing state.* The non-volatile state that records which F3 keys have signed (RC5) is
     never restored to an earlier value or copied to another device.

  No rule can enforce A_dev: a device cannot observe another live device that holds the same root, and it cannot detect
  that its own non-volatile memory was rolled back (NIST SP 800-208 treats the same problem as a property of the
  cryptographic module). Like A_ent, A_dev is an assumption on the hardware and on how the owner handles it. It is
  used by Theorem F (4.7) and by the recovery theorems (5.5 to 5.7); Lemma W and the delayed-path theorems do not use
  it.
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
descriptors**; section 5 says what a restore does without them. It needs no other wallet data either: the birth
space and the label cap are constants of the version (2.3).

### 2.3 The derivation function

    Der(d, lambda) = SH(d, byte(ver) || u (16) || R (40) || lambda, out_len(d)),   d in the set D_QW1 below,

with ver the backup version, u = 16 zero bytes in v1 and the stored public tweak in v2, and lambda a label of fixed
length per domain d.

| Domain d | Label lambda (fixed length) | Output | Use |
|---|---|---|---|
| QW1/e2addr | le32(account), byte(c), le32(idx), **le24(e_0), byte(pcode), byte(vf)**: 14 bytes (revision 5; was 9) | 40 | t_alpha (n_v = 40), bound to its birth (RC0) |
| QW1/fbpub | account, c, idx, le32(cand): 13 bytes | 32 | public seed P of the fallback leaf (4.5) |
| QW1/fbsk | account, c, idx, cand, byte(o), le16(k): 16 bytes | 40 | fallback one-time key o, chain k |
| **QW1/fbrnd** (revision 3) | account, c, idx, cand, byte(o): 14 bytes | 40 | fallback randomiser R_o of one-time key o (4.5) |
| QW1/mldsa | account, c, idx, cand: 13 bytes | 40 | only for the ML-DSA variant F2 (4.3), not recommended |
| QW1/backup | none | 4 | checksum (2.2) |
| QW1/root | none; the message is u (16) \|\| e (at least 128 bytes) | 40 | the root R (2.1, K0) |

Every derivation input is 80 to 82 bytes (revision 5: QW1/e2addr grew from 77 to 82), one Keccak-f call; every QW1/root input is at least 153 bytes; the SH
framings of the domains are prefix-free, so inputs of different domains never coincide (`proof_e2_e2e3.out` A11).

**Birth binding (revision 5, rule RC0 of 5.4; round 10).** The birth of an address is beta = (e_0, pcode, vf): its
birth epoch, its pcode (hence the epoch period P_alpha, Lambda and the tier) and a variant byte vf (0x01: format D40,
single chain; 0x02: D40, two chains; other values reserved). t_alpha = Der("QW1/e2addr", account, c, idx, beta), so
every chain value of the address depends on its birth. The **birth space** is fixed for every wallet by the protocol
version, not per wallet (final pass, check 7B finding 5: the 32-word backup holds R only, so a restore must be able to
recompute the space without any other input): e_0 in [E_act(P), E_act(P) + 2^20) with **E_act(P) = floor(H_act / P)**,
H_act a constant of QW1 version 1 (the activation height of format D40) and P the epoch period named by the pcode;
every valid pcode (22 values); both variants; N_beta <= 2^20 x 44 = 2^25.46 births per label. 2^20 epochs are 119.6
years at P = 6, and the window fits the 24-bit e_0 field for any H_act below 94,371,840 (`proof_e2_r11b.out` C5). A
birth outside it is never issued and never recognised. **Label cap.** Likewise the labels a root may use are fixed by
the version: (account, c, idx) in a fixed lexicographic **index order**, the first **C_lab** of them (C_lab a constant
of QW1 version 1, for example 2^10). The population budgets bound N_A, the sum of the caps, so with one cap per root
budget I (N_A = 2^32) covers 2^32 / C_lab roots that hold E2 addresses; N_W in Lemma W counts every root and may be
larger, which only makes the seed term conservative. A root that needs more labels is a new root. The fallback labels (QW1/fbpub, fbsk, fbrnd)
are **not** birth-bound: B depends on (account, c, idx, cand) only (5.4 says why). No on-chain byte changes: the birth
is already in the leaf script.

Rules:

- **K1 (one reader).** R is read only by Der. Nothing else hashes, stores in a hot device, or exports R or a function
  of R computed outside D_QW1. No fingerprint of R: a wallet identifier is random, or a Der output.
- **K2 (no short intermediate).** Every secret is one Der call from R. No secret intermediate shorter than 320 bits
  exists (this withdraws, for E2, `spec.md` 10.1's split of a 64-byte account value into two 32-byte seeds).
- **K3 (distinct labels).** A label of a domain names one value of one purpose. Under W9 a discarded tree candidate
  is replaced by the next cand value, never by a reused label. Section 5 adds the recovery rules that make K3 hold
  across restores (RC0 to RC3): **no derivation label is reassigned to a different address or creation descriptor**;
  a restore recomputes labels, and under RC0 a recomputed label names the same birth, hence the same address.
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
2^108 at 256 bits and 2^32 / 2^40 wallets; 2^144 / 2^140 at 320 bits). With independent tweaks the root-domain target
count is the largest tweak multiplicity, 1 except with probability about N_W^2 2^-129. **Revision 5 (round 10):** the
tweak does not shrink the entropy-source term under A_ent as stated, because A_ent bounds an average guessing
probability and an adversary can pick, after seeing its side information, the one wallet whose input it learnt (3.2,
step 5); that term keeps the factor N_W. So at s = k_in = 256, v2 gives 2^34 (I) and 2^42 (II) at Q = 2^128, not
revision 4's 2^3 (`proof_e2_e2e5.out` V7), and at 320 bits it gives 2^-24.125560 / 2^-16.126493, slightly better than v1.
A tweak does not rescue 256 bits under the per-query criterion. At s = 320 the term is negligible either way.
**Recommendation: v1 (320 bits, no tweak) as the default.**

## 3. (b) Lemma W: from seed-derived values to the independent-uniform experiment

### 3.1 Statement. Status: proved in draft (revision 3 adds the four round-9 repairs; revision 5 rewrites step 5 and withdraws the v2 and max forms under A_ent; unchecked).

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

    v1: eps_seed = N_W (2^-s + 2^-k_in),                    delta_seed = N_W^2 (2^-(s+1) + 2^-(k_in+1))
    v2: eps_seed = N_W 2^-k_in + mult 2^-s,  mult = 1 + N_W^2 2^-129 (expected largest tweak multiplicity),
                                                            delta_seed = N_W^2 (2^-(s+129) + 2^-(k_in+129))

Revision 2's factor 1 / (1 - delta_seed) is gone: the projected conditioning of step 6 makes the statement exact.

**Withdrawn in revision 5 (round 10).** Revisions 3 and 4 also stated (i) a v2 form eps_seed = mult (2^-s + 2^-k_in),
with the tweak multiplicity on the entropy term too, and (ii) a "max form" eps_seed = N_W max(2^-s, 2^-k_in). Both are
**false under A_ent as written**, because A_ent clause 2 bounds an average guessing probability, and an adversary
chooses its query after seeing its side information. (i) The reviewer's counterexample: N_W = 2^32 wallets with
independent 330-bit inputs, each disclosed to the adversary with probability 2^-321; every wallet meets clause 2 with
k_in = 320, yet with two calls the adversary outputs a derived value of some wallet with probability 2^-289.00, while
form (i) bounds it by 2^-314.53 (our count; the reviewer wrote "about 2^-315"); the v2 form above gives 2^-284.00
(`proof_e2_e2e5.out` V7). (ii) The reviewer's toy: one wallet, 16 inputs, root space 8, input revealed with
probability 1/16: the guessing probability is 31/256 < 1/8, but the adaptive strategy (query the root input if
revealed, else guess the root) hits S with probability 23/128 > 1/8 = max(2^-s, 2^-k_in); the sum form, 63/256,
holds. **Both forms hold under a stronger premise A_ent^pw (pointwise):** for every value of (Z, the tweaks, the other
wallets' inputs), the probability of guessing e_w is at most 2^-k_in. Under A_ent^pw the bound of step 5 holds
conditionally on the view, and the max over the two domains can be taken view by view. A_ent^pw is not adopted: it is
harder to argue for real devices, and no headline uses it.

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

**Step 5 (the guessing probability; rewritten in revision 5, round 10).** Revision 4 bounded Pr_G[x in S] by saying
that the adversary's state at the measured call is independent of the entropy inputs and of the roots, off G_seed
included. Off G_seed that claim has no support (the G-run is not an ideal run there), and the round-10 reviewer asked
for the step-4 coupling instead. Let x be the measured input of a uniformly chosen adversary call in the G-run, and
**x' the measured input of the same call in Sim(G, D', rho, u, Z)**, with D' the coupled table of step 4. On G_seed the
two runs are the same run, so x = x' there, and

    p P_guess|G = Pr[G_seed and x in S] = Pr[G_seed and x' in S] <= Pr[x' in S].

x' is a randomised function of (G, D', rho, u, Z) alone. The triple (G, D', rho) is **conditionally independent of
(e, R) given (u, Z)** (final pass, check 7B finding 9: the draft wrote "given (e, R, u, Z), (G, D', rho) is
independent of (e, R)", which is not the statement used): rho by construction; G because H is independent of e (A_ent clause 1) and the roots are H at the root inputs
only, so H outside the root inputs is uniform whatever (e, R) is, and G (H outside S, fresh on S) is then a uniform
function; D' by step 4 (uniform given (G, rho, u, Z, e, R)). So x' depends on the entropy inputs and roots only
through (u, Z). x' lies in exactly one domain:

- **a QW1/root input** is in S only if it equals ("QW1/root", u_w || e_w) for some w. For each w that is a guess of
  e_w from (u, Z) and independent randomness, so at most 2^-k_in by A_ent clause 2; over all wallets at most
  **N_W 2^-k_in**. The tweak does not reduce this term under A_ent: its bound is an average, and an adversary that
  learnt one wallet's input from Z picks that wallet (the counterexample in 3.1).
- **a derivation input** with tweak field u(x') and root field r is in S only if r = R_w for some w with
  u_w = u(x'). Given (e, u, Z) each R_w is H at its root input, uniform and independent of (G, D', rho), so the
  probability is at most E[#{w : u_w = u(x')}] 2^-s <= **mult 2^-s**, with mult = N_W in v1 and the expected largest
  tweak multiplicity 1 + N_W^2 2^-129 in v2 (the adversary may pick the most frequent tweak).

Hence **p P_guess|G <= Pr[x' in S] <= N_W 2^-k_in + mult 2^-s = eps_seed**; in v1 that is the reviewer's
N_W 2^-k_in + N_W 2^-s, and every figure of 3.3 is unchanged. (`proof_e2_e2e5.out` V7 checks the final inequality
exactly on a toy with two wallets, entropy space 16 and root space 16, over every one-call strategy: worst 225/2048
against the bound 1/4.) Revision 4's sentence "Pr_G[x in S] <= mult max(2^-s, 2^-k_in)" is withdrawn with the max form
(3.1).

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

### 3.3 Composition with Theorem 1-Q', Theorem F and the recovery event (repair 4; revision 5 adds birth binding)

E_ideal satisfies the hypotheses of Theorem 1-Q' except premise R (a): its failure, two equal candidate fallback-leaf
inputs, has probability **delta_R <= N_T'^2 2^-257** (3.4), and revision 2 did not charge it. So
Pr_ideal[BAD and not Fork] <= B_E2(Q) + delta_R + Adv_fb^Q, and with q_D <= Q:

    Pr_real[BAD and not Fork] <= ( sqrt( B_E2(Q) + delta_R + Adv_fb^Q ) + 2 Q sqrt(eps_seed) )^2 + delta_seed.

**Revision 5.** With birth binding, B_E2 is replaced by B_E2^BB of Lemma BB (5.6), whose displayed form already
includes the recovery event Spoof of Theorem RC (5.5), and Adv_fb^Q by Theorem F's B_F(Q + V_F) (4.7). The event
"(BAD or Spoof) and not Fork" is admissible (Spoof is decided by the chain views the scans read, which are public
transcript and owner state, and by the owner's Der values), so
Lemma W carries it in the same way:

    Pr_real[(BAD or Spoof) and not Fork] <= ( sqrt( B_E2^BB(Q) + delta_R + B_F(Q + V_F) ) + 2 Q sqrt(eps_seed) )^2
                                            + delta_seed.

Single-chain D40, AC (`proof_e2_e2e3.out` A6 and `proof_e2_e2e5.out` V5; Adv_fb^Q either symbolic, set to 0, or
Theorem F of 4.7, which changes no printed digit):

| Root and form | Wallets (budget) | Bound at Q = 2^128 | Crossover | max log2(B/Q) | Verdict |
|---|---|---|---|---|---|
| s = k_in = 320, v1, sum form | 2^32 (I) | **2^-23.973593** | 2^139.9868 | -151.974 | met |
| s = k_in = 320, v1, sum form | 2^40 (II) | **2^-15.974477** | 2^135.9872 | -137.000 | met |
| **revision 5 design:** birth binding (Lemma BB re-count, 5.6), Spoof charged (5.5), Theorem F at Q + V_F, v1, sum form | 2^32 (I) / 2^40 (II) | **2^-23.972237 / 2^-15.974472** | 2^139.9861 / 2^135.9872 | -151.972 / -137.000 | met |
| same, Spoof added outside the square root instead (5.6, third route) | 2^32 / 2^40 | 2^-23.947031 / 2^-15.947898 | 2^139.9735 / 2^135.9739 | -151.947 / -137.000 | met |
| same, slot coupling with its corrected leaf mass 2 N_A (5.6) | 2^32 / 2^40 | 2^-23.829230 / 2^-15.830072 | 2^139.9146 / 2^135.9150 | -151.829 / -137.000 | met |
| s = k_in = 320, v1, max form | 2^32 / 2^40 | (2^-24.125560 / 2^-16.126493) | | | **withdrawn** under A_ent (3.1); holds under A_ent^pw |
| s = k_in = 320, v2 (revision 5 form) | 2^32 / 2^40 | 2^-24.125560 / 2^-16.126493 | | -152.126 / -137.000 | met |
| s = k_in = 256, v1 (revision 2, `proof_e2_r8.out` R2) | 2^32 / 2^40 | 2^35.0 / 2^43.0 | 2^110.5 / 2^106.5 | -93.0 / -85.0 | **not met** |
| s = k_in = 256, v2 (revision 5 form) | 2^32 / 2^40 | 2^34.0 / 2^42.0 | | -94.0 / -86.0 | **not met** (revision 4's 2^3.0 came from the withdrawn form) |

The first two rows are the round-9 reviewer's recomputation (-23.973593 / -15.974477), reproduced to six decimals;
they are the figures for revision 4's design (label-only address secrets). The third row is the design this revision
adopts: birth binding moves the headline by +0.001356 bit (I) and +0.000005 bit (II), through the chain-target count
m N_beta of Lemma BB's re-count (5.6); the recovery event Spoof and Theorem F's V_F = 1,237 terminal calls move no
printed digit. The next two rows are the other two valid ways to charge the restore scan; both are weaker
(`proof_e2_e2e5.out` V5). The v2 rows at 320 bits coincide with revision 4's max-form row by arithmetic
(N_W 2^-320 + 2^-320 against N_W 2^-320); they are not that form.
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
For the F3 leaf, revision 5's rule W10-F3 (below) allows only self-tests that always pass, so in an honest run only the
salt rule discards, and the accepted candidate of a label is a function of public salts (5.4 uses this).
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

**Rule W10-F3 (revision 5, round 10: no secret-dependent F3 selection).** Every choice of the wallet and the signer
that concerns F3, namely **candidate acceptance, timing, the choice of the one-time key index, the choice of the
intent to sign, and the decision to release a signature**, is a function of the chain, the messages seen (UTXOs
included), the schedule, owner random bits drawn independently of every F3 value, the public F3 values (P, R_fb, path
nodes already published) and the F3 values already released in signatures. No predicate of an unreleased F3 value
(a chain value or chain end, a key commitment, an inner node, a randomiser R_o, or the digest of a key that has not
signed) may influence a choice or its timing. **A self-test is allowed only if it always passes in an honest run**: it
recomputes a value by a second route and compares (an equality that holds with probability one); a failure means a
fault and stops the device, which is outside the model. W10 of `PROOF-E2.md` applies to F3 through this rule, and
**W9 is subordinate to it**: an F3 candidate is discarded only because its salt repeats one of the wallet's earlier
salts, never because of a test outcome that can differ between honest candidates. Why the rule is needed (the round-10
reviewer's counterexample to Lemma F-L under a broad reading of W9): a wallet builds two candidates and keeps the first
whose chain value c_0 at (o, k) = (0, 0) has first bit 0, and the choice is public; an adversary that queries the kept
candidate's chain tweak at the all-zero value hits the hidden c_0 with probability **3/(2N)** instead of 1/N
(N = 2^320; exact on a toy with N = 16 in `proof_e2_e2e5.out` V6). It is not a forgery, but it makes a hidden value
non-uniform, and Lemma F-L (4.7) is false under that policy. Timing leaks of the same kind (a signer whose speed
depends on hidden values) are implementation side channels and are not covered.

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
   given next salt at most 2^-128 (1 + 2^-63)). "Earlier" means earlier in the fixed index order of 2.3, over every
   label below C_lab, created or not (final pass: RC3 needs this to recompute the accepted candidates after a
   restore); the sample is the same.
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
digits     80 base-16 digits of d[o], then a 3-digit base-16 checksum of sum(15 - digit) (as in RFC 8391),
           every value written most significant first: chains 0 to 79 take the digest's nibbles high nibble first,
           chains 80, 81, 82 take the checksum's digits most significant first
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

### 4.7 Theorem F (F3 revision 3 in the QROM). Status: proved in draft (new in revision 3; repaired in revision 5 after round 10; unchecked).

**Round 10 on revision 4's Theorem F:** "not yet correct as written". The reviewer found no concrete forgery against the
randomised F3 in the intended experiment and confirmed the numerical bound and the per-query arithmetic, and asked for
six repairs: (1) write out the coupling behind Lemma F-L; (2) an owner-policy premise, since a broad reading of W9
makes Lemma F-L false (3.4, rule W10-F3); (3) the randomised target as a consistent programming; (4) an explicit
domain for Lemma S', with every honest evaluation accounted for; (5) an extraction that never relies on a zero-length
chain walk; (6) a precise verification experiment. Revision 5 makes the six repairs below. No parameter and no bound
changes; Q gains the V_F calls of one terminal verification.

**Setting.** The ideal experiment E_ideal of Lemma W: every Der value (P, x[o][k], R_o) is an independent uniform
string. There are N_fb <= N_T' F3 leaves (one per tree candidate, discarded candidates included). Hypotheses (the
round-10 reviewer's list, each kept explicit):

- **RC5 (one signature per key):** at most one signing intent per one-time key (leaf, o), globally (section 5).
- **A_dev (devices and signing state; revision 4):** no undetected clone of a signer and no rollback or copy of its
  non-volatile signing state (2.1). A_dev is what makes one-time use hold; RC5 and RC6 are effective for that invariant
  under A_dev, and no rule can check A_dev. Without it a key may sign twice and the bound below says nothing.
- **Ideal derivation:** independent uniform Der outputs, the randomisers included (Lemma W carries this to real
  wallets).
- **FB-R** (4.5), including the rule that no owner evaluation on a real key's digest prefix happens before that key
  signs.
- **W10-F3** (3.4, revision 5): no wallet or signer choice, and no timing, depends on an unreleased F3 value;
  self-tests always pass.
- **Validation as in 4.5:** exact lengths and encodings, and the index rule o < 2^h = 4 (revision 4).
- **Chosen messages:** the adversary chooses, adaptively, every intent the owner signs.
- **The terminal verification experiment** below (revision 5).
- **Q** counts every non-owner oracle call (the adversary's, validators' and relays'; section 1); the terminal
  verification's V_F calls are added to it. ROM and QROM as in `PROOF-E2-QROM.md`.

**The terminal verification experiment (revision 5; round 10, extraction B).** The run is played to its end. Every
validator call made during the run is a non-owner call counted in Q. Then, with the signing history fixed (each
one-time key has signed once, with a recorded intent and digits, or not at all), a challenger runs the 0xC8 verifier
once, classically, on the first spend in the run's order that validators accepted during the run and whose intent the
owner never signed with that leaf. **Forge** is the event that this terminal verification accepts. *Reduction from the
protocol experiment:* verification is a deterministic function of the witness, the intent and H, and H is one fixed
function in the real experiment, so a spend that validators accepted during the run is accepted again at the end; the
protocol forgery event therefore equals terminal Forge, and the only cost is the terminal verification's calls,
**V_F <= 1,237** (at most 1,230 chain steps under the checksum, the intent hash I = SH("SE2/intent", T, 64), one
digest, one key commitment, two nodes, the leaf and the branch; `proof_e2_e2e5.out` V6 counted 1,236 without the
intent hash, check 7B's nit, and `proof_e2_r11b.out` C4 recounts 1,237: no printed digit moves). *Why:* in revision 4 the extraction read the validators' interleaved calls, and
under call-by-call interleaving (a digest evaluated while its prefix was still masked, the owner then signing another
intent, chain computations continuing after an exposure) a rare transcript escaped step 5.3's case "an open digest
point returned its target", because digest-mask coincidences are not in B_mask. The reviewer called this a gap in
event inclusion, not a useful forgery. The extraction below reads only the terminal calls, made with every key's status
and every mask constant.

**Forge, more precisely:** the terminal verification accepts, for the committed S_fb of some leaf, a fallback spend
with intent I* that the owner never signed with that leaf. (A different transaction with an owner-signed intent is the
intent-collision event B_I, charged in B_E2 with N_I counting fallback-signed intents too; a spend through a leaf other
than the committed one is the tree event, charged in B_E2's tree term, whose N_T' counts every F3 Leaf40 evaluation.)

**Theorem F (revision 5).** In E_ideal, for every adversary making Q non-owner calls,

    Pr[Forge] <= B_F(Q + V_F),   V_F = 1,237,
    B_F(Q) = ( sqrt( 8 (Q + 1)^2 2^-320 + B_mask ) + 2 Q 2^-160 )^2 + N_fb^2 2^-257,   B_mask <= 4,987 N_fb 2^-320.

B_F is revision 4's bound, kept with its count 4,987 = 4 x 83 x 15 + 4 + 3. At Q = 2^128, B_F(Q + V_F) is
**2^-59.4569** (2^-59.456893394) at both budgets; at Q = 1 it is **2^-185.00 (I) and 2^-169.00 (II)**, as B_F(1) was; it
reaches one at 2^157.73; max log2(B_F(Q + V_F)/Q) is -185.0 (I) and -169.0 (II), so the per-query criterion is met
(`proof_e2_e2e5.out` V6 at V = 1,236 and `proof_e2_r11b.out` C4 at V = 1,237, the same digits; `proof_e2_e2e3.out` A5
for B_F itself). *Convexity with the shift.* Write a = 8 2^-320,
b = B_mask, k = 2 2^-160, d = N_fb^2 2^-257 and Q' = Q + V. Then B_F(Q')/Q = (a (Q' + 1)^2 + b + k^2 Q'^2 + d) / Q
+ 2 k sqrt(a (Q' + 1)^2 + b) + 2 k V sqrt(a (Q' + 1)^2 + b) / Q. The first part is a polynomial in Q with nonnegative
coefficients divided by Q, a sum of terms c / Q, c and c Q, hence convex on Q > 0; the second is the norm of an affine
function of Q, convex; in the third, with u = 1/Q, sqrt(a (Q' + 1)^2 + b) / Q = sqrt(a (1 + (V + 1) u)^2 + b u^2) is a
norm of an affine function of u, convex and nondecreasing for u >= 0, composed with the convex u = 1/Q, hence convex.
So B_F(Q + V)/Q is convex on Q > 0 for every V >= 0, and the endpoints Q = 1 and Q = 2^128 decide (V6 also checks it on
a grid).

Multi-target over the whole population is inside the statement: N_fb enters only through B_mask and the seed-collision
term, because every target has its own tweak and one call carries one tweak, so it can match at most one target.
(Tweaking every hash by its position is the idea behind the tweakable hashes of the SPHINCS+ line of work; revision 3
credited it to Hülsing, Rijneveld and Song, PKC 2016, a paper we have not read, so that attribution is from memory
only. The argument here does not depend on it.) Intent collisions between a fallback-signed intent and another template
are B_E2's intent term, with N_I counting fallback-signed intents too; even N_I = 2^60 moves no printed digit of B_E2
(`proof_e2_check6.out` K9).

**Proof.** It reuses two lemmas of `PROOF-E2-QROM.md`: Lemma H (the adaptive hybrid in its projected form: if the
oracle at call k differs from H only on a set S_k fixed by the setup data and the release record, then
sqrt(Pr_H[E and Good]) <= sqrt(Pr_G[E and Good]) + 2 sum_k sqrt(mu_k^Good)) and Lemma S' (staged marked search with
openings and withdrawals: at most 8 (Q + 1)^2 lambda, from Zhandry's bound).

*Step 0 (distinct public seeds).* Good_P: all P values are distinct. Pr[not Good_P] <= N_fb^2 2^-257. On Good_P every
owner point of F3 has its own domain and tweak: chain points (P, o, k, j), key-commitment points (P, o), node points
(P, l, i), and digest points (P, o).

*Step 1 (the hidden set and the masked run).* At time t, S(t) holds:

- the chain point (P, o, k, j, c_j) whenever the owner coordinate c_j is not exposed (below the signed digit if key o
  has signed, every position if it has not);
- the key-commitment point of a key whose chain ends are not exposed, and every node point whose input holds a
  coordinate that is not exposed;
- for each key o that has not signed, the whole prefix set Pre_o = { digest inputs beginning P || o || R_fb || R_o }.

S(t) is a function of the setup data and of the release record (which keys have signed, with which digits); no call
writes it, and during the terminal verification it is constant. The **masked run** answers every non-owner call at x
in S(t) with R(x), from an independent uniform table R sampled at setup, and every other call with H; the owner
evaluates with H. Lemma H's hypotheses (`PROOF-E2.md` 5.2), written out for this S(t) (revision 4, check 6 finding 2):

- **H1.** S_k = S(t_k) is a function of computational-basis registers: the setup data (every Der value, hence P, the
  owner chain values, key commitments, nodes and R_o, all fixed at setup in E_ideal) and the **release record** (for
  each key that has signed: its index, the signed intent, its digits). The release record is written only by the
  owner's classical signing steps, between calls; the intent it records is a classical message the adversary output
  and the owner measured. During call k these registers are read-only controls.
- **H2.** Pi_k decides "x in S(t_k)" from call k's input register (its domain, tweak and value fields) compared with
  those registers: a chain input is in S(t_k) iff its value field equals a hidden owner value at its tweak; a
  key-commitment or node input iff it equals an owner input that holds a value not yet exposed; a digest input iff it
  begins with the prefix P || byte(o) || R_fb || R_o of a key that has not signed. Pi_k does not read the response
  register.
- **H3.** The masked oracle at t_k is one controlled circuit, the same in every hybrid: it reads the same registers and
  the table R, sampled at setup in every hybrid; the owner's signing step is the same classical procedure, with H, in
  every hybrid.

Good_P is a function of the setup data, part of the classical randomness omega, so the projection works as in the QROM
note's Lemma H (multiply the per-omega inequality by 1_Good_P and apply Minkowski's inequality). Lemma H, projected on
Good_P, over the Q + V_F non-owner calls, gives

    sqrt(Pr[Forge and Good_P]) <= sqrt(Pr_G[Forge and Good_P]) + 2 sum_k sqrt(mu_k),
    mu_k = Pr_G[Good_P and call k's measured input is in S(t_k)].

*Step 2 (Lemma F-L through the independent-coordinate coupling; rewritten in revision 5).* **The auxiliary experiment
E_aux.** Sample independently and uniformly, for every leaf: every labelled owner coordinate, namely for each one-time
key o and chain k the 16 chain coordinates c_0 = x[o][k], c_1, ..., c_15 = y[o][k]; the key commitments pkc[o]; the
node values n(1, 0), n(1, 1) and R_fb = n(2, 0); the randomisers R_o; and the digest targets t_o; together with a
uniform function H_0. Let H be H_0 **programmed at the owner points, one point per tweak**:
H(QFB/chain, P || o || k || j || c_j) = c_{j+1}; H(QFB/pk, P || o || c_15 of the 83 chains) = pkc[o];
H(QFB/node, P || 1 || i || pkc[2i] || pkc[2i + 1]) = n(1, i); H(QFB/node, P || 2 || 0 || n(1, 0) || n(1, 1)) = R_fb;
and, at key o's signing, H(QFB/msg, x_o) = t_o (step 3). On Good_P the programmed points are pairwise distinct whatever
the coordinates are, because each carries its own tweak, (P, o, k, j), (P, o) or (P, l, i), with its own P. So H is a
uniform function, the owner values are exactly what the real computation from (x, R_o, H) gives, and **E_aux and E_ideal
have the same law on Good_P**. No owner-value collision term is needed: two coordinates may be equal, but they sit at
points with different tweaks. (`proof_e2_e2e5.out` V6 checks this exactly on a toy, and shows that the coupling fails
when two positions share a tweak: an equal value would be programmed twice.)

**Exposure concerns labelled coordinates.** A coordinate is exposed when a signature releases it or it is computable
from released coordinates and public values by evaluating owner points forward (for a chain, every position at or
above a released digit). A numerical equality between a hidden coordinate and some public string is not a release. A
public output can have hidden inputs: R_fb is public from the leaf script on, while its inputs n(1, 0) and n(1, 1) stay
hidden until a signature path reveals them; a published node value is never called hidden. In the masked run a
non-owner call at an owner point whose input coordinate is hidden gets R; once that coordinate is exposed the point
leaves S(t) and the call gets the programmed value, which is itself an exposed coordinate.

**Lemma F-L (proved in draft).** In the masked run of E_aux, on Good_P, given the public transcript and the
adversary-accessible registers at time t, the coordinates hidden at t are independent and uniform. *Proof.* In E_aux
they are sampled independently of everything else. Everything the adversary, validators and relays receive is H_0 at
non-owner points (independent of the coordinates), R at hidden owner points (independent), or a programmed value at an
owner point whose input is exposed, that value being an exposed coordinate. By W10-F3, every owner choice and its
timing is a function of public data, exposed coordinates and owner random bits independent of the hidden coordinates.
So the transcript and registers are a function of exposed coordinates and of variables independent of the hidden ones,
and conditioning on them leaves the hidden ones independent and uniform. QED. (Under the policy of 3.4's
counterexample this fails: the kept candidate's c_0 has a known first bit with probability 1/2.) Consequently
**mu_k <= 2^-320**: an input of a given domain and tweak lies in S(t_k) only if one 320-bit field equals the single
hidden coordinate at that tweak (for a key-commitment point, all 83 chain ends must match).

*Step 3 (the randomised target as a consistent programming; revision 5).* In the masked run nobody reads H on Pre_o
before key o signs: the adversary and validators get R there, FB-R bars the owner, and W10-F3 bars any owner decision
that depends on H there. At signing the owner's input x_o = P || o || R_fb || R_o || I_s is fixed by the history. In
E_aux the oracle is then **programmed: H(x_o) := t_o**, with t_o sampled at setup, and every later evaluation at x_o,
by anyone (the owner's signing step, validators, the adversary once Pre_o leaves S(t), the terminal verifier), returns
t_o. Since nobody read H at x_o before, the programmed oracle has the law of H. (Revision 4 said "replace d_o by t_o";
the reviewer asked for this consistent form, which also covers later responses at x_o.)

*Step 4 (marked search, Lemma S'; domain fixed in revision 5).* **Domain D = {every non-owner input of QFB/chain, QFB/pk
and QFB/node} U {every well-formed QFB/msg input}.** Owner chain, key-commitment and node points are not in D (steps 1
and 2 handle them). The owner digest point x_o is in D, selected adaptively by the signing, and **withdrawn at key o's
signing, before its prefix opens** (withdrawal processed first, S1'); from then on it answers t_o (step 3). Targets: one
per input, fixed by E_aux's setup sample (S4'): c_{j+1} for a chain input at tweak (P, o, k, j); pkc[o]; n(l, i); and
t_o for every digest input at tweak (P, o), whatever its randomiser field (a forger-chosen R* != R_o is just another
open digest input); lambda = 2^-320. Openings: at setup for every point of D outside the sets Pre_o; Pre_o at key o's
signing, answered from R before that (S3''s segments). **Honest evaluations:** the owner evaluates only at owner points,
which are outside D, and, once per key, at x_o, the permitted signing operation, at the moment of its withdrawal;
validators', relays' and the terminal verifier's classical calls are counted in Q + V_F, each simulated by one quantum
call. No advice depends on H at open points (S2'). Lemma S' gives, in the masked run,
Pr[some classical call at an open, non-withdrawn point of D returns its target] <= 8 (Q + V_F + 1)^2 2^-320; the factor
8 is Zhandry's 2 lambda d^2 with d = 2 (q + 1), as in `PROOF-E2-QROM.md` section 4.

*Step 5 (extraction on the terminal verification; deterministic).* In the masked run on Good_P, terminal Forge implies
one of: **(M)** some call of the terminal verification at an open non-owner point of D returns its target;
**(B_mask)** some hidden owner point x has R(x) equal to its owner value. Take the accepted spend: key o*, intent I*,
randomiser R*. By the index rule of 4.5, o* < 4, so every tweak on the verification path (chains (P, o*, k, j), key
commitment (P, o*), nodes (P, 1, o* >> 1) and (P, 2, 0)) is one at which an owner coordinate exists. (Revision 3's rule
did not bound o*, and with o* >= 4 the path ends at node tweaks without an owner value, a case this extraction did not
cover; check 6, finding 1.) The signing history is fixed: key o* has signed once, with intent I_s and its digits, or
not at all.

1. *The path.* The climbed root equals R_fb. Take the lowest level whose computed value equals the owner value. If it
   is above the key level, the call there had an input different from the owner's (the level below differs), so it
   is a non-owner point that returned its target: (M). If the owner input is hidden and was called, its masked
   answer had to equal the owner value: B_mask.
2. *The key level.* If the computed chain ends differ from the owner's, the key-commitment call is at a non-owner
   point and returned pkc[o*]: (M). Otherwise every walked chain ends on the owner's chain end.
3. *Key o* signed, with intent I_s.* If the verifier's digest equals t_{o*}, its input differs from x_{o*} (I* != I_s by
   Forge, or R* != R_{o*}); it is a digest input of D, open (Pre_{o*} opened at signing; other randomisers from
   setup), that returned its target: (M). Otherwise, by the checksum lemma, some chain k has a forged digit below the
   signed digit (A4 (i)); its walk has positive length.
4. *Key o* never signed (fix A, revision 5).* Use the **first checksum chain, k = 80**. The checksum of the 80 message
   digits is sum (15 - d_i) <= 80 x 15 = 1,200 = **0x4B0**, so its leading base-16 digit is at most 4 and chain 80's
   walk has length 15 - d_80 >= 11 > 0. This uses the digit order of 4.5, **most significant first** (chain 80 holds
   the leading digit), as RFC 8391 does; with the least significant digit first, chain 80 could hold a 15 and walk zero
   steps (`proof_e2_r11b.out` C4; check 7B's second nit). Revision 4 said "any chain of a key not yet signed"; a message chain whose
   forged digit is 15 has a walk of length zero and no call at all, so that case had no event: the reviewer's
   extraction error A (a digest whose message digits are all 15 has checksum 0, leading digit 0). No parameter changes.
5. *The walk (positive length in both cases).* It starts below every exposed coordinate of the chain and ends on the
   owner's chain end. Take the first position where the walked value equals the owner coordinate. If it is after the
   start, the call just before it was at a non-owner point and returned the next owner coordinate: (M). If it is the
   start, the forged value is a hidden owner coordinate, the verifier's first call is at that hidden owner point and
   masked, and either its answer equals the next coordinate (B_mask) or the walk leaves the chain and must rejoin it
   later through (M). (A4 (ii) of `proof_e2_e2e3.out` checks this case split exhaustively on a toy chain: 1,294
   accepted walks.)

All calls used here belong to the terminal verification, made after the history is fixed, so a key's status and the
masks do not change during them; the interleavings of revision 4's gap do not occur inside the analysed verification.
Earlier interleaved validator calls are ordinary non-owner calls; they enter only through mu_k and Lemma S'.

Pr[B_mask] <= (number of owner points) 2^-320, since R is independent of the owner values. Per leaf there are
4 x 83 x 15 chain points, 4 key-commitment points and 3 node points, 4,987 in all, so B_mask <= 4,987 N_fb 2^-320.
The digest prefix sets are not counted: their masked answers are given only before the key signs, when no target is
attached to them.

*Step 6.* Pr_G[Forge and Good_P] <= 8 (Q + V_F + 1)^2 2^-320 + B_mask; with mu_k <= 2^-320 over Q + V_F calls, the
hybrid term is 2 (Q + V_F) 2^-160 (the **hiding term**); add Pr[not Good_P]. The total is B_F(Q + V_F). QED.

**Composition.** Theorem F bounds Adv_fb^Q in E_ideal by B_F(Q + V_F); Lemma W carries it to real wallets inside the
composed bound of 3.3, where QW1/fbrnd is one of the hidden derivation domains. At Q = 2^128 it changes no printed digit
of 3.3.

### 4.8 What is open in F3

- **Review.** Theorem F and Lemma F-L were checked once, by an AI agent (`PROOF-E2-CHECK6.md`): no break found under
  adaptive chosen messages, a forger-chosen randomiser, multi-target search over the population, the case where the
  forged chain start equals a hidden owner value, and the per-query criterion; one gap (the index rule, fixed in
  revision 4). The round-10 external reviewer examined revision 4's Theorem F: no forgery, arithmetic right, "not yet
  correct as written", six repairs asked (4.7), all made in revision 5; **revision 5's Theorem F has not been checked
  by anyone**, and no human has examined any version. It leans on Lemma H and Lemma S' of `PROOF-E2-QROM.md`, which an
  external reviewer examined in rounds 8 to 10, and through Lemma S' on Zhandry's bound as cited there.
- **The hidden-start case.** Step 5.5's case "the forged chain start equals a hidden owner value" is paid for by the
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
  address. A stateless recovery leaf is not specified (5.4, RC6).
- **Consensus.** Leaf version 0xC8 under D40, its validation budget, and D40 itself are specifications only.
- **NIST conformance.** NIST SP 800-208 section 8.1 forbids exporting private keying material of stateful
  hash-based keys; a seed backup is such an export. F3 under a backed-up root is not SP 800-208-conformant, and RC5
  and RC6 are our substitute for that rule.

## 5. (d) Recovery (new in revision 3; rebuilt in revision 5)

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
A10 runs both effects with real SHAKE256 (the new key from public g_4; B equal for both births). Its toy also put the
birth into the fallback labels; revision 5 binds the address secret only (RC0, 5.4 says why), so two births of one
label still share B, and F3's one-time use rests on RC1 and RC3 (the owner issues one birth per label and never creates
after a restore) and, for births an attacker builds, on Theorem RC (5.5).

### 5.2 The alternative-birth attack (round-10 reviewer). Status: attack against revision 4's policy; run at full size.

Revision 4's RC3 rebuilt descriptors by scanning: per label it computed G once and tried every birth epoch e_0 against
the chain. The round-10 reviewer showed that a unique match on chain is not provenance. In the model the subtree B is
public from setup and the anchor G from creation, so anyone can build A(e_0) = Branch40(Leaf40(0xC6, G || le24(e_0) ||
pcode), B) for any eligible e_0: a different program over the same secret chain. The reviewer's counterexample (single
chain, Lambda = 1, P = 6, M_T = 3):

1. The original device issues A with birth e_0 = 100. Nobody funds it yet.
2. The attacker funds A' = Branch40(Leaf40(0xC6, G || le24(90) || pcode), B), birth 90.
3. The original device is lost. The restored device scans, sees only A' on chain, finds e_0 = 90 as the unique match
   and adopts it.
4. The restored wallet registers a spend of A' in epoch 101 and releases g_12 (position 101 - 90 + 1) at height
   614 = (101 + 1) 6 + 3 - 1, the earliest W2 allows.
5. A payer funds A at height 615.
6. The attacker registers a theft intent for A in epoch 102 at height 616 and spends at 621. Epoch 102 of A has epoch
   index 2 and needs g_3 = 9 backward steps from g_12.

No clone, rollback, one-time-key reuse, fork or hash break is used; RC4 noticing the second birth later cannot revoke a
disclosed value. `proof_e2_e2e5.out` V1 runs every step at full size with real SHAKE256 (40-byte values, 1,023-step
chain): the scan's unique match is A' (birth 90); the restored wallet's own spend of A' validates; the attacker's g_3
equals A's; the theft spend passes V3 to V7 at height 621. The reviewer checked the same with 40-byte SHAKE256 steps.
It does not violate RC1 as an invariant (the owner issued one descriptor); it shows that RC3 and RC4 do not enforce
DESC: the restored wallet paired the address secret with a second descriptor.

### 5.3 Why a static backup cannot carry one-time state

The 32-word backup is the same before and after any number of signatures. A restore cannot tell from it which labels
were used, with which descriptors, or which F3 keys signed. The chain shows confirmed funding, registrations and
fallback spends, but not an address that was shown to a payer and not yet funded, nor a fallback signature that was
released and withheld. So no rule that reads only the backup and the chain can resume one-time state safely; and a
reserved recovery key bounds one recovery, not repeated restores from the same backup (the reviewer's point).
NIST SP 800-208 reaches the same conclusion for stateful hash-based keys: its section 8.1 requires the module to store
the incremented index in non-volatile storage before exporting a signature and forbids exporting private keying
material; its section 9.1 warns that two signatures under one one-time key allow forgeries. **What the backup can carry
is the derivation itself:** with birth binding (RC0) a descriptor is recomputed from the root and checked against the
chain, so the descriptor needs no storage and no authentication; only F3's signing state stays unrecoverable (RC6).

### 5.4 Policy QW1-REC, revision 5. Status: specification.

A **creation descriptor** D_alpha = (version, account, c, idx, cand, beta), with the birth beta = (e_0, pcode, vf)
(2.3), holds the public parameters of an address; it contains no secret.

- **RC0 (birth binding; revision 5, round 10).** t_alpha = Der("QW1/e2addr", account, c, idx, e_0, pcode, vf) (2.3);
  every chain value of the address therefore depends on its birth. The birth space is fixed at setup
  (N_beta <= 2^25.46 per label). **The fallback labels are not birth-bound**, for three reasons: it is not needed (the
  attack needs the delayed-path chain; two births of one label can share F3 only if the owner issues both, which RC1
  forbids, or on the event Spoof of 5.5); binding B would let an adversary steer the salt through the birth the owner
  picks (the owner's e_0 depends on timing an adversary can influence, and B is public), the effect premise R's setup
  caps exist to stop (`proof_e2_r8.out` R4); and it would add F3 key generation, about 5,000 Keccak-f, to every scanned
  birth.
- **RC1 (create once, never rebase).** A label (account, c, idx) receives at most one descriptor, hence one birth,
  ever, across all devices and restores. The descriptor is written to durable storage before the program is shown to
  anyone, and it is never edited.
- **RC2 (one active device per root; revision 5, round 10 point b).** At any time one device acts on a root (creates
  addresses, registers, signs). Other devices hold no root; a watch-only device holds descriptors and public data
  only. Revision 4 let several devices share a root with disjoint label ranges, which A_dev clause 1 does not allow;
  that multi-device case is not analysed here. A user who wants several signing devices uses several roots. That no
  other device acts anyway (a clone) is A_dev, not part of RC2.
- **RC3 (a restored root never creates; recognition by recomputation; revision 5).** A wallet restored from the backup
  creates no address under the restored root. It rebuilds descriptors by scanning: for each label below the label cap
  C_lab, **in fixed index order** (2.3), it recomputes the label's accepted candidate as creation did, hence B. For
  this to be reproducible, W9's duplicate-salt check (3.4) compares a candidate's salt with the accepted salts of
  every **earlier label in index order below C_lab, created or not**, at creation and at a restore alike; under
  W10-F3 an honest discard depends only on salts, so the accepted candidate of each label is a deterministic function
  of the root (final pass, check 7B finding 6: the draft said "in the creation order", which a restore cannot know;
  `proof_e2_r11b.out` C5 shows on a toy that a creation-order check is not reproducible and an index-order check is; a
  device that deviated would differ only on a repeated 128-bit salt, probability at most C_lab^2 2^-129, a liveness
  loss). For each birth beta of the birth space (2.3) up to the current epoch it computes t = Der(label, beta), the
  chain, G and the program Prog(lambda, beta); it **binds a D40 program X of the chain view it reads to (lambda, beta)
  if and only if Prog(lambda, beta) = X and no other scanned pair gives X**. Bound descriptors go to durable device
  storage. Found coins are spent by their own descriptors to addresses of a **fresh root** (a new backup), and the scan
  continues for late funds. Scanning fewer labels or births (a gap limit) is safe: it can only miss coins. **Hints:**
  descriptor hints from any source (an old export, the payer, an indexer, a MAC'd store) may shorten the scan; a hint
  is accepted only if its recomputed program equals an on-chain program, so hints need no authentication; a hint
  outside the birth space, or naming a label at or above C_lab, is ignored, so the scanned set never exceeds the
  N_A N_beta pairs that Theorem RC counts.
- **RC4 (ambiguity fails closed).** If a program of a scanned view matches two scanned pairs, or two programs are bound
  to one label, the wallet signs nothing for any coin of that label, through either path, and reports it. Under RC0 and
  RC1 either case needs a Spoof or a tree collision (5.5).
- **RC5 (F3 state).** A signer uses fallback key o of an address only if its durable, non-rollback state records o as
  unused, and it records o as used in non-volatile storage before the signature leaves the device (the SP 800-208
  section 8.1 rule; a monotonic counter where the hardware has one). The private material is never exported in a form
  that carries no state, except the root backup, which RC6 handles. (Revision 3 added "a signer that may have been
  cloned counts as ambiguous"; revision 4 replaced that sentence by the device assumption A_dev of 2.1.)
- **RC6 (no fallback after a restore).** A restored or imported signer never uses an F3 key of any address that
  existed before the restore: the state of those keys is unknown (5.3). Coins of such addresses move by the delayed
  path while epochs remain (5.7). An address may also commit, beside F3, a **separately committed stateless recovery
  leaf** for this case; no such leaf is specified here. We know of no proved hash-only stateless scheme near 3.4 kB at
  this target; a SPHINCS+-style scheme at n = 40 would be much larger. The reviewer points to SHRINCS as exploring a
  compact stateful key with a larger stateless recovery; we have not read it, and the reviewer notes that it targets
  NIST category 1 and that its proof is unfinished. Without such a leaf, a pre-restore address whose epochs are
  exhausted is frozen; "Recovery window" below quantifies when that happens.
- **Scope of RC5 and RC6 (round 10, point d).** They handle fallback-key reuse, and only under A_dev. They do not
  authenticate the delayed-path descriptor; RC0, RC3 and Theorem RC do.
- **RC7 (outstanding records; revision 5, round 10 point a).** Wallet rule **W1'** (every device): a record for epoch
  e is computed only when the device's checked view has reached epoch e - 1 (tip >= (e - 1) P_alpha). This allows W8's
  self-carry, one epoch ahead, and nothing further. After a restore whose checked view has tip h_R, the restored wallet
  registers a pre-restore address only for epochs **e >= e_R = floor((h_R + W) / P_alpha) + 2**, with W the margin of
  the network premise **NV(W)**: no pre-restore device's checked view ever had a tip above h_R + W. Under W1' and
  NV(W), every pre-restore owner record and every pre-restore release of the address is for an epoch below e_R
  (`proof_e2_e2e5.out` V4 checks this on a grid of 149,835 cases; without W1', a record computed long before the loss
  and broadcast later by a relay meets the restored wallet's first epoch). We chose to exclude outstanding records
  rather than prove the multiplicity case (two owner records for one coin and epoch), for which the reviewer found no
  theft but which the theorems do not cover.
- **RC8 (sweep before mid-life; final pass, check 7B finding 4).** The active device spends the coins of every funded
  address to a fresh address of the same root before the address's age (current height minus e_0 P_alpha) reaches
  L P_alpha / 2 blocks. It costs one spend per address and one label. It bounds what a loss can freeze (below).

**Recovery window (final pass, check 7B finding 4).** By RC6 a restored wallet moves a pre-restore coin only by the
delayed path, and by RC7 only in an epoch e >= e_R. The address has epochs e_0 to e_0 + L - 1, so a coin is
recoverable only if e_R <= e_0 + L - 1, that is only if the restore's view tip satisfies
**h_R - e_0 P_alpha <= (L - 2) P_alpha - 1 - W** (`proof_e2_r11b.out` C3, by brute force on small parameters). This is
necessary, not sufficient: liveness after a restore (Theorem 2 for the restored segment) is not proved (5.7). A
later restore freezes the coin for good, and so does any payment that reaches a pre-restore address after its window.
The window L P_alpha, at 10 minutes a block (C3; the restore deadline is 2 P_alpha + 1 + W blocks shorter):

| Lambda (L) | P = 6 | P = 12 | P = 36 | P = 144 |
|---|---|---|---|---|
| 1 (1,023) | 42.6 days | 85.2 days | 255.8 days | 2.8 years |
| 4 (255) | 10.6 days | 21.2 days | 63.8 days | 255 days |

So a restore more than six weeks after creating a P = 6 address recovers none of its coins, and at Lambda = 4 the
limit is ten days. With RC8, every funded address is younger than about L P_alpha / 2 at the loss, so a restore within
L P_alpha / 2 - 2 P_alpha - 1 - W blocks of the loss still has an epoch for each: 21.2 days (Lambda 1, P 6), 5.2 days
(Lambda 4, P 6), 509.5 days (Lambda 1, P 144) at W = 0 (C3). Wallets for long-term storage should therefore use
P = 144 and Lambda = 1. This is a liveness limit, not a safety issue: the bounds of 3.3 still protect a frozen coin;
it is lost to its owner, not exposed to others. Lifting the limit needs the stateless recovery leaf of RC6, which is
not specified.

**DESC wording (round 10, point c).** The premise the theorems need is, in the reviewer's words: **no derivation label
is reassigned to a different address or creation descriptor**. A restore recomputes labels; under RC0 a recomputed
label determines its birth, hence its address. `PROOF-E2.md` section 3 uses this wording since its revision 11.

**Restore cost (`proof_e2_e2e5.out` V3).** Nothing changes on chain or at creation (one Der call either way). The scan
costs 1,024 to 1,027 Keccak-f per birth (Der, chain top, 1,020 or 1,023 chain steps, leaf, branch) instead of about 2,
because the chain now depends on the birth. With every valid pcode (22) and one variant there are 47,450 births per
label per year of history (P = 6: 8,760 epochs a year), so 48.7 million Keccak-f per label-year, about 500 times
revision 4's scan: about 49 s per label-year at 10^6 Keccak-f per second, 6.8 hours for 100 labels over 5 years (0.7
hours at 10^7 per second). A wallet that fixes one pcode per account needs 9.0 million per label-year (1.25 hours for 100
labels over 5 years at 10^6 per second). Hints reduce the scan to one birth per hinted coin. The scan runs once per
restore and in parallel.

*Alternative not adopted: authenticated descriptor provenance.* A MAC under a root-derived key over each descriptor,
stored outside the chain (or a trusted pre-loss record), checked on restore, failing closed when unavailable, would
also give RecoveredDesc = OriginallyIssuedDesc, with no on-chain cost and no change to the AC proof. We did not adopt
it because (1) it needs storage outside the chain that survives the loss of the device, which is the case recovery
exists for, and without that storage every coin of the lost device is frozen; (2) whoever holds the store can withhold
it or serve an old copy, which freezes coins of descriptors written after the copy (safe, but a liveness loss an
attacker can cause); (3) the root-only backup would no longer restore spending. Birth binding gets the same equality
from the root alone, at the price of scan time. A MAC'd store can still serve as a
hint store under RC3, where it needs no authentication.

### 5.5 Theorem RC (recovery provenance). Status: proved in draft (revision 5; its draft checked once by an AI agent, check 7B, no break; final-pass changes unchecked).

*Notation.* Prog(lambda, beta) = Branch40(Leaf40(0xC6, S(lambda, beta)), B_lambda), with S(lambda, beta) =
G(lambda, beta) || le24(e_0) || pcode (single chain; F || G || le24(e_0) || pcode with two chains), computed from
t(lambda, beta) of RC0. **I** is the set of pairs (lambda, beta) issued by the devices that acted before the restore; by
RC1 it holds at most one birth per label, and **OriginallyIssuedDesc(lambda)** is that birth. **RecoveredDesc(lambda)**
is the birth the RC3 scan binds to lambda, if any. **Spoof** is the event that some D40 program in **every chain view
any restore scan reads** (at any time, including blocks later reorganised away) equals Prog(lambda, beta) for a pair
(lambda, beta) of the scan range that is not in I. (The draft defined Spoof on the final chain only, while the scan
binds programs of whatever view it reads; check 7B finding 7. N_X counts the distinct programs of all those views, so
the bound is unchanged.) The scan range is the N_A N_beta pairs of the labels below C_lab and the birth space (2.3,
RC3; hints outside it are ignored).

**Theorem RC.** Under RC0, RC1, RC3 and RC4, on the complement of Spoof: for every program X of a view a scan reads
that the scan binds to (lambda, beta), (lambda, beta) is in I and X = Prog(lambda, beta). Hence **RecoveredDesc(lambda) =
OriginallyIssuedDesc(lambda)** for every label the scan binds, and the restored wallet never pairs an address secret
with a descriptor other than the one issued with it. In E_ideal, for every adversary making Q non-owner calls,

    Pr[Spoof] <= ( sqrt( N_X N_A N_beta 2^-320 ) + 2 Q sqrt(eps_S'^BB) )^2,     eps_S'^BB = N_A 2^-320 (5.6),

that is **2^-222.54 (I) and 2^-214.54 (II) at Q = 1, 2^-30.000 and 2^-22.000 at Q = 2^128**, max log2(Pr/Q) -158.0 and
-150.0: the per-query criterion is met (`proof_e2_e2e5.out` V5; N_X = 2^40, N_beta = 2^25.46). Spoof is an admissible
event for Lemma W, so the same seed terms carry it to real wallets; 3.3 charges it inside the composed bound.

*Proof.* (i) *Binding implies issuance.* The scan binds X to (lambda, beta) only if X = Prog(lambda, beta) for a
scanned pair. Off Spoof that pair is in I, and by RC1 it is the label's only issued birth. A program matching two pairs
is not bound (RC4); two programs bound to one label would be two issued births, which RC1 excludes, or a Spoof.
(ii) *The bound.* Work in E_ideal through the pre-sampled experiment of Lemma BB (5.6), in its masked run, which
masks at each time t, for every index **not created by time t**, its chain-top, chain and candidate leaf inputs and its
branch input (the sorted pair of the birth's leaf value and B_lambda); an index leaves the set at its creation, as in
AC's rule D4 (`PROOF-E2-QROM.md` 9.4). The masked set at call k is then a function of the registers at call k, as
Lemma H's hypothesis H1 needs. (The draft masked "every index that is never created, from setup on", which depends on
later owner choices; check 7B finding 3. No bound changes: by RC3 and A_dev clause 1 no index is created after the
first restore, so at every time a scan runs, "not created by time t" and "never created" are the same set, and the
pairs that Spoof concerns were masked throughout.) A call's input is a branch point only if one
320-bit field equals one of at most N_beta hidden leaf values with that B (B identifies its label outside the
tree-collision event), so that mass is at most N_beta 2^-320 = 2^-294.5; with the other kinds (5.6) the per-call mass
stays at most eps_S'^BB = N_A 2^-320, a maximum over domains that does not grow. In the masked run no non-owner call ever receives H at the branch input of a birth not issued by the time of the
call; for a pair outside I that is every call, so
Prog(lambda, beta) is uniform given everything the adversary, the validators and the relays see. The owner evaluates
it only inside the restored scan, whose output (the set of bound programs) depends on it only if a Spoof happens. Every
program X of a scanned view is fixed by its author before the comparison and independently of these hidden values (an owner
program is H at a different point, an issued one), so Pr_masked[Spoof] <= N_X N_A N_beta 2^-320, a union over pairs of
a program of a scanned view and a never-issued pair of the scan range (at most N_A labels times N_beta births). Lemma H over the
Q non-owner calls, with per-call mass at most eps_S'^BB, gives the display. QED.

*What the attacks of the work order give* (`proof_e2_e2e5.out` V2, real SHAKE256, scan over 528 births: e_0 from 80 to
103 and all 22 valid pcodes). Programs an attacker builds from public data: the round-10 A' (public G, e_0 = 90);
the genuine e_0 with another valid pcode; the genuine e_0 and pcode with another subtree; the genuine fields under leaf
version 0xC4. None is recognised. With revision 4's label-only derivation the first two are recognised. Reusing every
genuine field gives the genuine program A, and binding it is right: after the payer funds A the scan binds it to birth
100 only. Formats O and D32 are outside the scan (vf names D40). Every public field the scan reads is an input of Prog,
and Prog also hashes the hidden G of the claimed birth, so **a unique match on chain equals authenticated provenance,
up to Spoof**.

*A second line of defence, not used by the theorem.* Even on Spoof, a spoofed birth has its own t, so a release made
for it reveals nothing about any issued address. V2 shows the owner's own chain for birth 90 does not even end in A's
anchor, so the owner could not spend A' at all.

*Repeated restores and races between loss and funding (round-10 work order).* Theorem RC holds for every restore and
every order of events, for three reasons. (1) **The scan is a deterministic function** of the root, the version
constants (the label cap C_lab and the birth space, 2.3) and the chain view it reads: two restores from the same backup, at any times, compute the same table of programs, and
bind X to the same pair whenever X is on chain at both. (2) **I never grows after the first loss:** RC3 forbids
creation under a restored root, and A_dev clause 1 stops every earlier device, so every later restore compares the
chain with the same set I, and a binding made off Spoof is never withdrawn or changed by a later one. (3) **Bindings do
not depend on the order of fundings:** a pair is bound when its program is on chain and no other scanned pair gives it,
which is a property of the set of programs, not of the order in which they arrived. So an issued address funded after
the scan is bound when its funding appears (RC3 keeps scanning), with its issued birth; an attacker-built program
funded before the genuine one (the round-10 order), after it, or after a first restore, is never bound off Spoof. The
scan range must contain every birth that the creation rule allows at the current height and grows with the chain; a
birth funded before the scan reaches it is recognised late, a liveness delay and not a binding to the wrong birth. A
pre-restore record still outstanding when a payer funds the address is the race that RC7 covers (W1', e_R). Each
later restore is again a recovery trace in the sense of 5.7, with every earlier restored device counted among the
pre-restore devices and e_R recomputed from the new h_R. `proof_e2_e2e5.out` V9 runs this at full size: two labels with
issued births 100 and 101, three programs built from their public fields (other e_0, other pcode, another label's
anchor under this label's subtree), all 120 orders of the five fundings, a restore after each funding (720 restores):
every restore binds exactly the issued births of the funded genuine addresses, no label freezes, no binding ever changes,
and two restores compute identical tables.

### 5.6 Lemma BB (birth binding inside Theorem 1-Q'). Status: proved in draft as a re-count of `PROOF-E2-QROM.md` section 9 (revision 5; its draft checked once by an AI agent, check 7B, one justification gap, closed in the final pass by item 4; unchecked since).

Round 9 said that birth binding "moves the fixing of t_alpha from setup to creation, so the AC proof would need an
update". The update used here is a re-count of AC's proof over a larger set of indices, not a new argument.

**The pre-sampled experiment.** In E_ideal every Der value of every label is drawn at setup, so read each potential
pair (lambda, beta) of the birth space as an AC address index, with t(lambda, beta) and the shared subtree B_lambda fixed
at setup. Creating the index (lambda, beta) chooses neither e_0 nor the pcode (they are part of the index); by RC1 at
most one index per label is ever created; which one, and when, reads no hidden value (W10). The other N_beta - 1
indices of the label are never created; their values are read only by a restored scan (RC3), which runs after the last
creation (no index is created after the first restore: RC3 and A_dev clause 1). That is AC's setting,
except that the N_beta indices of a label share one salt and each index has a fixed birth.

**Lemma BB.** Under RC0, RC1, RC3 and W10, in E_ideal with birth-bound address secrets, Theorem 1-Q' holds with the
following three counts changed, the owner-collision event of item 4 enlarged, and the masked Spoof probability added
inside eps_G':

    Pr[(BAD or Spoof) and not Fork] <= B_E2^BB(Q),

1. **Chain targets per tweak (term (b)).** At a chain tweak (sigma, pos) the owner values are those of every potential
   birth of the at most m labels with salt sigma: m N_beta instead of m. Term (b) becomes 8 (Q + 1)^2 m N_beta 2^-n,
   with m N_beta = 2^26.46, inside the same bracket as N_T' = 2^36 (I) or 2^44 (II).
2. **Per-call mass.** Chain-top and chain inputs: m N_beta 2^-n = 2^-293.5. Candidate key points at (sigma, e'): births
   of m labels with e_0 in (e' - L, e'], one identity each, m L N_pv with N_pv = 44 pcode and variant values; record
   fields 64 m L N_pv 2^-n = 2^-297.5. Candidate leaf inputs: an index has a fixed birth, so its candidate leaf set is
   the single point (0xC6, G(lambda, beta) || le24(e_0) || pcode), not AC's set C_alpha of every suffix; a leaf input
   naming beta is in the hidden set only if its prefix equals one of the N_A hidden anchors G(., beta): N_A 2^-n. (A
   leaf input that pairs a hidden anchor with another birth is an ordinary point: H there is independent of the anchor,
   and no owner ever evaluates it.) Branch inputs of indices not created by time t (Theorem RC): N_beta 2^-n. So **eps_S'^BB =
   max(64 m L N_pv, N_A, m N_beta, N_beta) 2^-n = N_A 2^-n, unchanged** in both budgets.
3. **The injective table Good'.** Each potential index has at most K chain values and L candidate keys (its e_0 is
   fixed, so AC's 2^24 candidate epochs per index are not needed): J_BB <= N_A N_beta (K + L), 2^69.46 (I) and
   2^77.46 (II), so Pr[not Good'] < 2^-182.1 and 2^-166.1 (were 2^-189.0 and 2^-173.0).
4. **The restore scan's tree values (final pass; check 7B finding 2).** The scan evaluates, for each label lambda below
   C_lab and each birth beta, the leaf at c(lambda, beta) = (0xC6, G(lambda, beta) || le24(e_0) || pcode) and the
   branch over that leaf value and B_lambda: 2 N_A N_beta owner tree evaluations (2^58.46 at budget I, 2^66.46 at II).
   They are **not targets of term (d)**, and N_T' does not count them, by **Lemma D per label**
   (`PROOF-E2-QROM.md` 9.4 and 9.7). Take as the label's candidate leaf set the birth-indexed set
   **C_lambda = {c(lambda, beta) : beta in the birth space}**, the analogue of AC's C_alpha. (D1) On Good' its points
   are pairwise distinct and distinct from every other label's (distinct hidden anchors). (D4) Each point is masked
   until its index is created (item 2: mass N_A 2^-n). (D2) Before the label's creation no owner evaluation reads
   C_lambda: creation reads only the chosen point, and the scan runs only after the last creation. (D3) The choice of
   the created pair reads no hidden value (W10). So the run has the law of the run in which **one leaf value
   l_lambda is drawn at setup** and handed to the chosen point at creation; the never-chosen points are further unread
   setup slots, read only by the scan. In that run every owner tree input is fixed at setup (the created pair's
   leaf and branch inputs, the subtree nodes, and the never-chosen leaf and branch inputs of the scan), so the
   never-chosen ones are owner setup inputs, outside the domain D of term (d); the target set T is l_lambda, the root
   over (l_lambda, B_lambda) and the subtree nodes, **at most N_T' values fixed at setup whichever birth is chosen**.
   The tree step of the extraction (`PROOF-E2-QROM.md` 9.5 step 1) needs no other target: a validator's leaf call at a
   point of C_lambda other than the created one is a call in the hidden set (event (a)); a call at another owner input
   whose output equals an owner value is the owner-collision event (f), **B_treeown, now a birthday event over
   N_T' + 2 N_A N_beta uniform values**, at most 2^-204.1 (I) and 2^-188.1 (II), inside eps_G'. `proof_e2_r11b.out` C1
   shows that no printed digit moves; C2 checks the lemma's step on an exact toy (with choices that read no hidden
   value the chosen slot has the law of one setup value, 1/N exactly, against 1 - (1 - 1/N)^3 for a policy that reads
   the slots). The draft's reason, "their outputs are in no program on chain outside Spoof", is about which hits are
   useful, not what Lemma S' needs (targets fixed at setup, S4'). The step matters: counting every potential leaf and
   root as a target would give max log2(B/Q) = -122.54 at budget II, and the criterion would fail (C1; check 7B H2).
   *Cross-check (argument (b)).* Counting the scan's 2 N_A N_beta tree evaluations as **honest calls** in Lemma S'
   instead, as Theorem F counts validator calls, gives 2^-160.84 (I) and 2^-136.84 (II) at Q = 1, the same digits at
   Q = 2^128, and max log2(B/Q) -151.97 / -136.84: also met (C1).

*Term (b) and term (d) count differently, and both counts are valid.* Term (b) counts the chain values of every
pre-sampled birth (m N_beta per tweak); term (d) counts only the tree values of created pairs. Usefulness decides
neither (a hit on a never-created chain is as useless as one on a never-created tree). What differs is the argument
available. Tree values are oracle outputs at owner points masked until creation, so Lemma D hands one setup value per
label to whichever point is chosen. Chain values are functions of t(lambda, beta), a different hidden value per birth,
and all of them are in the injective table V of the pre-sampled indices; one chain slot per label, handed to the chosen
birth, is the coupling of `PROOF-E2.md` Lemma BCP, which does not reach AC's setup when Lambda is part of the birth
(`PROOF-E2-QROM.md` 9.6 and 9.7). So term (b) keeps the larger, conservative count; it costs +0.0016 bit on Theorem 1-Q' at budget I (+0.0014 bit
composed).
Where the coupling does apply (Lambda and the variant fixed per label), term (b) would return to m.

The salt term N_A^3 2^-257 is unchanged: salts are per label, and the births of one label share a salt by construction,
which is not a B_salt event (change 1 counts it). The record and intent terms do not involve t, and the tree term is
item 4. *Proof.* Lemmas L', D and A' are used with these counts: their arguments are per masked point and per
injective table and nowhere use that a salt belongs to a single index or that an index's birth is chosen late. Lemma D
is applied per label to the birth-indexed set C_lambda (item 4); its hypothesis D2 holds because the restored scan,
which evaluates the slots of indices never created, runs after the last creation. The scan's reads of those indices
are at points masked for Theorem RC, which stay masked: an index not created by the first restore is never created.
QED.
**Figures.** Single chain, D40, AC: **2^-24.527598 (I) and 2^-16.530308 (II) at Q = 2^128** (were 2^-24.529242 and
2^-16.530315); composed with Lemma W and Theorem F (3.3): **2^-23.972237 and 2^-15.974472**; at Q = 1 still 2^-161.000
and 2^-137.000; criterion met (`proof_e2_e2e5.out` V5; `proof_e2_r11b.out` C1 with the enlarged B_treeown and
V_F = 1,237: the same digits).

*A slot coupling, withdrawn as first stated.* A draft of this revision replaced the re-count by a coupling (one setup
slot per label, given at creation to the chosen birth, the other births drawn separately and masked) and claimed that
Theorem 1-Q' then holds with its printed constants. That is true for wallets that never restore (it is `PROOF-E2.md`'s
Lemma BCP at c = 1), but the claim for a restored wallet took a maximum where a sum is needed: before a label's creation
a leaf input naming birth beta can match the slot's anchor (AC masks every suffix of it) **or** the separately drawn
anchor of beta, so the leaf mass is 2 N_A 2^-n and eps_S' doubles. With that correction the coupling gives
2^-23.829230 (I) and 2^-15.830072 (II) composed at Q = 2^128 (max log2 B/Q -151.829 / -137.000, criterion met), weaker
than the re-count above, which this note therefore uses (`proof_e2_e2e5.out` V5 prints both). A third route keeps the
coupling for creation and charges Spoof outside the square root (identical until Spoof: the restored scan's output
equals the set of issued programs on chain until a Spoof happens, so BAD is bounded in a run whose scan reads no unused
birth, which is AC as printed, plus Pr[Spoof] of 5.5): B_E2(Q) + Pr[Spoof], composed 2^-23.947031 (I) and
2^-15.947898 (II) at Q = 2^128, also met and also weaker than the re-count.

Where the counts are checked: `PROOF-E2-QROM.md` revision 9, section 9.7, goes through section 9 item by item for the
pre-sampled re-count (candidate identities, member fields, top and chain points, tree inputs, Lemma D, counts), and its
final pass adds item 4's argument there. `PROOF-E2.md` revision 11 (section 3) adopts the re-count as the figure for
RC0 and states that Lemma BCP at c = 1 leaves the printed figures only for wallets that never restore; with a restore
scan the three valid ways to charge it are those above: the re-count (+0.0014 bit), Spoof outside the square root
(+0.027 bit) or the coupling with the doubled leaf mass (+0.144 bit), all at budget I and all meeting the criterion.
That AC's lemmas go through with these counts was checked once by an AI agent (check 7B, which found the item-4 gap);
the final pass is unchecked.

### 5.7 The recovery trace satisfies the main theorem's premises. Status: proved in draft, under A_dev, NV(W) and off Spoof (revision 5; replaces revision 4's one-paragraph argument).

*Setting.* One root. Pre-restore devices act until some time t_loss; by A_dev clause 1 none acts after the restore at
time t_R >= t_loss; the restored wallet acts alone from t_R on. The **recovery trace** is every owner action of both
segments, in time order. *Claim:* off Spoof and under NV(W), the recovery trace is the trace of a single owner that
follows W0 to W10 (with W1' and W10-F3), K0 to K5, RC0 to RC7 and DESC in the reviewer's wording; so Theorem 1-Q'
through Lemma BB, Theorem F and Lemma W apply to it as to a wallet that never lost a device. Premise by premise:

1. **One owner.** The two segments do not overlap in time (A_dev clause 1, RC2).
2. **Secrets.** Same root, same Der (K1); the restored wallet reads R only through Der; its scan evaluations are owner
   evaluations whose only output is the set of bound programs.
3. **DESC.** Issued pairs come only from the pre-restore segment (RC3: the restored wallet never creates), one per
   label (RC1). The restored wallet acts only on bound pairs, which are issued pairs by Theorem RC. So every address
   secret t(lambda, beta) is used only with the descriptor issued with it, and no label is reassigned.
4. **Setup caps, W9 and premise R.** No creation after the restore, so the candidates and salts are those of the first
   segment, under the version's label cap C_lab; W9 runs in fixed index order (RC3), so the restored wallet recomputes
   exactly the accepted candidates of the first segment.
5. **W1 (one owner record per coin and epoch; never key at or below the released counter).** Every pre-restore
   record and release is for an epoch below e_R (RC7 under W1' and NV(W)); every restored record is for an epoch at or
   above e_R. Inside each segment W1 holds by that device's own rule. So across the trace each (coin, epoch) has at most
   one owner record, and every restored record is above every pre-restore release.
6. **W2 and Lemma K.** Each segment's releases follow W2. A pre-restore release reveals keys of its own epoch and
   earlier ones only (Lemma K), all below e_R, so the restored wallet's keys stay hidden until it releases them.
7. **W10 (choices read no hidden value).** The pre-restore segment follows it. The restored wallet's choices are
   functions of the chain, the messages, its schedule, its random bits and the scan's output; off Spoof that output is
   the set of issued pairs whose programs are on chain, a function of public data and of the issued descriptors, whose
   anchors are public from creation in the model. So W10 holds off Spoof, and the composed bound of 3.3 charges Spoof.
   W10-F3: the restored wallet signs no F3 (RC6).
8. **F3.** RC5 in the first segment and RC6 in the second give one signature per key over the trace, under A_dev
   clause 2.
9. **Lemma W.** K0 to K5 are unchanged: same root, no new entropy input.
10. **Authorised intents.** The trace's authorised intents are those of both segments. A pre-restore spend still
    pending at the restore may confirm afterwards; it spends with an authorised intent (not BAD) and only makes the
    restored wallet's later spend of that coin fail.

*Open.* Theorem 2 (liveness) is not shown for the restored segment, and a coin is recoverable at all only inside
its address's window (5.4, "Recovery window"; 42.6 days at Lambda = 1, P = 6). NV(W) is a network premise, like Theorem 2's
margin W, and a wallet cannot check it; a pre-restore device eclipsed onto a private chain whose tip exceeded h_R + W
is outside it. Clones and rollback stay excluded by A_dev.

### 5.8 What the policy does not cover

Loss of the durable state itself (the signer dies with no state copy) is handled by RC6: fallback keys of that
signer's addresses are given up. Hardware faults that roll back non-volatile memory, and clones, are excluded by the
assumption A_dev, not handled by the policy. The scan in RC3 can miss a funding that arrives after the scan; RC3 keeps
scanning, and RC1 guarantees the label is never recreated meanwhile. A funding to a birth outside the birth space, or
to a label at or above C_lab, is never found (a liveness loss, not a theft). **A pre-restore coin is recoverable only
inside its address's window** (5.4, "Recovery window"): 42.6 days from birth at Lambda = 1, P = 6, 10.6 days at
Lambda = 4, P = 6, up to 2.8 years at P = 144, a little less once e_R's offset is counted; after that, and for any
payment that arrives late, the coin is frozen for good, since RC6 forbids the fallback. Under RC8 every funded address
has at least half its window left at a loss, so a restore within L P_alpha / 2 - 2 P_alpha - 1 - W blocks of the loss
can still reach all of them; the stateless recovery leaf that would lift the limit is not specified.
Liveness of the restored wallet inside the window is not proved (5.7). Spoof is bounded in E_ideal and carried by
Lemma W; NV(W) is assumed.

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
chain has a block there.)

**Revision 5 (round 10, section 4 of `REVIEW-R10.md`): Fork is redefined, not merely enlarged.** Revision 4 said the
published-body version "puts one more case inside Fork" and "does not narrow" it. That is wrong in one direction: if a
body A is created first and kept private, then a body B is published and the final chain uses B, the old Fork (final
body different from the creation body A) holds and the new one does not. The accurate statement is: **Fork is redefined
with published bodies, and the theorem is proved directly for the new definition** (`PROOF-E2.md` revision 10 and
`PROOF-E2-QROM.md` revision 8 do that; their wording is the other author's). Two further corrections from the same
review. (1) **Body availability is a separate premise.** A body published only after the release puts an execution
with no header divergence and no binding failure inside Fork, so "every Fork is a removal of at least M_T + 1 checked
blocks or an eclipse" is no longer exhaustive; body availability (every body of a checked header published before the
release) has to be assumed, or bounded, on its own. (2) **First published body against the actual valid body.** A
garbage body published under a genuine header makes Fork hold without any break; the requirement should name the valid
published body (the body the final chain carries, if it was published before the release), and Fork should be
described accordingly. This note records the corrections; the definitions used by the theorems are the main note's.
**As settled in `PROOF-E2.md` revision 11, 2.2** (final pass, check 7B finding 11): Fork is redefined with the **first
valid published body** under each checked header (valid on the view below that height, published before the release),
and Theorems 1, 1-Q and 1-Q' are proved directly for that event. Two ledger premises are stated there: **AV**
(pre-release body availability: for every header the signer's view holds at a height up to the end of the released
epoch, some block with that header, valid on the view below it, was published before the release) and **CB** (content
binding: no header has two different bodies valid on the same chain below it, among the blocks published at any time
and those of the final chain). **Fact F2**: under AV and CB, Fork holds exactly when the final chain and the signer's
view have different headers at some height up to the end of the released epoch, that is (by W2's wait) a
reorganisation removing at least M_T + 1 checked headers, or an eclipse.
Without AV, Fork also holds when the final chain carries the signer's header with a valid body no honest party had
before the release; without CB, when it carries a second valid body under a checked header; neither is a
reorganisation.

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

*Do not narrow Fork silently.* Fork keeps both header divergence and content-binding failure (CB), and since
`PROOF-E2.md` revision 11 it is redefined with the first valid published body, which also contains an accepted header
whose valid body was not published before the release (AV, above); only under AV and CB is it a reorganisation or an
eclipse (Fact F2). An unconditional end-to-end figure would need bounds
on these excluded ledger events. This section stays a sketch; the version used by Theorem 1 is the main note's (proved in draft, checked once by an AI agent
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
| E2 delayed path, D40, n_v = 40, single chain, AC (Theorem 1-Q') | proved in draft (`PROOF-E2-QROM.md`); round 10: **conditional GO retained** for the theorem's own terms; 2^-24.529242 / 2^-16.530315 at 2^128 | human review |
| Classical Theorem 1 | proved in draft (`PROOF-E2.md`); revision 10 (published creation bodies) examined in round 10: Fork is redefined, not enlarged, and body availability is a separate premise; revision 11 redefines Fork with the first valid published body and states AV, CB and Fact F2 (6.4) | human review |
| Wallet root, backup, derivation (2) | specification; A_ent (oracle independence, side information); QW1/fbrnd; **revision 5: birth-bound QW1/e2addr label (RC0)** | implementation, test vectors, A_ent on real devices; quantum side information open |
| Device assumption A_dev (2.1): one active device per root, no rollback or copy of signing state | **assumption** (no rule can enforce it); RC2 now matches it (revision 5); used by Theorem F and 5.5 to 5.7 | hardware with monotonic counters; owner procedure |
| Network premise NV(W) (5.4, RC7) | **assumption** (revision 5): no pre-restore view tip above h_R + W | a network theorem (6.2) |
| Lemma W (3.1, 3.2), v1 sum form | proved in draft; step 5 rewritten through the coupled query x' (revision 5, round 10; check 7B: correct, one wording fixed to conditional independence given (u, Z)); rests on Ambainis-Hamburg-Unruh Theorem 3 as confirmed by the round-9 reviewer (we could not read it) | review; a reading of AHU 2019 Theorem 3 |
| Lemma W, revision 4's v2 form and max form | **withdrawn** under A_ent (counterexamples: 2^-289 real against 2^-314.53 claimed; 23/128 > 1/8); both hold under the pointwise premise A_ent^pw, not adopted; v2 restated with N_W in the source term | none |
| Composed bound, s = k_in = 320 (3.3) | revision 4 design: **2^-23.973593 (I), 2^-15.974477 (II)** at 2^128; **revision 5 design (birth binding by Lemma BB's re-count, Spoof, B_F(Q + V_F)): 2^-23.972237 (I), 2^-15.974472 (II)**; max log2 B/Q -151.972 / -137.000; met | follows the items above |
| Composed bound, 256-bit seeds | **not met** (v1 2^35 / 2^43; v2 2^34 / 2^42 at 2^128) | none: use 320-bit roots |
| Premise R (3.4) | proved in draft; delta_R <= N_T'^2 2^-257 charged; F3 discards only on a repeated salt (W10-F3) | review |
| F3 revision 2 | **withdrawn**: chosen-message claw, about 2^106.7 to success, criterion broken from about 2^96 (4.4) | none |
| **F3 revision 3 (randomised, adopted; stateful)** | specification with the index rule o < 4; **Theorem F proved in draft, repaired in revision 5** (independent-coordinate coupling, W10-F3, consistent programming, S' domain, chain k = 80, terminal verification): Pr[Forge] <= B_F(Q + V_F), V_F = 1,237, 2^-59.46 at 2^128, 2^-185 / 2^-169 at Q = 1, met, under RC5 and A_dev; round 10 found no forgery in revision 4; revision 5's six repairs checked once by an AI agent (check 7B: correct; two nits, V_F and the digit order, fixed in the final pass); 3,441 B, 931.00 vB per input, 1,043.50 vB per payment (hurry path) | external and human review of revision 5's Theorem F; consensus rule for 0xC8 under D40; the published reductions (unread) |
| Rule W10-F3 (3.4) | specification (revision 5): no F3 choice or timing depends on an unreleased F3 value; self-tests always pass; W9 subordinate | implementation; timing side channels are outside the model |
| Recovery policy (5.4) | specification: RC0 (birth binding) to RC8, fail closed; birth space and label cap C_lab are version constants; W9 in fixed index order; round-9 rebasing attack (A10) and round-10 alternative-birth attack (V1) written and run; both blocked (V2; check 7B's nine programs built from public fields, none adopted) | implementation; a stateless recovery leaf (unspecified) |
| Theorem RC (5.5): RecoveredDesc = OriginallyIssuedDesc | **proved in draft** (revision 5; its draft checked once by an AI agent, check 7B: no break; final pass masks indices not created by time t and defines Spoof over every scanned view, bound unchanged; unchecked since); Spoof 2^-222.5 / 2^-214.5 at Q = 1, 2^-30 / 2^-22 at 2^128, met | human review |
| Lemma BB (5.6): Theorem 1-Q' with birth-bound secrets | **proved in draft as a re-count** (revision 5): eps_S' unchanged, term (b) with m N_beta, Good' 2^-182.1 / 2^-166.1, Spoof inside eps_G'; headline +0.0014 bit (I). Check 7B found the reason for leaving the restore scan's tree values out of the targets wrong; the final pass gives Lemma D per label (item 4; B_treeown over N_T' + 2 N_A N_beta, no digit moves) and the honest-call count as a cross-check (-136.84 at budget II). A slot coupling first claimed to leave every constant unchanged is **withdrawn as stated** (leaf mass 2 N_A once the restore scan is masked; corrected it gives 2^-23.829230 / 2^-15.830072, weaker) | review of item 4 |
| Recovery trace satisfies the main theorem's premises (5.7) | **proved in draft** under A_dev, NV(W) and off Spoof (revision 5; was "argued"; check 7B checked the ten items, no hole) | Theorem 2 (liveness) for the restored wallet; review |
| What a restore recovers (5.4, "Recovery window") | **limited**: only coins of addresses still inside their delayed-path window, L P_alpha blocks from birth (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6; 2.8 years at Lambda 1, P 144), minus 2 P_alpha + 1 + W blocks; later coins are frozen for good (RC6); RC8 keeps half a window at a loss | the stateless recovery leaf; liveness after a restore |
| Fallback F1 (stock ML-DSA keygen) | one key: undecided (the exact 2^126.15 conclusion is withdrawn); many keys: not met, qualitatively | not a candidate |
| Fallback F2 (ML-DSA, 40-byte keygen) | sketch; needs hedged signing (deterministic signing gives a public test of K); exception to K2; lattice | dropped from the candidates |
| Inner commitments | all 40 bytes and tweaked in F3; R_o 40 bytes; a 32-byte SHA256(pk) commitment is not allowed under D40 | the Anchor leaf, if kept, needs a 40-byte commitment |
| Format D40 | specification only; needs a new witness version and activation | consensus specification, implementation |
| Fork / common prefix | **assumption**; Fork redefined with the first valid published body; AV and CB separate premises (Fact F2); Poisson estimate (comparison only) below 2^-128 from M_T = 67 (10 %), 203 (25 %) | a network theorem with explicit constants; bounds on the excluded ledger events |
| Eclipse of the signer | assumption; not computed | a price estimate |
| Record inclusion (Lemma IA, T*(X)) | sketch here; in `PROOF-E2.md` (Lemma C) proved in draft; round 10 found the record count right and no new defect | review |
| Bitcoin content binding (SHA256d) | **assumption; the generic bound stops certifying at 2^118.5**; not an attack; Bitcoin-wide | outside E2 |
| Liveness (Theorem 2) | proved under h_b <= h_view + W; a false inclusion proof can burn attempts (6.4) | eps_lead, eps_cens bounds |
| Human review | none of the above | everything |

**Verdict.** For the hash components (E2's delayed path with birth-bound secrets, Lemma W with 320-bit roots, premise R
with delta_R charged, F3 under the repaired Theorem F, and the recovery event Spoof) the composed displayed bound meets
the per-query criterion at both budgets: 2^-23.972237 (I) and 2^-15.974472 (II) at Q = 2^128, maximum of log2(B/Q)
-151.972 and -137.000. Revision 5 repairs the round-10 recovery counterexample (birth binding, Theorem RC), writes out
the Theorem F repairs and the Lemma W step-5 coupling, and withdraws the two Lemma W forms that were false. Its draft
was checked once by an AI agent (check 7B: no break, no error); the final pass closes the three gaps it found (Lemma D
per label for the restore scan's tree values, the time-dependent masked set, the recovery window) and its unclear
points, and moves no figure. End-to-end 128-bit security is **still not established**: no human has checked any of
it, and the final pass by no one; F3 is a stateful scheme whose bound holds only under RC5 and A_dev; recovery also
assumes NV(W), recovers only coins still inside their window (42.6 days at Lambda = 1, P = 6), and its liveness is not
proved; the ledger is an assumption (Fork redefined, AV and CB separate), and Bitcoin's own 256-bit content binding is
not certified at this target; format D40 does not exist on any network.

**Suggested public status line (revision 5, final pass; the round-10 reviewer's wording, adapted):** "E2 has a
conditional quantum proof draft, under review, for its 40-byte delayed path. Its stateful hash-based fallback, which
assumes signing devices cannot be cloned or rolled back, and its recovery procedure, which restores spending only for
recent addresses, have corrected proof drafts that are not yet independently reviewed. End-to-end 128-bit security has
not been established."

## 8. Checks run, prior work and credit

### 8.1 Checks

- `proof_e2_r11b.py` (final pass of revision 5, with the two main notes; `python3 -I`, standard library only): 7 of 7
  checks; output `proof_e2_r11b.out`, byte-identical on a second run. C1 the restore scan's tree values: every
  potential leaf and root as a target fails at budget II (-122.54), argument (a) with B_treeown over
  N_T' + 2 N_A N_beta and V_F = 1,237 leaves -23.972237 / -15.974472, argument (b) (honest calls) gives -151.97 /
  -136.84; C2 Lemma D per label on an exact toy; C3 the recovery window and restore deadline (brute force) and RC8;
  C4 V_F = 1,237 and the digit order; C5 the version birth window and W9 in index order (exact toy); C6 the text of
  the three notes.
- `proof_e2_e2e5.py` (revision 5, `python3 -I`, standard library only): 10 of 10 checks; output `proof_e2_e2e5.out`,
  byte-identical on a second run. V1 the round-10 alternative-birth attack at full size (scan adopts A', release of
  g_12 at 614, theft of A at 621 passes V3 to V7); V2 birth binding blocks it and every variant built from public
  fields, and recognises the genuine A with its issued birth only; V3 the restore scan cost; V4 outstanding records
  under W1' and e_R (149,835 cases) and the counterexample without W1'; V5 Lemma BB, Theorem RC's Spoof bound and the
  composed figures for the adopted re-count and the two weaker routes (the coupling with its corrected leaf mass,
  Spoof outside the square root), with the headline movement; V6 the Theorem F repairs (policy counterexample 3/(2N), the coupling
  on a toy, chain k = 80, V_F = 1,236 as first counted (1,237 with the intent hash, C4 above), B_F(Q + V_F) and its
  convexity); V7 Lemma W (step 5 on a toy, the v2
  counterexample, the max-form toy, the corrected v2 rows); V9 repeated restores and races (720 restores over every
  order of five fundings, two of them genuine); V8 the text of this note.
- `proof_e2_e2e3.py` (revision 3, `python3 -I`, standard library only): 20 of 20 checks; output `proof_e2_e2e3.out`.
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

- **The round-10 external reviewer** (summary in `REVIEW-R10.md`) found the alternative-birth counterexample to
  revision 4's recovery scan (checked by the reviewer with 40-byte SHAKE256 steps) and the repair route (authenticated
  equality of the recovered and the originally issued descriptor, or fail closed); the smaller recovery points
  (outstanding future records, A_dev against RC2, the DESC wording, the scope of RC5 and RC6); the policy counterexample
  to Lemma F-L (3/(2N)) and the six Theorem F repairs, including the zero-length chain walk (fix through checksum chain
  k = 80) and the verification-timing gap; the counterexample to revision 4's v2 form of Lemma W (2^-289 against about
  2^-315) and the toy against the max form (23/128 > 1/8), and the coupled query for step 5; the Fork redefinition,
  body availability and garbage-body remarks. Birth binding was named as an option by the round-9 reviewer
  (`REVIEW-R9.md`); revision 5 adopts it.
- **The round-9 external reviewer** (summary in `REVIEW-R9.md`) found the chosen-message collision attack on F3
  revision 2 and proposed the randomiser repair with its costs; found the rebasing attack and the recovery invariants;
  gave the four Lemma W repairs (the A_ent counterexample, projected conditioning, restricted independence with an
  event class, delta_R) and recomputed the composed figures -23.973593 / -15.974477; corrected the ML-DSA query
  accounting and found the deterministic-signing tester for K; gave the Poisson labelling, the bound-crossover
  wording and the T*(X) route for Lemma IA. The reviewer also confirmed AHU 2019 Theorem 3 from an author-hosted copy.
- The seventh AI check (`PROOF-E2-CHECK7B.md`, script `proof_e2_check7b.py`) tried nine programs built from public
  fields against birth binding at full chain length (none adopted), and found the wrong reason for leaving the restore
  scan's tree values out of term (d) together with both repairs, the time-dependent masked set of Theorem RC, the
  unquantified recovery window, the missing restore inputs (birth space start, label caps), the creation-order
  ambiguity of RC3, Spoof on the final chain only, the V_F and digit-order nits, the Lemma W wording and the stale
  cross-references. A concurrent check by another run (`proof_e2_check7.py`, no report file) agrees on the figures.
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

## 12. Revision 5 (round-10 external review, `REVIEW-R10.md`)

The round-10 items that belong to this note, in the reviewer's priority order, and what revision 5 does. The ledger
items for the main notes (the Fork redefinition in their text, body availability, the garbage body) are the other
author's; this note records them in 6.4. Nothing is disputed.

| Round-10 item | Revision 5 | Status |
|---|---|---|
| 1. Recovery: the alternative-birth counterexample (A' with birth 90 over the public G of an unfunded A of birth 100; g_12 released at 614; theft of A at 621) | Written out (5.2) and run at full size with real SHAKE256 (V1): the scan's unique match is A', the theft passes V3 to V7 | attack recorded |
| 1. Repair: authenticated equality RecoveredDesc = OriginallyIssuedDesc, or fail closed | **Birth binding** (RC0): the address secret's label includes (e_0, pcode, vf); recognition by recomputation (RC3); hints need no authentication. **Theorem RC** (5.5): equality off Spoof, Pr[Spoof] 2^-222.5 / 2^-214.5 at Q = 1, 2^-30 / 2^-22 at 2^128. Attacks reusing the genuine e_0, pcode, subtree or other fields tried (V2): none recognised. The MAC alternative is described and not adopted, with reasons (5.4). Cost: no on-chain byte; restore scan about 500 times slower (V3); Lemma BB (5.6): Theorem 1-Q' re-counted over every potential birth (headline +0.0014 bit at budget I; a slot coupling first claimed to move nothing is withdrawn as stated, its leaf mass doubles) | specification; Theorem RC and Lemma BB proved in draft, unchecked |
| 1. (a) Outstanding future-epoch records | Excluded: rule W1' and first restored epoch e_R under premise NV(W) (RC7, V4); the multiplicity case is not claimed | specification; NV(W) an assumption |
| 1. (b) A_dev allows one active device per root; RC2's disjoint ranges do not | RC2 rewritten: one active device per root; A_dev clause 1 says so; multi-device setups use several roots | done |
| 1. (c) DESC wording | "no derivation label is reassigned to a different address or creation descriptor" in K3 and 5.4; proposed to the main note's author, not edited there | proposed |
| 1. (d) RC5 and RC6 do not authenticate the delayed-path descriptor | Scope stated in 5.4 | done |
| 4. The recovery trace satisfies the main theorem's premises | 5.7: premise by premise (one owner, secrets, DESC, caps, W1, W2 and Lemma K, W10 off Spoof, F3, Lemma W, authorised intents) | proved in draft under A_dev, NV(W), off Spoof; liveness open |
| 2. F-L: independent-coordinate coupling | 4.7 step 2: E_aux with every labelled coordinate independent and one programmed point per tweak; exact on Good_P with no collision term; exposure of labelled coordinates, public outputs with hidden inputs; exact toy (V6) | proved in draft |
| 2. Owner-policy premise (the 3/(2N) counterexample) | Rule W10-F3 (3.4): acceptance, timing, signing index, intent and release choices read no unreleased F3 value; self-tests always pass; W10 applies to F3 and W9 is subordinate; counterexample exact (V6) | specification |
| 2. Randomised target as consistent programming | 4.7 step 3: H(x_o) := t_o, every later response at x_o included | done |
| 2. Lemma S' domain and honest evaluations | 4.7 step 4: D = non-owner chain, key and node inputs U all well-formed digest inputs; x_o withdrawn at signing before its prefix opens; owner evaluations confined to programmed owner points and the signing operation; validators, relays and terminal verifier counted | done |
| 2. Extraction A (zero-length walk) | 4.7 step 5.4: checksum chain k = 80, sum (15 - d_i) <= 1,200 = 0x4B0, leading digit <= 4, walk length >= 11 (V6) | done |
| 2. Extraction B (verification timing) | Terminal verification experiment with the signing history fixed; reduction from the protocol experiment (deterministic re-verification); V_F = 1,236 extra calls; Pr[Forge] <= B_F(Q + V_F), same printed figures; convexity of B_F(Q + V)/Q proved (4.7) | proved in draft |
| 2. Keep B_F(Q), 4,987 and convexity | Kept | done |
| 3. Lemma W step 5 through the coupled query | 3.2 step 5: p P_guess\|G <= Pr[x' in S] <= N_W 2^-k_in + N_W 2^-s; figures unchanged; toy (V7) | proved in draft |
| 3. v2 false under average A_ent (2^-289 against about 2^-315) | Revision 4's v2 form withdrawn; v2 restated with N_W in the source-input term (2^-284 on the example); 2.4 corrected (v2 at 256 bits: 2^34 / 2^42, not 2^3) | withdrawn and restated |
| 3. Max form unproved (23/128 > 1/8) | Withdrawn under A_ent; both old forms restated under the pointwise premise A_ent^pw, not adopted | withdrawn |
| 1. Repeated restores and races between loss and funding (work order) | 5.5: the scan is deterministic, I never grows after the first loss (RC3, A_dev), bindings depend on the set of on-chain programs, not their order; each later restore is a recovery trace with e_R recomputed; V9: 720 restores over all 120 orders of five fundings bind exactly the issued births | proved in draft (argument in 5.5); run at full size |
| (this revision's own correction) A first draft of revision 5 claimed that a slot coupling leaves Theorem 1-Q' as printed for birth-bound secrets with the restore scan | Withdrawn as stated: masking the unused births makes a leaf input match the slot's anchor or the unused birth's anchor of each label, so the leaf mass is 2 N_A 2^-n, not N_A 2^-n (a max taken for a sum); Lemma BB is the re-count (5.6); the corrected coupling (2^-23.829230 / 2^-15.830072) and Spoof outside the square root (2^-23.947031 / 2^-15.947898) are printed for comparison (V5) | corrected |
| 5. Ledger: Fork redefined, body availability, first published against valid body | 6.4 corrected; definitions stay the main note's | recorded |

**Reruns for revision 5** (every `proof_e2_*.py` with `python3 -I`, before and after the edits; outputs compared with
the saved files, not overwritten): all 21 earlier scripts exit 0. Byte-identical: bounds, check, check3, check4,
check5, e2e, e2e3 (20 of 20, A12 still passes), qrom, qrom3, r3, r4, r5, r7, r8 (R9 still passes), r9, r10 (T1 still
passes), sim. Different, explained: `proof_e2_check6` (11 of 12; its K10 passes only while the six passages it listed
are present, and revision 4 removed them, as section 11 records); `proof_e2_r6` (18 of 18; it prints the body line
counts of `PROOF-E2.md` and `PROOF-E2-QROM.md`, which the other author is revising); `proof_e2_r11` (the other author's
new script, being edited during this revision: its saved output has 15 checks, the current script 16, adding B8 on this
note's design; all pass). `proof_e2_lemmas` has no saved output; it prints ALL CHECKS PASS. New: `proof_e2_e2e5.py`,
10 of 10, output saved and byte-identical on a second run. **Final rerun** (after the last edit of this revision, with
the other author's notes and `proof_e2_r11.py` settled): every earlier script byte-identical to its saved output except
`proof_e2_check6` (11 of 12, as above) and `proof_e2_r6` (one line, the body line counts of the two main notes, now 2,417
and 1,259); `proof_e2_r11` is now byte-identical to its saved output (16 of 16).

## 13. Revision 5, final pass (seventh AI check, `PROOF-E2-CHECK7B.md`)

The first pass of revision 5 was interrupted before it was complete; an AI agent then checked that draft (kept as
`PROOF-E2-E2E-r5-draft.md`) with the drafts of `PROOF-E2.md` revision 11 and `PROOF-E2-QROM.md` revision 9:
`PROOF-E2-CHECK7B.md`, 13 findings, **no break, no error, three gaps**, several unclear points; every figure
reproduced. The final pass answers each finding below. Nothing is disputed. No displayed figure moves
(`proof_e2_r11b.out` C1, C4). The attacks and toys cited are the round-10 reviewer's unless marked; the gaps were found
by the check. The final pass has not been checked by anyone.

| Check-7B finding | Category | Final pass |
|---|---|---|
| 1: birth binding stops the alternative-birth attack class (nine programs from public fields, full chain; label-only derivation adopts four) | ok | Nothing to do; recorded in 8.2 and section 7. |
| 2: the restore scan's leaf and root values left out of term (d) for a reason about usefulness, not about S4'; counting them breaks budget II (-122.54); term (b) and (d) count inconsistently | gap | 5.6 item 4: **Lemma D per label** over the birth-indexed set C_lambda (D1 to D4 checked; the scan runs after the last creation), so T stays at N_T' setup-fixed values and the scan's values join B_treeown (2^-204.1 / 2^-188.1); argument (b), honest calls, as a cross-check (-151.97 / -136.84); a paragraph on why term (b) keeps every pre-sampled chain (no per-label chain slot without Lemma BCP, which fails with Lambda in the birth) while term (d) does not. C1, C2. The same in `PROOF-E2-QROM.md` 9.7. |
| 3: Theorem RC's masked set "never created" depends on the future; Lemma H needs a function of the registers | gap | 5.5 (ii): indices **not created by time t**, an index leaves at its creation (AC's D4); after the first restore the two sets coincide, so the bound is unchanged. Lemma BB item 2 and the QROM note say the same. |
| 4: the recovery claim does not say which coins a restore freezes | gap | 5.4 "Recovery window": necessary condition h_R - e_0 P_alpha <= (L - 2) P_alpha - 1 - W, table of L P_alpha (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6; 2.8 years at P 144), late payments frozen; rule **RC8** (sweep before half the window) with its restore deadline; the header, (d), 5.7, 5.8 and section 7 carry the condition; the public line says "only for recent addresses". C3. |
| 5: the backup holds neither the start of the birth space nor the label caps; hints above the cap | unclear | 2.3: birth space and label cap are constants of QW1 version 1 (E_act(P) = floor(H_act / P), window 2^20 epochs; C_lab in fixed index order), so a restore needs the root only; RC3 ignores hints outside the birth space or at or above C_lab, so the scanned set is the N_A N_beta pairs Theorem RC counts. C5. |
| 6: RC3 recomputes candidates "in the creation order" | unclear | RC3 and 3.4 step 4: W9's duplicate check runs in fixed index order over every label below C_lab, created or not, at creation and restore alike; a deviating device differs only on a repeated 128-bit salt (C_lab^2 2^-129, liveness only). C5 (exact toy: creation order not reproducible, index order always). |
| 7: Spoof defined on the final chain only | unclear | 5.5: Spoof over every chain view any scan reads; N_X counts those programs (section 1); the bound and Lemma W's admissibility unchanged (3.3). |
| 8: Theorem F repairs correct; nits: V_F = 1,237 with the intent hash; state the digit order | ok, two nits | 4.7: V_F = 1,237, no digit moves (C4); 4.5: every value most significant first, and 4.7 step 5.4 says that the leading-digit bound needs it (with least significant first a zero-length walk exists, C4). |
| 9: Lemma W step 5 correct; reword as conditional independence given (u, Z); v2 and max withdrawals right | ok, one wording | 3.2 step 5 reworded. |
| 10: RC7 and section 5.7 hold (+ 2 is the smallest offset that works) | ok | Nothing to do. |
| 11: E2E 6.4 still says "published bodies" without "valid", AV, CB or Fact F2 | unclear | 6.4 aligned with `PROOF-E2.md` 2.2 (first valid published body, AV, CB, Fact F2); header bullet (f) and section 7. |
| 12: stale cross-references (5.6 and section 7 say the QROM note is not updated; the DESC message to the main note's author is answered; the main note's DESC row) | unclear | 5.6's closing paragraph, 5.4's DESC paragraph and section 7 updated; the main note's DESC row now points to Theorem RC (`PROOF-E2.md` 14.9). |
| 13: figures reproduce | ok | Nothing to do. |

**Reruns for the final pass** (every `proof_e2_*.py` with `python3 -I -B`, before and after the edits; outputs
compared with the saved files, not overwritten): listed in `PROOF-E2.md` 14.9.
