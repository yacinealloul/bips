```
  BIP: ?
  Layer: Consensus (soft fork)
  Title: Sundial: hash-only spending with sealed epochs
  Authors: Yacine Alloul (Qlyphs Labs) <yacine.alloul1@gmail.com>
  Status: Draft
  Type: Specification
  Assigned: ?
  License: MIT
  Requires: 141, 341, 350
```

## Abstract

Sundial defines a spending path for new outputs that needs no signature and no assumption beyond the security of
hash functions. An output of the new type P2SD (Pay to Sealed Epochs) commits to two leaves under a 40-byte hash
tree: a hash-path leaf and a hash-based one-time-signature fallback leaf. To spend through the hash path, the owner
publishes, during one epoch of P blocks, a 40-byte commitment to the exact transaction it wants to make, keyed by
a secret that belongs to that epoch. After the epoch has closed and a few more blocks have been mined, the owner reveals
the epoch's secret, a value of a hash chain, and the transaction becomes valid for the rest of the next epoch. Because
the secret is revealed only once its epoch is sealed in the chain, nobody who learns it can add a commitment to that
epoch without reorganising the blocks that sealed it. A withheld or censored spend expires and only freezes the coin
until the owner tries again.

The document specifies the output, witness and validation rules for a 40-byte witness program (format D40, the
P2SD output), a variant that fits as a leaf of BIP-360 (P2MR) outputs (format O), the record carrier, the fallback
leaf, the behaviour under chain reorganisations, and the wallet rules that the security argument depends on. The
design and its security argument exist as long internal notes. Their draft hash-security proofs (the 40-byte delayed
path, the stateful fallback and wallet recovery) meet the stated 128-bit per-query criterion under explicit model
assumptions. The bounds exclude a fork event that the proofs compute from the public record as it stood strictly
before each release; it is proved in draft equal to the chain-level fork event on executions where a ledger premise
holds, and the probability of the fork event or of a failure of that premise is not bounded. End-to-end Bitcoin
security remains unproved, and the drafts await independent human review (section Security).

## How this proposal was written

This proposal was designed, specified and analysed by AI agents. Qlyphs Labs runs a group of AI agents, the Qlyphs
Fleet, in which some agents write the design and its proofs, others act as hostile checkers that try to break them,
and others revise. An independent AI model, run separately, served as an outside referee over ten review rounds.
Two real attacks were found this way and fixed (a chosen-message collision in the fallback and a wallet-recovery
attack), and every figure in this document is recomputed by scripts published with it.

No human cryptographer or Bitcoin developer has reviewed the proofs yet. They are proof drafts, not established
results. Qlyphs Labs is responsible for this document and asks for human review of the quantum security reductions,
the consensus rules and the reference code.

## Motivation

**Quantum risk to signatures.** Every spending path of Bitcoin today rests on the discrete-logarithm problem on
secp256k1. Shor's algorithm solves it on a large enough quantum computer, and an output whose public key is known
(reused addresses, Taproot key paths, any spend sitting in the mempool) would then be spendable by whoever runs it.
BIP-360 (P2MR) removes the key path, so that new outputs can commit only to script leaves; it leaves open which
post-quantum spending conditions those leaves should hold.

**Cost of post-quantum signatures.** Standardised post-quantum signatures are large. An ML-DSA-87 signature and key
together exceed 7 kB in a witness; stateless hash-based signatures at a 128-bit post-quantum target are of the same
order or larger. Even a one-time Winternitz signature with 40-byte values, as used for this proposal's fallback leaf,
costs 931 vB per input. Paying that for every ordinary payment would multiply the weight of a typical transaction
several times over.

**Why a signature-free hash path.** A hash-only commit, wait and reveal path is much smaller: the 40-byte one-chain format, the one aimed
at the 128-bit target, adds about 24 % to the weight of a one-input, two-output payment compared with a P2TR key-path
spend (section Costs). Its security rests on preimage and collision resistance of SHAKE256 and on the order of blocks,
not on any number-theoretic or lattice problem. The price is latency (an epoch plus a wait: at P = 6, 7 blocks on
average and 10 at worst from the decision to pay, about 1.2 hours) and a dependence on the chain not being reorganised back into a sealed epoch. Sundial makes that dependence
explicit and bounded per address: the required depth grows with the value an address may hold.

**Design goal: hold even if P = BQP.** The path must stay secure even if P = BQP, that is, even if every problem a
quantum computer solves efficiently, discrete logarithms included, also has an efficient classical algorithm. In that
world elliptic-curve keys could fall without warning and without any quantum hardware. Sundial therefore uses no
elliptic-curve key on any spending path of a P2SD output, gives no credit for slow quantum hardware, and lets the
adversary of its security argument compute discrete logarithms and make quantum queries to the hash functions. The
argument is in the (quantum) random oracle model: it bounds attacks that treat SHAKE256 as an ideal hash, and it
does not cover structural weaknesses of SHAKE256 itself.

## Overview

**Keys that belong to epochs.** Time is cut into epochs of P blocks (P is 6, 12, 36 or 144, chosen per address).
Epoch e is the set of heights h with floor(h / P) = e. Each address holds a hash chain g_0, g_1, ..., g_N computed
backwards from a secret top: g_{q-1} is a hash of g_q. The leaf of the address commits to the anchor G = g_0 and to its
birth epoch e_0. With one fee level per epoch (Lambda = 1), the secret of epoch e_0 + i is g_{i+1}, and its epoch key is a hash of
that value with the address salt and the epoch number. Revealing g_{i+1} reveals every g_q with q <= i + 1, hence the
keys of epochs up to e_0 + i, and nothing about later epochs. (A variant adds a second chain running forwards, so that
one release reveals exactly one epoch; section Specification.)

**Commit, seal, reveal.** To pay, the wallet builds the transaction, hashes it (all of it except witnesses) into a
64-byte intent I, and computes a 40-byte record c = H(epoch key, salt, epoch, outpoint, I). Anyone may carry the
record on chain: it travels in the annex of any Taproot, P2MR or P2SD input, at witness weight, and a sponsor can
batch thousands of them. When the record is in a block of the current epoch e, the owner waits. After epoch e closes and
M_T more blocks have been mined, the signer releases the chain value of epoch e. The spending transaction carries that
value and a pointer (height, ordinal) to the record; validators recompute the chain up to the anchor, recompute the
epoch key, and check that the record at the pointer equals the commitment to this transaction. The spend is valid only
in epoch e + 1, at least M_T blocks after epoch e closed.

**Why the release is safe.** Once the value of epoch e is public, anyone can compute epoch e's key, but epoch e has
already closed: a new record would have to sit in a block of epoch e, which means replacing at least M_T + 1 blocks
the signer had seen. The current epoch e + 1 needs the next chain value, which is a preimage nobody knows. So a
front-runner who sees the release can do nothing, and an attacker who withholds or censors the spend only makes it
expire at the end of epoch e + 1 (within the bounds and premises of section Security). The owner then registers again
in a later epoch; each attempt uses one of the address's L epochs (L = 1,023, or 255 with the fee ladder). M_T is the
address's wait tier: larger values need deeper waits (section Specification, parameters).

**Fallback.** The second leaf of every P2SD output is a stateful hash-based one-time signature (F3): four one-time keys
under a small tree, all values 40 bytes. It spends at once, needs no record and no wait, costs 931 vB per input, and is
meant for urgent spends, values above the address's tier, and addresses whose epochs are used up.

**Worked example** (P = 6, tier 0 so M_T = 3, one chain, Lambda = 1; these are the values of the test vector
`valid-single-chain-earliest`).

| Height | What happens |
|---|---|
| 930,000 | Wallet creates address A1 with birth epoch e_0 = 155,000 (heights 930,000 to 930,005). Its 40-byte program is `6b9362db...751a96c9`. A payer funds it with 50,000 sat (tier 0 allows up to 80,000 sat). |
| 930,058 | The owner decides to pay. The wallet builds the transaction (payee and change outputs), computes the intent I and the epoch key of epoch 155,010 (heights 930,060 to 930,065), and the 40-byte record. |
| 930,061 | A sponsor's transaction carries the record in its annex; it is mined at ordinal 17 of block 930,061, inside epoch 155,010. |
| 930,065 | Last block of epoch 155,010: the epoch is sealed. |
| 930,068 | The signer has checked headers up to 930,068 = (e + 1) P + M_T - 1 and the record's inclusion. It releases g_11 (epoch index i = 10, position i + 1). |
| 930,069 to 930,071 | The spend, carrying g_11 and the pointer (930,061, 17), is valid only at these three heights. It is mined at 930,069. |
| after 930,068 | Anyone can now compute g_q for q <= 11, hence the keys of epochs up to 155,010, all sealed. A competing record would need a block at height 930,065 or below: a reorganisation of at least 4 blocks. Epoch 155,011's key needs g_12, a preimage of g_11. |
| 930,072 | Had the spend not been mined, it is now invalid on this branch: the attempt has expired, and the owner may register for a later epoch (W5). Only a reorganisation to a branch whose next height is at most 930,071 would make it eligible again (rule R3). |

## Specification

The key words "MUST", "MUST NOT" and "MAY" are to be read as in RFC 2119. Values called *placeholder* are not
assigned and MUST be fixed before deployment.

### Conventions and encodings

- SH(d, m, n) is the leading n bytes of SHAKE256(byte(len(d)) || d || m), with d an ASCII domain string.
- le16, le24, le32, le64: little-endian unsigned integers of 2, 3, 4 and 8 bytes; be32: big-endian, 4 bytes.
  compact_size is Bitcoin's variable-length integer.
- op = txid (32 bytes, internal byte order) || le32(vout): a 36-byte outpoint.
- Every hash input is a concatenation of fixed-length fields, except the intent template, which is length-prefixed as
  in BIP-341. All encodings are injective.
- Value profile: n_v = 40. Chain values, epoch keys and address secrets are 40 bytes. (The notes also analyse
  n_v = 32; it does not meet the 128-bit target, see Rationale. Using n_v = 40 for both formats is a proposal of this
  draft.)
- Domain strings keep the working names of the notes ("SE2/...", "SE2D/...", "QFB/...", "QW1/..."); they MAY be
  renamed before deployment, which changes every test vector.

### Parameters

| Name | Value | Role |
|---|---|---|
| leaf version, hash path | 0xC6 (control byte 0xC7), placeholder | the hash-path leaf |
| leaf version, fallback | 0xC8 (control byte 0xC9), placeholder; 0xC9 is a proposal of this draft | the F3 leaf |
| witness version of P2SD | w_D, placeholder (the reference code and vectors use 3) | format D40 |
| P | 6, 12, 36 or 144 blocks | epoch length, per address |
| Lambda | 1 or 4 | fee-ladder levels per epoch |
| L | 1,023 if Lambda = 1; 255 if Lambda = 4 | epochs per address (hash-path lifetime) |
| S_max | 1,024 | chain steps per input, worst case (implied by L) |
| tiers T | 0 to 4, waits M_T = 3, 6, 20, 50, 100 blocks | wait after the epoch closes |
| value caps V_T | 80,000; 290,000; 13,800,000; 12,800,000,000 sat; none | largest value tier T may hold (subject to revision) |
| allowed (P, T) | M_T <= P - 3 (11 pairs) | a spend window of at least 3 blocks |
| R_max | 262,144 record bytes per block (6,553 records) | ordinals fit 2 bytes |
| retention | 288 blocks | oldest record a spend may point to |
| n_max | 64 members per record | |

M(val) is the smallest M_T with val <= V_T. The caps are the "hard bound" of the notes: with every input of every
block at the cap and a 45 % mining coalition, the value exposed to a reorganisation of the tier's depth stays bounded.
They are an economic policy input, not part of the security proof, and are **subject to revision**.

**pcode** (1 byte): bits 0-1 select P (6, 12, 36, 144), bit 2 selects Lambda (0: 1, 1: 4), bits 3-5 the tier T,
bits 6-7 zero. A pcode with T > 4, nonzero bits 6-7 or M_T > P - 3 is invalid: the hash path of an output whose leaf
holds it can never be spent (it is not anyone-can-spend). There are 22 valid pcodes.

| P | allowed tiers (M_T) | largest value | spend window per epoch | hash-path lifetime (Lambda = 1) |
|---|---|---|---|---|
| 6 | 0 (3) | 80,000 sat | 3 blocks | 43 days |
| 12 | 0, 1 (3, 6) | 290,000 sat | 9 or 6 blocks | |
| 36 | 0 to 2 (3, 6, 20) | 13,800,000 sat | 33 to 16 blocks | |
| 144 | 0 to 4 (3 to 100) | no cap at tier 4 | 141 to 44 blocks | 1,023 days |

### Hash chains and epoch keys

For an address alpha with secret t (40 bytes, derived as in Wallet requirements), salt sigma (16 bytes, defined
below) and N = Lambda L:

```
Step_d(x, sigma, pos) = SH(d, x || sigma || be32(pos), 40)            66-byte input, one Keccak-f permutation

g_N     = SH("SE2/gtop", t || sigma, 40);   g_{q-1} = Step_"SE2/g"(g_q, sigma, q),   q = N .. 1;   G = g_0
f_0     = SH("SE2/ftop", t || sigma, 40);   f_{i+1} = Step_"SE2/f"(f_i, sigma, i),   i = 0 .. L-1; F = f_L
          (two-chain variant only)

epoch index i = e - e_0 in [0, L);  ladder level j in [0, Lambda);  g-position q(i, j) = Lambda i + j + 1
epoch key  kappa_{alpha,e} = SH("SE2/key", sigma || le24(e) || g_{q(i,0)}, 40)                one chain
           kappa_{alpha,e} = SH("SE2/key", sigma || le24(e) || f_i || g_{q(i,0)}, 40)          two chains
release (e, j) = g_{q(i,j)}  (one chain);   (f_i, g_{q(i,j)})  (two chains)
```

g runs backward and f forward, so a release (f_i, g_q) gives every f at index >= i and every g at position <= q.
With two chains one release gives the key of its own epoch only, at levels <= j. With one chain it also gives the keys
of every earlier epoch, which are all sealed by then (Rationale). Both variants are specified; the notes leave the
choice open. Which variant an input uses is read from its witness length (proposal of this draft).

### Output: format D40 (P2SD)

```
leaf script   S     = [F (40)] || G (40) || le24(e_0) || pcode (1)          44 bytes (one chain), 84 (two chains)
Leaf40(v, s)        = SH("SE2D/leaf", byte(v) || compact_size(len(s)) || s, 40)
Branch40(a, b)      = SH("SE2D/branch", min(a, b) || max(a, b), 40)        (lexicographic order)
B                   = Leaf40(0xC8, S_fb)          the fallback leaf (F3, below); 40 bytes
sigma               = B[0:16]                     the address salt, public
program             = Branch40(Leaf40(0xC6, S), B)                          40 bytes
scriptPubKey        = OP_w_D <40-byte program>
address             = bech32m (BIP-350), witness version w_D, 40-byte program
```

The tree has depth exactly one and exactly two leaves: the hash-path leaf and the fallback leaf. Every tree hash is 40
bytes wide (the reason is in Rationale). A spend through any other leaf version is invalid (proposal of this draft;
an upgrade path through unknown leaf versions, as BIP-342 has, is an open question). Version w_D MUST be a witness
version not otherwise assigned, so that unupgraded nodes treat P2SD outputs as anyone-can-spend (BIP-141) and the
rules below only restrict.

### Intent

```
I = SH("SE2/intent", T, 64)
T = le32(nVersion) || le32(nLockTime) ||
    ladder flag: 0x00  |  0x01 || u (1) || le32(s_l) ||
    compact_size(n_in) || for each input:
        txid (32) || le32(vout) || le32(nSequence) || le64(spent amount) ||
        compact_size(len) || spent scriptPubKey ||
        0x00  |  0x01 || SHA256(compact_size(len(annex)) || annex)      (the annex of that input, if any)
    compact_size(n_out) || for each output:
        le64(value') || compact_size(len) || scriptPubKey
value' = value, except value'[u] = value[u] + j s_l in ladder mode         (the level-0 template value)
                                       (u: the change output; s_l: the ladder's fee step in satoshis)
```

I covers the whole transaction except witnesses, every input's annex included, as SIGHASH_ALL does. The byte orders
follow Bitcoin's transaction serialisation (proposal of this draft; the notes give the fields and widths).

### Records and carrier

A **record** commits to one owner's inputs in one transaction. For n owner inputs (1 <= n <= 64) of addresses that all
have the same P, in input order:

```
c = SH("SE2/rec", byte(n) || [ kappa_k || sigma_k || le24(e_k) || op_k ] for k = 1..n || I, 40)
```

kappa_k, sigma_k and e_k are member k's epoch key, salt and the epoch the record is for. Several owners in one
transaction each make their own record over the same I.

**Carrier** (the whole subsection is a proposal of this draft built on the notes' choice of an annex TLV; it is an
open question). Records travel in the annex of inputs that spend Taproot (witness v1), P2MR (v2) or P2SD outputs:

```
annex = 0x50 || TLV*;   TLV = compact_size(type) || compact_size(length) || value
type 0x51 (placeholder): value = a nonempty list of 40-byte commitments (length a multiple of 40)
```

- A type-0x51 TLV MUST parse completely, else the transaction is invalid. A block MUST NOT carry more than R_max
  bytes of record values in total.
- The commitments of a block are numbered in block order (transaction index, then input index, then position in the
  TLV) by an ordinal in [0, 6,553).
- Because every signature hash and every intent commits to the annex, a relay or miner cannot edit a record without
  invalidating its carrier input. Anyone may carry anyone's record, and a record does not say who made it; a spend does link to its record and
  carrier (privacy is not analysed in the notes).

### Hash-path witness (format D40)

```
witness = [ W , control ]  (optional annex)
W       = [f_i (40)] || g (40) || le24(e_0) || pcode (1) || le24(h_r) || le16(ord)
          ladder mode, lowest-index hash-path input of the transaction only: || j (1) || u (1) || le32(s_l)
control = 0xC7 || B (40)
```

W is 49 bytes (one chain), 55 (one chain, ladder), 89 (two chains) or 95 (two chains, ladder); g is the released
g_{q(i,j)}. The pointer (h_r, ord) is absolute: the same witness is valid at every height of the spend window.

### Validation rules (V1 to V8)

A transaction tx in a block at height s is valid only if every P2SD input x spent through the hash path (value val)
passes the following rules. The **lowest-index** hash-path input of tx decides ladder mode: tx is in ladder mode if
and only if that input's W carries the ladder fields.

- **V1 Format.** W parses with one of the four lengths; pcode is valid; the control block is 41 bytes with control
  byte 0xC7. Ladder fields appear only in the lowest-index hash-path input. In ladder mode every hash-path input has
  Lambda = 4, and j < 4, u < n_out, value[u] + j s_l <= MAX_MONEY; otherwise j = 0.
- **V2 Tier.** M(val) <= M_T.
- **V3 Pointer.** h_r < s, s - h_r <= 288, and the block of this chain at height h_r has a commitment with ordinal
  ord; call it R.
- **V4 Epoch.** e = floor(h_r / P), i = e - e_0, 0 <= i < L, floor(s / P) = e + 1 and s - (e + 1) P >= M_T. So
  s lies in the **spend window** (e + 1) P + M_T <= s <= (e + 2) P - 1, where s is the height of the block that
  includes tx, on that block's own branch (rule R1 below).
- **V5 Chains and reconstruction.** Let sigma = B[0:16]. Step g backward from position q(i, j) down to 1; let g_key
  be the value reached at position q(i, 0) (after j steps) and G' the value at position 0. With two chains, step f
  forward from position i through L - 1 to F'. With S' = [F'] || G' || le24(e_0) || pcode, require
  Branch40(Leaf40(0xC6, S'), B) = program.
- **V6 Key.** kappa = SH("SE2/key", sigma || le24(e) || [f_i] || g_key, 40).
- **V7 Group.** The hash-path inputs of tx with the same (h_r, ord), in input order, form a group of at most 64
  members, all with the same P, else tx is invalid. Require R = c(members' (kappa, sigma, e, op), I(tx)).
- **V8 Ladder.** I(tx) is computed with value'[u] = value[u] + j s_l, so the fee at level j is fee_0 + j s_l, and a
  record serves every level of its ladder.

The chain work per input is (L - i) + q(i, j) <= S_max = 1,024 steps. A third party who saw the release at level j
can rebuild the same transaction at any lower level j' < j (a lower fee only); it cannot reach level j + 1, which
needs a preimage.

### Reorganisations (R1 to R5)

The spend window is kept as it is under reorganisations; validity is decided per branch. Rule names are those of the
notes (section 1.8 of the main note, added after external review round 11; R3 and R4 reworded after external review
round 12; R4's settlement depth reworded again after external review round 13).

- **R1 (consensus: the window is kept).** V1 to V8 are unchanged. A block at height s that carries a hash-path spend
  for a record of epoch e is valid only if, **on that block's own branch**, (e + 1) P + M_T <= s <= (e + 2) P - 1
  and the record is at (h_r, ord) on that branch (V3). The verdict is a function of the block and of its branch
  below it, as for every consensus rule. It does not depend on the tip, on later blocks, or on whether the
  transaction was confirmed on another branch.
- **R2 (a confirmed spend stays valid).** A spend included at an eligible height stays valid as the tip advances:
  later blocks do not change the verdict of an earlier block.
- **R3 (after a disconnect).** If the block that carries the spend is disconnected, the spend is valid again only if
  it is re-included at a height that qualifies on the new branch; the window does not move. Nodes recheck the
  transaction when it returns to the mempool and evict it when it cannot go into the next block of the active branch:
  the next height is above (e + 2) P - 1, or its record or a funding output is not on that branch. (Bitcoin Core
  already rechecks transactions returned from disconnected blocks against the new tip; the window check would be one
  more such check. It is not implemented anywhere.) **After a disconnect, the wallet re-evaluates the inputs, the
  registration pointer and the full epoch window for next-block inclusion on the active branch.** A next height below
  (e + 1) P + M_T is a wait, not a failure. A missing record or funding output can come back with a later
  reorganisation, and so can a next height inside the window (a branch with fewer blocks): an eviction is a node's
  decision about its current branch, not a property of the spend. **If the attempt expires on that branch** (next
  height above (e + 2) P - 1, spend not included), the wallet may register for a later eligible epoch under W5. An
  earlier version of this draft said "an evicted spend is dead"; that sentence is withdrawn, because a later tip can
  restore eligibility. Safety does not depend on the wallet's choice here: both spends carry released, hence
  authorised, intents, and if the old spend is included in the final chain in a block created after the release of a
  later epoch e' > e, its height is at most (e + 2) P - 1 <= (e' + 1) P - 1, below that release's tip, so the run is
  in Fork for that release. The reference code also holds, rather than evicts, a spend whose window has not yet
  opened on the new branch, which can happen only after a reorganisation to a branch with more work at a lower height
  (proposal of this draft).
- **R4 (confirmation depth is for settlement only).** Recipients use confirmation depth to decide when they treat a
  payment as settled; consensus does not use it. **Settlement depth counts the spend's confirmations on the current
  active branch.** Former confirmations on a branch that was later disconnected may be kept as history, but they do
  not count toward settlement. (An earlier version of this draft counted them; that can call a payment settled while
  it has fewer confirmations on the active branch, or none: in the notes' toy, 5,760 of 10,400 runs at a threshold of
  6, 800 of them with the spend absent from the active branch, script `proof_e2_r14.py`, check D4.) The wait tier M_T
  is a different quantity and stays explicit
  in consensus and in the wallet: it fixes the window's first height (e + 1) P + M_T (V4, R1), the signer's earliest
  release tip (e + 1) P + M_T - 1 (W2), the slack of R5 and the depth M_T + 1 at which a header divergence is Fork
  (section Security). A rule that gave old confirmations a consensus status (for example "valid again on
  re-inclusion once confirmed in the window", or a window that grows with depth) would make a block's validity depend
  on its history, and any extension of the window beyond (e + 2) P - 1 breaks Lemma T(ii), the one place where the
  security argument uses the one-epoch window.
- **R5 (wallet slack).** At the earliest release, a wallet that allows for W blocks of the final chain it has not
  seen and C blocks for inclusion needs **W + C <= P - M_T**. A re-inclusion after a reorganisation is a new
  inclusion at its own height, inside the same deadline. At P = 6 (tier 0, M_T = 3) with C = 3 the headroom is
  **zero**: W = 0, so any unseen block or any delay in inclusion can make the attempt expire. Longer epochs buy slack:
  W <= 6 at P = 12, M_T = 3; W <= 30 at P = 36, M_T = 3; W <= 138 at P = 144, M_T = 3 (all at C = 3). **Wallets
  should prefer a longer P** unless they need the latency of P = 6. (Values from `bip-sundial/bip_figures.out`.)

**What a reorganisation can still do.** A reorganisation that removes only the spend, while the record and its epoch
stay, can make the spend expire: if the new branch passes (e + 2) P - 1 without re-including it, it is invalid from
then on. Example (worked example above, window 930,069 to 930,071): the spend is mined at 930,071; a reorganisation
from 930,071 to a branch of tip 930,072 without it; the mempool evicts it; the record at 930,061 stays. The attempt
has expired on that branch: a freeze, not a theft (under the premises of section Security), and the owner may
register again (W5). Only a further reorganisation to a branch whose next height is at most 930,071 would make the
spend eligible again (R3). A transaction that spends an output of the expired spend becomes invalid with it. A
reorganisation that reaches the released epoch deeply enough to change the signer's checked view is the event Fork
(section Security).

The notes check R1 to R5 on a toy ledger with a validator, a mempool and reorganisations, at both window edges for
all 11 allowed (P, M_T) pairs (10,766 runs: no inclusion outside the window on any branch, no verdict change as the
tip advances, the mempool evicts exactly the expired spends or those whose record is gone; 590 runs expire through
a reorganisation that removed only the spend; both rejected alternatives of R4 fail). A second toy, added after
external review round 12, applies two successive reorganisations: an eviction is not final (22,902 second
reorganisations restore eligibility, 2,310 after a missing record or funding output and 20,592 after an expiry), no
inclusion lies outside the window, and all 13,932 inclusions of the old spend after a later epoch's release are in
Fork for that release (notes' script `proof_e2_r13.py`, check R1). The toys restate the rule as arithmetic on heights
and branches: they show the rule is consistent at the edges, not that any node implements it. The reorganisation
test vectors (section Reference implementation) exercise the same edges on real spends, including a second
reorganisation that undoes an eviction.

### Fallback leaf F3 (leaf version 0xC8)

Per address and candidate (derivation in Wallet requirements):

```
P        = 32-byte public seed;  x[o][k] = 40-byte chain starts, o < 4 (one-time keys), k < 83;  R_o = randomiser
chain    C(o, k, j, v) = SH("QFB/chain", P || byte(o) || le16(k) || byte(j) || v, 40)     step j -> j + 1, j < 15
y[o][k]  = 15 steps of C from x[o][k]
pkc[o]   = SH("QFB/pk", P || byte(o) || y[o][0] || ... || y[o][82], 40)
node(l, i, a, b) = SH("QFB/node", P || byte(l) || byte(i) || a || b, 40)
R_fb     = node(2, 0, node(1, 0, pkc[0], pkc[1]), node(1, 1, pkc[2], pkc[3]))
S_fb     = P || R_fb                                    72 bytes;  B = Leaf40(0xC8, S_fb)
digest   d[o] = SH("QFB/msg", P || byte(o) || R_fb || R_o || I, 40)      I with ladder flag 0x00
digits   80 base-16 digits of d[o] (high nibble before low), then 3 base-16 digits of sum(15 - digit) (RFC 8391)
signature = byte(o) || R_o (40) || the 83 chain values at the digit positions (40 each) || 2 path nodes (40 each)
                                                                                         3,441 bytes
witness  = [ signature , S_fb , control ],  control = 0xC9 || Leaf40(0xC6, S) (40)        3,560 bytes
```

Rules (names FV1 to FV3 are a proposal of this draft): **FV1** the signature is exactly 3,441 bytes, S_fb 72 bytes,
the control block 41 bytes, and **o < 4**, checked before any hashing; **FV2** recompute d[o] with the R_o taken from
the signature, walk each chain from its digit to position 15, compute pkc[o], climb the two path nodes (the sibling
key commitment, then the sibling level-1 node) and require R_fb; **FV3** require Branch40(Leaf40(0xC8, S_fb), node) =
program. Without the index rule, o = 4 would make validators use tweaks that carry no owner value.

### Variant O: a leaf of a BIP-360 (P2MR) output

For deployment without a new witness version, the hash-path leaf can sit in an ordinary P2MR output whose root is
TapBranch(TapLeaf(0xC6, S), B), B a 32-byte BIP-360 subtree whose leaves are all post-quantum signature leaves (their
specification is outside this draft). The witness is `[A, S, control]` with the literal leaf script S, because BIP-360
checks the root over the literal second-to-last witness element before any leaf-version rule:

```
A       = [f_i] || g || le24(h_r) || le16(ord)  [|| j || u || le32(s_l)]        85 or 45 bytes without the ladder
S       = [F] || G || le24(e_0) || pcode                                       84 or 44 bytes
control = 0xC7 || one 32-byte path node                                         33 bytes
```

Leaf-0xC6 semantics: the stack left after removing S, the control block and the annex is exactly [A], and the input
passes V1 to V8 with V5 read as: read F, G, e_0, pcode from S, step the chains from the released values, and require
F and G. If BIP-360 keeps BIP-341's rule that an unknown leaf version succeeds after the root check (to be confirmed
against its final text), these rules only restrict and are a soft fork on top of BIP-360. **Variant O cannot reach a
128-bit post-quantum target** because its tree hashes are 256 bits wide (Rationale); it is specified for
completeness and comparison.

## Wallet requirements

The security argument holds only for wallets that follow these rules. Rule names are those of the notes.

### Root, backup and derivation (QW1)

- **Root.** R = SH("QW1/root", tw || e, 40), with the tweak tw = 16 zero bytes (version 1) and e at least 128 bytes from at least
  two independent entropy sources, with at least 320 bits of min-entropy against the adversary's side information
  (assumption A_ent). No single 256-bit generator state may produce e. e is hashed once and erased (K0).
- **Backup QW1-32.** Version 1 (4 bits) || R (320 bits) || checksum (28 bits) = 352 bits = 32 words of 11 bits; the
  checksum is the leading 28 bits of SH("QW1/backup", byte(1) || 16 zero bytes || R, 4). A machine form is bech32m with
  human-readable part "qw" over byte(1) || R (75 characters). It is not BIP-39: BIP-39 seeds carry at most 256 bits,
  and 24-word seeds do not meet the composed target (Security). Bit order (most significant bit leading, as BIP-39) and
  the choice of the 2,048-word list are proposals of this draft. The backup holds no address descriptors.
- **Derivation.** Every secret is one call Der(d, lambda) = SH(d, byte(1) || tw || R || lambda, out_len), with fixed-length
  labels; no secret intermediate is shorter than 320 bits (K2); R is read only by Der (K1); labels name one value of
  one purpose (K3); every other SHAKE256 input uses a domain outside this set or a length no Der input has (K4).

| Domain | Label | Output | Use |
|---|---|---|---|
| QW1/e2addr | le32(account), byte(c), le32(idx), le24(e_0), byte(pcode), byte(vf) | 40 | address secret t, bound to its birth |
| QW1/fbpub | le32(account), byte(c), le32(idx), le32(cand) | 32 | F3 public seed P |
| QW1/fbsk | as fbpub, byte(o), le16(k) | 40 | F3 chain start x[o][k] |
| QW1/fbrnd | as fbpub, byte(o) | 40 | F3 randomiser R_o |

vf is 0x01 (D40, one chain) or 0x02 (D40, two chains). Every Der input is 80 to 82 bytes, one Keccak-f call.

### Address creation

- **Birth binding (RC0).** The address secret depends on the address's birth (e_0, pcode, vf), so a program built by
  anyone else from an address's public parts with another birth matches nothing the wallet computes. The birth space
  is fixed at setup (e_0 in a window of 2^20 epochs, every valid pcode, the variants used: at most 2^25.46 births per
  label). The fallback labels are not birth-bound. (**Subject to revision**: the notes treat two designs of birth
  binding and adopt this one; its proof is a re-count that external review round 13 rated a quantitative GO
  with local edits, round 14 a GO for the quantitative bound, and round 15, with round 14's local edits made, a GO for
  the quantitative Spoof bound; round 15's precision on the common weights is made and checked once internally, not
  externally.)
- **Create once (RC1).** A label receives at most one birth, ever, across all devices and restores; the descriptor is
  stored durably before the address is shown.
- **Tree (W7).** Only the two leaves above. A classical leaf (for example a BIP-342 Schnorr leaf) is not allowed: the
  adversary computes discrete logarithms.
- **Salt policy (W9, W10-F3).** For each label the wallet builds candidates cand = 0, 1, ... in order and keeps the
  earliest whose salt does not repeat one of its own earlier salts; nothing else may influence acceptance (no vanity
  prefixes, no grinding, no choice among finished candidates). Each wallet fixes an address cap at setup.
- **Choices read no hidden value (W10).** When to create an address, e_0, P, the tier, which coins go into which
  records, and when to release are functions of public data, the wallet's schedule and its own random bits, never of a
  still-hidden chain value, key or secret.
- **One coin per address is recommended (W0).** The tier is chosen for the expected value; a larger coin uses the
  fallback.

### Registering and releasing

- **W1, W1'.** A record for epoch e is broadcast while epoch e is open, and computed only once the device's checked
  view has reached epoch e - 1. At most one owner record per (coin, epoch). Never key a record at or below an epoch
  already released. A group record joins only addresses with the same P.
- **W2 (release rule).** The signer releases (alpha, e, j) only if, in the header chain V it has checked, the record is
  at (h_r, ord) with floor(h_r / P) = e and V's tip t satisfies (e + 1) P + M_T - 1 <= t <= (e + 2) P - 2. **Header
  rule:** V starts at a checkpoint the signer trusts, less than one retarget period (2,016 blocks) below h_r, and every
  header meets the target that the consensus retarget rules assign to it; the record's inclusion is shown by a proof checked against V
  (the signer checks the coinbase's inclusion proof, the witness-commitment path, and rejects 64-byte transactions in a
  proof). For a group the tip must satisfy W2 for every member.
- **Timing.** Release, and broadcast the spend, at the earliest tip W2 allows. A later release is still safe but leaves
  fewer heights for inclusion. Liveness needs max(h_b, (e + 1) P + M - 1) + C <= (e + 2) P - 1 on the final chain,
  where M is the largest M_T among the inputs, h_b the final chain's height at broadcast and C the blocks needed for
  inclusion. No wallet can observe h_b;
  a wallet can check max(h_view + W, (e + 1) P + M - 1) + C <= (e + 2) P - 1, which implies it only under the
  unverifiable assumption that at most W blocks it has not seen exist. At the earliest release a margin W fits only if
  W + C <= P - M (rule R5: zero headroom at P = 6, M = 3, C = 3; W = 6 at P = 12, M = 3, C = 3), which is why
  wallets should prefer a longer P. After a reorganisation that disconnects the spend, the wallet re-evaluates the
  attempt on the active branch (rule R3), rebroadcasts the spend while that branch is still inside the window, and
  may register again (W5) once the attempt has expired on that branch.
- **W3, W4, W5.** A ladder bump releases a higher level for the same address, epoch and record. Releasing (alpha, e)
  releases every owner record keyed by that epoch key (the address is the disclosure unit). If the attempt expires
  on the active branch (that branch's next height is above (e + 2) P - 1 and the spend is not in it), the wallet may
  register again for a later eligible epoch while the address has epochs left. Until then it re-evaluates the attempt
  after every disconnect (R3): a mempool eviction alone does not end it.
- **W8 (self-carry, optional).** The record for the next spend of a change output may ride in the annex of the
  transaction that creates it. The intent covers that annex, so the next spend must be fixed in advance (a forward
  dependency), one record per ladder level.

### Fallback use

- **FB1.** The fallback is used only when the hash path cannot serve: no epochs left, an attempt frozen too late to
  retry, a value above the tier cap, an emergency.
- **FB-R.** R_o is a Der value under its own label; it leaves the signer only inside the signature; the owner never
  evaluates the digest domain on a real key's prefix before that key signs (no self-test, test vector or dry run).
- **RC5 (state).** A signer uses one-time key o only if its durable, non-rollback state records o as unused, and records
  o as used before the signature leaves the device. F3's security assumes devices cannot be cloned or rolled back
  (assumption A_dev, which no rule can enforce). **W10-F3:** no F3 choice or its timing depends on an unreleased F3
  value; self-tests must always pass in an honest run.

### Recovery (fail closed)

- **RC2.** One device acts on a root at any time; watch-only devices hold descriptors and public data only.
- **RC3.** A restored root never creates addresses. It rebuilds descriptors by recomputation: for each label below
  the setup cap it rebuilds the accepted candidate and B, and for each birth of the birth space up to the current epoch
  it computes the program; it binds an on-chain P2SD program to (label, birth) if and only if the recomputed program
  equals it and no other scanned pair gives it. Found coins move to addresses of a fresh root. Hints (old exports, an
  indexer) may shorten the scan and need no authentication, since a hint counts only if its recomputed program is on
  chain. The rebuild is deterministic because the wallet program runs W9 in fixed label order and has no
  population-wide cap (the budget cap TB of the proof exists only in its analysis experiment; section Security).
  Restore cost: 1,024 to 1,027 Keccak-f per birth; 47,450 births per label per year of history (every valid pcode, one variant), about 48.7 million Keccak-f, about 6.8 hours for 100 labels over 5 years at 10^6 Keccak-f per second.
- **RC3' (any scan counts as a restore).** A device that evaluates the candidate leaf input of any (label, birth)
  pair of a root other than the pair it is creating (a restore scan, a backup test, a dry run, a test vector computed
  from a real root) never creates an address under that root again; from then on it is a restored wallet for RC3.
  Backup tests use a separate test root. The recovery proof needs this rule: without it, labels created after a scan
  are not covered.
- **RC4.** If a program matches two scanned pairs, or a label binds two programs, the wallet signs nothing for that
  label, through either path, and reports it.
- **RC6.** A restored signer never uses an F3 key of an address that existed before the restore (its state is
  unknown). Such coins move by the hash path while epochs remain; without a stateless recovery leaf (not specified)
  a pre-restore address whose epochs are used up is frozen.
- **RC7.** After a restore at checked tip h_R, the wallet registers a pre-restore address only for epochs
  e >= floor((h_R + W) / P) + 2, under the network premise NV(W) that no pre-restore device saw a tip above h_R + W.
- **RC8 (sweep before mid-life).** The active device spends the coins of every funded address to a fresh address of
  the same root before the address's age (current height minus e_0 P) reaches L P / 2 blocks. It limits what a loss
  can freeze only for the coins that meet this age invariant at the loss (below).

**Recovery window: recovery restores only recent addresses.** By RC6 a restored wallet moves a pre-restore coin only
by the hash path, and by RC7 only in an epoch e >= floor((h_R + W) / P) + 2. An address has epochs e_0 to
e_0 + L - 1, so a coin is recoverable only if the restore's checked tip satisfies
**h_R - e_0 P <= (L - 2) P - 1 - W**. This condition is necessary, not sufficient: liveness after a restore is not
proved. A restore whose checked tip fails this condition leaves no eligible epoch for this restore, and so does a
payment that reaches a pre-restore address after its window. The window is L P blocks from birth (10-minute blocks;
the last useful restore is 2 P + 1 + W blocks earlier):

| Lambda (L) | P = 6 | P = 12 | P = 36 | P = 144 |
|---|---|---|---|---|
| 1 (1,023) | 42.6 days | 85.2 days | 255.8 days | 1,023 days (2.8 years) |
| 4 (255) | 10.6 days | 21.2 days | 63.8 days | 255 days |

So a restore more than about six weeks after the birth of a P = 6 address recovers none of its coins, and at Lambda = 4
the limit is about ten days. With RC8, every funded address **that meets RC8's age invariant at the loss** (younger than
about L P / 2) leaves a restore within L P / 2 - 2 P - 1 - W blocks of the loss an epoch for each of its coins: 21.2
days (Lambda 1, P 6), 5.2 days (Lambda 4, P 6), 509.5 days (Lambda 1, P 144), at W = 0. RC8 does not guarantee the
invariant: a deposit that reaches an old address after its sweep, or a sweep that a reorganisation removes so that the
coin stays at the old address past mid-life, leaves a coin that violates it, and the half-window margin says nothing
about that coin. The spend window remains a necessary age condition only. Wallets for long-term storage should therefore
use P = 144 and Lambda = 1. This is a liveness limit, not a safety issue: a frozen coin is lost to its owner, not
exposed to others. Lifting the limit needs a stateless recovery leaf, which is not specified. (Values from
`bip-sundial/bip_figures.out`.)

## Rationale

**Sealed epochs, hence no global index.** Earlier commit-reveal designs (FawkesCoin, Lifeboat) let the earliest
valid commitment win. That rule needs an index of commitments in consensus state, proofs that nothing earlier exists,
expiry bookkeeping and undo data, and a revealed secret stays dangerous until every competing record has expired. With
epoch keys revealed only after their epoch closes, every valid record of a sealed epoch was made by the owner, so there
is nothing to order: the spend points to its record and nodes read it from recent blocks. There is no new consensus
state beyond the record bytes of the last 288 blocks, which are already on disk.

**One-epoch window (D = 1), the wait bound to the address, tweaked keys, one P per group.** Each of these is needed;
the notes give a counterexample or a check for each. With a window longer than one epoch, two releases at one address
expose the epochs between them while their windows are still open. A wait set per coin at a reused address is unsafe
because coins of one address share keys; the tier is therefore in the leaf. Without the salt and epoch in the key
input, one key query tests every owner's hidden value at once. Groups mixing epoch lengths rarely have a common spend
window.

**Why 288-block retention.** With D = 1, the oldest record a valid spend can point to is 2P - 1 <= 287 blocks below
it, so the explicit cap is redundant for P <= 144. It is stated anyway: it bounds node memory (288 x 262,144 bytes =
72 MiB) and matches the 288 most recent blocks that pruned nodes keep.

**Why the window does not move after a reorganisation.** Two alternatives were considered and rejected. Letting a
spend that was once confirmed inside its window be re-included later puts spends above (e + 2) P - 1, and the security
argument's timing lemma (Lemma T(ii)) needs every allowed height for a record of an earlier epoch to lie at or below
that bound. Giving confirmation depth a consensus status makes one block valid after one history and invalid after
another. The notes' toy ledger exhibits both failures. The rule kept (R1) costs liveness only: a reorganisation that
removes the spend near the end of its window can make it expire (a freeze), which is why R5 recommends slack.

**Why a 40-byte tree.** A spend reveals its tree opening, so an attacker can search for a second opening of any owner
node, multi-target over all of them, at about sqrt(2^b / N_T) quantum queries for b-bit tree hashes and N_T target
nodes. The displayed bound of the quantum proof reaches one at:

| tree width b | N_T = 2^32 | N_T = 2^36 | N_T = 2^44 |
|---|---|---|---|
| 256 (32 bytes, P2MR, variant O) | 2^110.5 | 2^108.5 | 2^104.5 |
| 296 (37 bytes) | 2^130.5 | 2^128.5 | 2^124.5 |
| 320 (40 bytes, D40) | 2^142.5 | 2^140.5 | 2^136.5 |

These are crossovers of an upper bound, not attack costs, but a generic attack of the same shape exists: about 2^110
queries at 2^36 owner nodes for any 32-byte script-committed output. So inside ordinary P2MR, 128 bits is out of reach
whatever the leaf does. 40 bytes is the largest SegWit witness program, and it holds the target up to N_T = 2^61.
Widening only the outer program is not enough: every inner node (leaf hash, branch, fallback commitments) must be 40
bytes wide as well, which is why D40 uses Leaf40 and Branch40 throughout and why a 32-byte SHA256(pk) commitment
(such as an ML-DSA leaf's) is not allowed under D40.

**Why n_v = 40.** With 32-byte chain values the chain-preimage search costs about 2^128 and the displayed quantum bound
reaches one at 2^123.27 (SP), below the target. At 40 bytes the chain preimage is about 2^160.

**One chain or two.** One chain saves 10 vB per input in D40. Two chains add single-release isolation (one release
opens exactly one epoch) but no security in the analysis, since the epochs below a release are sealed anyway.

**S_max = 1,024.** It halves the lifetime of the source design (2,048 steps) to halve worst-case validation work.

**Fallback F3.** Stock ML-DSA key generation passes a 32-byte seed whose guess can be tested against every exposed
public key: for one key the question is undecided under this proposal's criterion, for many keys it is a
multi-target weakness (qualitatively). Deterministic ML-DSA signing also gives a public test of the 32-byte secret K. F3 is hash-only and 40-byte throughout. An earlier unrandomised F3 was broken during
review by a chosen-message collision (claw) search of about 2^106.7 evaluations: the attacker gets one approved message
signed and reuses the signature on a colliding diverting one. The 40-byte randomiser R_o, revealed only in the
signature, removes that attack; signing the full 64-byte intent instead would cost 1,401.00 vB per input instead of
931.00.

**Birth binding.** During review, two attacks showed that restoring from a root alone is dangerous when the address
secret does not depend on the birth: a restored wallet that re-creates an old address with a new birth epoch publishes
a key that an earlier release already exposed, and an attacker can fund a copy of an unfunded address with an earlier
birth epoch, built from its public parts, so that a scanning wallet adopts it and its release opens a later epoch of
the genuine address. Putting the birth into the secret's label makes such copies unrecognisable to the wallet.

## Security

**What is claimed, in words.** For a coin whose owner follows the wallet rules, the final chain never contains a spend
of it with an intent, or a fee level, that the owner did not release, unless one of two things happens: **Fork_P**,
the final chain differs, at a height inside or before the released epoch, from the chain the owner's signer checked at
a release as the public record showed it strictly before that release (on executions where the ledger premise LP0
holds, this is the event **Fork**, the final chain differing from the checked chain; under two further ledger premises
Fork is a reorganisation removing at least M_T + 1 headers the signer had checked, or an eclipse of the signer); or
**a hash event**, whose probability is bounded below. Censorship of any length and a host that withholds the released
spend do not by themselves make a theft: BAD and not Fork_P still has probability at most B(Q), and the Fork form of
that statement holds only jointly with the ledger premise LP0 (below). They freeze the attempt until the window ends,
and so does a reorganisation that removes only the spend (rules R1 to R5). Formally the theorems are proved in draft
in two steps (since external review round 14). First, with **no ledger premise**, they bound **Pr[BAD and not Fork_P]
<= B(Q)**, where **Fork_P** is an internal fork event that compares the final chain with a view of the chain read only
from the public record as it stood strictly before each release (the release-frozen selection, below). Second, on
executions where the ledger premise **LP0** holds (premise **TD, or TV with local CB**, at every height of every
release, read strictly before the release; below), Fork_P is the event Fork, so **Pr[BAD and not Fork and LP0] <=
Pr[BAD and not Fork_P] <= B(Q)**. The premise set **LP** adds AV to LP0, so the same bound holds with LP in place of
LP0. Every "cannot steal" and "not a theft" in this document means this joint statement: it excludes Fork, and it
holds together with LP0, a premise about when block bodies and validity verdicts are published, which a withholding or
delaying adversary can act on. Every "freeze" rests on the liveness argument, whose deterministic part uses no such
premise. The theorems do not bound Fork or the failure of LP0.

**What the theorems do not give: the conditional form.** They do not bound Pr[BAD | not Fork] by B(Q) / Pr[not Fork].
Splitting not Fork on LP0 gives Pr[BAD and not Fork] <= Pr[BAD and not Fork and LP0] + Pr[not Fork and not LP0]
<= B(Q) + Pr[not Fork and not LP0], so, whenever Pr[not Fork] > 0,

```
Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]
```

The added term does not vanish when the chains agree: even perfect agreement of the final chain with the signer's
checked chain (not Fork) can coexist with a late verdict, a validity verdict given only after the release. That is a
failure of LP0, on which Fork_P is not excluded. Nothing in the notes bounds Pr[not Fork and not LP0], so the
conditional form needs a bound on Fork and a bound on that term. The one exception is a ledger model in which not Fork
**and** LP0 hold on every execution; then Pr[BAD] = Pr[BAD and not Fork and LP0] <= B(Q). If not Fork alone holds on
every execution, Pr[BAD] <= B(Q) + Pr[not LP0]. An adversary that makes Fork likely can make the conditional
probability large while the joint one stays small: at Pr[not Fork] = 2^-100 the bound is only
2^100 (B(Q) + Pr[not Fork and not LP0]). (The notes' revisions 12 to 15 divided the theorems' bound alone by
Pr[not Fork], which drops that term; external review round 15 asked for the correction, which revision 16 makes. The
notes' script `proof_e2_r16.py` shows, on a toy ledger, pairs with not Fork, not LP0 and Fork_P, and an exact finite
example in which the division of B(Q) alone is false and the corrected bound holds.)

**What "not released" means for the fallback leaf.** A spend through the fallback leaf counts as unauthorised (part
of BAD) when, at the time it is first accepted by a validator during the run (in a mempool or in a block), the owner
has not released a signature over its intent with a key of that leaf; signatures released after that acceptance do
not authorise it. This is **intent authorization at acceptance**. A violation in the final chain **through the
committed fallback leaf** is **contained in** the notes' game Forge^acc, strictly: Forge^acc also counts acceptances
only in a mempool or only in a block later disconnected (an earlier version of the notes called the two equal; the
inclusion holds on all 37,448 event sequences of the notes' toy, 10,268 of which are in Forge^acc only), so the bound on
Forge^acc bounds that violation from above. The other case of the same bad event, a spend through a tree other than
the owner's, opens no leaf of the owner's tree and is not in Forge^acc: it is charged to the tree-opening events of the
proofs (an earlier version of the notes wrote the inclusion for both cases; external review round 14 restricted it,
and no term changes). It is a statement about intents, not about signature bytes: Theorem F proves freshness of an intent, not that an
already signed intent has no second valid signature. BAD does not need the stronger property, because the intent
covers the whole transaction except the witnesses, so a second signature over a signed intent moves the coin exactly
as the owner signed it.

**Ledger premises (how Fork relates to Bitcoin).** An unconditional bound Pr[BAD] <= eps + Pr[Fork or not LP0], with
eps the theorems' bound and LP0 the body-selection part of LP (both below), would need that probability bounded by the probabilities of named ledger failures, and
for that union bound the excluded event must be **contained in** those failures (the direction matters; an earlier
version of the notes stated the reverse, which is false). The notes prove in draft that **Fork is contained in CPF or
not AV or not CB**: CPF is a header common-prefix failure at depth M_T + 1 at some release, each at its own address's
tier (an eclipse of the signer is such a failure); AV is pre-release availability of valid block bodies; CB is content
binding of Bitcoin's block commitments. A uniform common prefix CP(min M_T) suffices in place of the per-tier premises
and can be strictly stronger, so its failure probability can be larger.

**The selected body and the release-frozen selection (premises TD, or TV with CB).** Fork is defined with
**body\*(h)**, the first valid block body published **strictly before** the release under each header the signer
checked; every other "published before" in this document and in the notes reads strictly as well. Validity is a
function of the hash oracle. In the games the proofs run, honest validators receive detached, masked or simulated
answers, so a premise about the real ledger does not identify body\*(h) with anything the public record shows inside
those games. External review round 14 asked for the repair the notes now make (proved in draft):

- **Release-frozen selection.** For a release rho at time tau_rho, at each height of the signer's checked header view,
  taken upward from its checkpoint, the procedure P_rho takes the blocks with that header published strictly before
  tau_rho, in publication order with a fixed tie rule. It selects a placeholder (no body) if it already holds one lower
  down; otherwise the earliest candidate with an honest validator's positive verdict, given strictly before tau_rho, on
  the prefix it has established below; otherwise a placeholder. It reads the signer's header view at tau_rho and the
  publications and verdicts strictly before tau_rho, and nothing later, whichever key opening uses it. An earlier
  version read the record "before the opening" of the key that uses it. On the notes' toy ledger that lets a
  placeholder at an early release acquire a body published after the release before a second field of the same record
  input opens: the late reading differs from body\* on 17,504 runs where premise TD holds, and on 22,080 run and
  final-chain pairs a block created after the release agrees with it, which breaks the step of the proof that needs
  such a block to count as a fork. The frozen selection has no such failure.
- **Fork_P and the frozen targets.** Fork_P holds when the final chain differs from the P_rho view of some release at a
  height inside or before the released epoch: another header, the same header with another body, or a placeholder.
  The record targets of the proofs are the commitments at ordinals below 6,553 in the selected bodies, stored at each
  release and cut to 6,553 per height on every transcript, so each member field has at most N_e = 943,632 targets (at
  most P <= 144 heights of 6,553 ordinals) per owner identity on every transcript, whatever the verdicts said. The
  total of 64 N_e = 60,392,448 per record input also uses one owner identity per field, which holds on the good events
  of the proofs (Good and Good' in the quantum proofs, outside the collision event B_coll in the classical one); on a
  B_coll branch a field can equal the keys of the m = 2 addresses that share its salt, and the count is 64 m N_e =
  120,784,896 (stated after external review round 15; `bip-sundial/bip_figures.out`). Both Fork_P and the targets are functions of
  the public record and the signer's views, in every game. The extraction is re-run for Fork_P with no ledger premise;
  no term and no figure changes.
- **Lemma FP.** Let **LP0** be the event that at every release and every checked height (taken upward) the TD
  condition holds, or TV and local CB hold, all read strictly before the release; and let **LP** be LP0 together with
  AV (external review round 14 calls this premise set L; the notes rename it because L is the number of epochs per
  address). On every real execution in LP0 the frozen selection equals body\*(h) at every height of every release, so
  Fork_P = Fork. Off LP0 the two events differ in both directions (toy: 62,752 run and final-chain pairs with Fork_P and
  not Fork, 2,208 with Fork and not Fork_P; none on the 67,960 runs in LP0). The strict reading is needed: if body\* is
  read "at or before the release", it differs from the frozen selection on 32,608 runs in LP0 of the same toy and Lemma
  FP fails. Lemma FP uses LP0 only; AV is part of LP but is not used. External review round 15 confirmed the freeze,
  the extraction for Fork_P, the truncation and Lemma FP.

The two premises, either of which may hold at each height:

- **TD (transcript determination).** Candidates under a header are ordered by publication, with a fixed tie rule.
  Strictly before each release, the public record holds an honest validator's positive verdict on the selected body
  and negative verdicts on every earlier published candidate under that header, all on the prefix already established
  below that height; a placeholder (no valid body) is established by negative verdicts on every candidate, by the
  absence of any candidate, or by a placeholder lower down. This is an **assumption**, the repair external review
  round 13 proposed.
- **TV with CB.** TV (an honest validator's positive verdict on some body with that header is public before the
  release) at every relevant height, together with content binding on the true prefix (at most one candidate published
  before the release is valid there). The frozen selection returns body\*(h) under TD, under TV with CB, and under a
  height-by-height mixture of the two (proved in draft; on the notes' revision-14 toy ledger, with one release and
  45,657 runs, the selection procedure is right on all 9,991 TD
  runs, all 2,800 runs with TV and CB and all 11,866 mixed runs, and under TV alone every one of its 1,992 wrong answers
  is a CB failure). TD fails on 1,128 runs where TV and CB hold (an earlier invalid candidate whose rejection is still
  pending, which an adversary can cause cheaply), so this second premise is the weaker one where CB is granted. TD is
  kept for models without CB.

TV alone is not enough (external review round 13): body A is published first and body B second under one header on
one prefix; before the release B has a public positive verdict and A's verdict is pending. TV holds, but body\*(h) is
A if A is valid and B otherwise, and the record does not say which; in a toy target search, k earlier candidates with
pending verdicts let the adversary reach k + 1 times the bound the proof uses.

**The charge, and what stays open.** Fork_P lies in Fork or not LP0 (on LP0 the two are equal), so
**Pr[BAD] <= B(Q) + Pr[Fork or not LP0]**. With Fork inside CPF or not AV or not CB, and not LP0 inside not TD and
inside not TV or not CB, the excluded event lies in CPF or not AV or not CB or not TD, and in CPF or not AV or not CB or
not TV, read as unions of events (as external review round 14 notes, the second form is an inclusion between unions; it
does not order sums of individual probabilities). The oracle is never conditioned on a ledger premise: the premises
enter only through the execution-by-execution equality of Lemma FP. The stopped-experiment proof that an earlier
version of this draft left open is therefore no longer needed for the charge; external review round 15 confirmed both
the charge and that point. **None of the ledger events is bounded**: the union Pr[Fork or not LP0] is unpriced, a
separate obligation, open, and it is also the term that the conditional form above needs. The toys show where the
arguments hold, not that any ledger satisfies TD, TV or CB. Toy figures from the notes' scripts `proof_e2_r14.py`,
`proof_e2_r15.py`, `proof_e2_r15b.py` and `proof_e2_r16.py`.

**Bitcoin content binding.** CB rests on Bitcoin's own SHA256d block commitments, outside this proposal; the BIP-141
witness commitment is a 32-byte double SHA-256. The notes' generic bound for a second preimage of one of N target
Merkle nodes, 8 (Q + 1)^2 N 2^-256, reaches one at about Q = 2^118.5 (N = 2^16), but it meets the per-query criterion
B(Q) <= Q 2^-128 only up to about **Q = 2^109** (2^101 at N = 2^24) and fails for every larger Q up to 2^128. In
integers, the last certified Q of the binding term alone is **2^109 - 3** (2^101 - 3 at N = 2^24). Added to the
composed hash bound, the sum meets Q 2^-128 only up to an integer about **2^66.03 (budget I) and 2^74.03 (budget II)
below 2^109** (`bip-sundial/bip_figures.out`). These are crossovers of a **fixed-target estimate**, not attacks: the generic
bound counts second preimages of N fixed target nodes, and it does not price CB itself. Pricing CB for
**adversarially chosen headers and valid bodies** (the adversary may choose the header under which it later needs a
second body, and that body must be valid) needs a **reduction** from a second valid body under a header to a property
of the hash path, through the BIP-141 witness commitment (a 32-byte double SHA-256 of the witness Merkle root and the
witness reserved value) and the structure of valid transactions; no such reduction is written (external review round
15; open). A second preimage of one Merkle node does not by itself give a different valid block body (the replaced
subtree would also have to parse as valid transactions); the notes state that missing step and no longer contain a
sentence implying the contrary (removed after external review round 14). Closing this needs either that valid-body
binding reduction or an explicit quantitative Bitcoin binding assumption stated beside CB as a premise of any
end-to-end claim. Such an assumption's allowance must fit in the **same Q 2^-128 budget** as the hash bound and
every other end-to-end term: the composed hash bound uses at most the fraction 2^-23.972236621 (I) and 2^-8.999999997
(II) of that budget, so an allowance of Q 2^-129 fits at both budgets (`bip-sundial/bip_figures.out`). **Not certified.**

**Status: proof draft, under review.** The notes' public status line (external review round 15's wording), with their
working name E2 replaced by Sundial: "Sundial's draft hash-security proofs meet the stated 128-bit per-query criterion
under explicit model assumptions. End-to-end Bitcoin security remains unproved, and the drafts await independent human
review." The bounds are on BAD and not Fork_P, and on BAD and not Fork jointly with the ledger premise LP0 (above); they
are not bounds on Pr[BAD | not Fork] (the conditional form, above). The explicit assumptions include the ledger
premises, the wallet and device assumptions and the ideal-oracle model (Premises, below). The fallback is stateful and
assumes signing devices cannot be cloned or rolled back. Recovery restores spending only for recent addresses, and only
for coins that met the age condition at the loss (Wallet requirements, Recovery window). External review round 15
found no further blocking mathematical step in the hash bounds under their stated premises; the items it listed were
expository, and the notes' current revisions make them. No human cryptographer or Bitcoin Core developer has reviewed
the proofs or this draft, and nothing is implemented in a node.

| Claim | Status in the notes | External review round 15 |
|---|---|---|
| Main theorem: classical Theorem 1 and quantum Theorems 1-Q and 1-Q' (delayed path, D40, n_v = 40) | proved in draft in the form **Pr[BAD and not Fork and LP0] <= Pr[BAD and not Fork_P] <= B(Q)**, with the release-frozen selection, Fork_P and the frozen targets in every game, and Lemma FP (the first inequality); the second inequality needs no ledger premise; the conditional form is **Pr[BAD \| not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]**, not B(Q) / Pr[not Fork] (corrected after round 15); the per-address form leads with not Fork_P at that address; checked internally twice (revision 15: no break; revision 16: the round-15 items made correctly, every figure reproduced, four wording fixes made in place) | **GO** under its model for the internal not Fork_P bound and the semantic joint bound with LP0; the residual conditional-probability claims to be corrected before public circulation (done in draft); Lemma FP, the freeze, the extraction and the truncation to 6,553 per height confirmed; Pr[BAD] <= B(Q) + Pr[Fork or not LP0] with no stopped-experiment proof |
| Liveness, Theorem 2 | proved in draft, under an unverifiable network assumption: the deterministic inclusion under its hypotheses L1 to L5b, with no probability; and the authorization conclusion as one joint bound, Pr[an unauthorised consumption at a member address, and L4, and LP0] <= eps_cl + Adv_fb, with L4 inside the event; checked once internally | the authorization conclusion sound as a joint bound with LP0 and its hypotheses, L4 included; the deterministic inclusion under L1 to L5b stands separately |
| Fallback, Theorem F | proved in draft (Q a deterministic cap before the stop plus at most 1,237 terminal calls, Signed(leaf, t) monotone, the first fresh acceptance a classical stopping time); only the committed-fallback-leaf case of the fallback bad event lies in Forge^acc | **GO** under its ideal-oracle, population and one-time-state premises, for both freshness games (2^-59.456893394 at Q = 2^128) |
| Recovery, provenance (Theorem RC (i)): off the event Spoof, a restore binds only the descriptors originally issued | proved in draft; uses no ledger premise | **GO** for RC provenance |
| Recovery, quantitative (Spoof bound, Theorem RC (ii), and the recovery part of Lemma BB) | proved in draft with round 14's local edits (common Good'-conditioned weights, Rep_K called an upper bound, the salt coupling used directly, outward rounding of the per-root figure) and round 15's precision (the actual table size j = j(sigma) in both normalization factors, the population bound J only in the birthday estimate); Lemma BB and the composed bound in the Fork_P form; checked internally (every digit reproduced) | **GO** for the quantitative Spoof bound; every endpoint figure reproduced; discovery and post-loss spending liveness are separate questions (open) |
| End to end, 128 bits | open | **NO-GO** for an unconditional claim: the hash components meet the per-query criterion; the ledger, content-binding and device obligations are unpriced |

The quantitative recovery proof works as follows. Two candidate programs of one label are equal with probability
2/N - 1/N^2 (N = 2^320), not 1/N, so the proof does not assume independence and instead charges the exceptional
events it uses (an owner-side collision, a repeated salt, an owner tree collision). The restore scan's tree values are
handled by **Lemma DP**: for each label the setup pre-samples a pool of N_beta leaf slots, one of them distinguished;
before issuance the adversary's view is invariant under permutations of the slots; at issuance the distinguished slot
goes to the chosen birth and the others by a uniform bijection, so the search domain and its targets are fixed at
setup. After an issuance a branch input stays masked while any unheld slot, of this label or another, has that
sorted input. Budget II rests on Lemma DP: without it, charging every potential leaf and root as a tree target gives
max log2(B(Q)/Q) = -122.54 at budget II, which does not meet the criterion (-130.54 at budget I, which does).

External review round 12 found one step wrong and specified its correction; round 13 found the corrected argument
right and asked for local edits; round 14 gave GO for the quantitative bound and asked for further local edits, which
the notes make; round 15 gave GO for the quantitative Spoof bound with them and asked for one precision in the
common weights, also made (proved in draft). After an issuance, an unheld slot can repeat the issued one; the issued branch
input then stays masked, and an oracle answer there other than the issued program reveals the repeat. The adaptive
hybrid is therefore projected on **Gamma = Good' and not B_salt and not B_treeown+** (no owner-side collision, no
repeated salt, no owner tree collision) for every query mass, the classical hidden-call event included. The masses and
the Spoof term are computed in an unhalted **reference run** over the issued descriptors with two independent branch
tables, coupled to the real run so that the two agree on Gamma up to the first Spoof, and in which an unheld slot never
determines an answer or a scan output. Each query domain D gets one **common weight**, its probability in the
reference run given Good' (the weights sum to one). Let j = j(sigma) be the actual number of entries of the slot
table for the setup sigma (j <= J, the population bound). For a non-branch domain the per-point bound c_D / (N - j + 1)
given Good' and sigma, times Pr[Good' | sigma] <= (N - j + 1) / N with the same j, gives at most c_D / N, and for the
branch domain c_D / N given Good' directly, so the per-query mass is at most max_D c_D / 2^n = N_A / 2^n. J enters
only the birthday estimate Pr[not Good'] < J^2 2^-(n+1). (An earlier text used J in both normalization factors;
external review round 15 asked for the actual j, since with j < J the bound (N - J + 1) / N on Pr[Good' | sigma] need
not hold, and the notes' script `proof_e2_r16.py` shows such a case on an exact small table. No figure moves. An
earlier text also allowed weights not conditioned on Good'; external review round 14 found that replacement
unjustified for adaptive queries, and it is deleted.) The tree exception is charged once outside the hybrid, which keeps the printed expression a conservative
upper bound.

The budget premise **TB** is a cap on the analysis experiment only (N_T' = 16 N_A: at most 14 N_A candidate subtree
evaluations in total plus two reserved values per label). Real wallets do not apply it, so the proof charges the event
that it fires. With K = 14 N_A, the setup is stopped at its completion or at the K-th candidate evaluation (the
**prefix**); whether evaluation K + 1 is needed is decided by the prefix. A repeated public candidate seed in the
prefix, Rep_K, has probability at most C(K, 2) 2^-256 = 2^-185.385290156 <= **2^-185.3852** (I) and 2^-169.385290156 <=
**2^-169.3852** (II), rounded outward, within the allowance delta_R = 2^-185 and 2^-169 even with eps_TB added (an
earlier version of this draft printed 2^-185.3853 and 2^-169.3853, nearest roundings that lie just below the value).
Rep_K is an **upper bound** on the analysis experiment's failure of the distinct-input premise, which also needs equal
fallback roots. Off Rep_K the capped and the fresh-salt setups agree, so the salt event is bounded through that
coupling directly, Pr[B_salt and not Rep_K] <= Pr_fresh[B_salt]; conditioning on no repeat is not a valid step, since
the stopping length depends on the salts (on a notes' toy, 0.458333 given no repeat against 0.375000 fresh). Conditional
discard bounds (p/2 in the first N_A / 2 evaluations, p after, p = N_A 2^-128 (1 + 2^-63)) then give
**eps_TB <= 2^(-1243.252 N_A)** at budget I and **2^(-1139.252 N_A)** at budget II, an exact closed form for every
even N_A (the exponent per N_A is -1243.252979590 and -1139.252979590, evaluated at x = 13; the optimal point
x* = 13.435213074 gains 0.000732 bit per N_A, and no printed figure uses it). An earlier version of this draft printed
2^(-1242.803 N_A) and 2^(-1138.803 N_A); those did not follow from the union bound then used, whose exponent is
-1242.802747427 per N_A (round 13). The new bound implies them; the derivation given then did not.
The comparison scan's cap N_X on the programs a run reads is a rule of every run, a restriction on the adversary and
the ledger that holds whatever the oracle answers. With eps_TB added, every printed recovery digit is unchanged,
log2(B(Q)/Q) stays convex in log2 Q for every row, and the criterion is met at both budgets (`bip-sundial/bip_figures.out`).

**Classical bound (Theorem 1, proved in draft).** Pr[BAD and not Fork and LP0] <= Pr[BAD and not Fork_P] <= eps_cl +
Adv_fb, the second inequality with no ledger premise. With q_X non-owner oracle calls of each kind, n = 320 bits per
hidden value and b = 320 bits of tree width:

```
eps_cl = m (q_s + 2 q_F + q_k + 64 q_c) 2^-n + 64 q_c N_e 2^-320 + q_T N_T' 2^-b + N_T'^2 2^-(b+1)
         + (q_I + N_I)^2 2^-513 + N_A^3 2^-257 + (N_A K)^2 2^-(n+1)
```

with m = 2, K = 2L + Lambda L + 3 <= 3,072, N_e <= 943,632, N_A, N_T', N_I the honest population's addresses,
tree-hash evaluations and intents, plus the forgery advantage of the fallback leaf. eps_cl is stated for address
secrets bound to their label only. For the adopted birth binding (RC0) with a restore scan, the quantum composed bound
below also bounds classical adversaries (proved in draft); a conservative classical re-count gives 2^-133.54
(budget I) and 2^-125.54 (budget II) at 2^128 calls, which meets the criterion (a sketch, not written out); a
classical form of Lemma DP is open.

**Quantum bound (Theorems 1-Q and 1-Q', proved in draft).** Pr[BAD and not Fork and LP0] <= Pr[BAD and not Fork_P] <=
B(Q), the second inequality with no ledger premise. The per-query criterion is B(Q) <= Q 2^-128 for every 1 <= Q <= 2^128, where Q counts every oracle call by anyone other than the owner. Budget
I: 2^32 addresses, 2^36 tree-hash evaluations, 2^40 intents, 2^32 wallets; budget II: 2^40, 2^44, 2^44, 2^40.

| Deployment (n_v = 40) | Bound reaches one at | Bound at Q = 2^128 | Criterion |
|---|---|---|---|
| D40, addresses fixed in advance | 2^140.4993 (I), 2^136.5000 (II) | 2^-24.9986, 2^-17.0000 | met for the theorem's terms |
| D40, adaptive creation, two chains | 2^140.4980, 2^136.4999 | 2^-24.9959, 2^-16.9998 | met for the theorem's terms |
| D40, adaptive creation, one chain | 2^140.2646, 2^136.2652 | 2^-24.529242, 2^-16.530315 | met for the theorem's terms |
| the same with birth binding (RC0, restores included; Lemma BB with Lemma DP) | 2^140.2638, 2^136.2652 | 2^-24.527598, 2^-16.530308 | met; **subject to revision** (round 15: GO for the quantitative Spoof bound with round 14's local edits, figures reproduced; round 15's precision on the common weights made in draft, checked once internally, not externally) |
| composed with 320-bit roots, the F3 bound and the recovery event Spoof | 2^139.9861, 2^135.9872 | 2^-23.972237, 2^-15.974472 | met; **subject to revision** (same; eps_TB included) |
| variant O (256-bit tree), any n_v | 2^108.50 (I), 2^104.50 (II) | | not met |
| D40 with n_v = 32, one chain | 2^111.00 (I), 2^107.00 (II) | | not met |
| 256-bit wallet seeds instead of 320-bit roots | | 2^35 (I), 2^43 (II) | not met |

"Met" does not mean negligible at 2^128 calls: the bound there is about 2^-16 to 2^-25. The crossovers are where an
upper bound reaches one, not attack costs. At Q = 1 the D40 rows are ≈ 2^-161 (I) and ≈ 2^-137 (II) (for the composed
bound exactly 2^-160.999999178 and 2^-136.999999997), and the largest log2(B(Q)/Q) of the composed bound is -151.972
(I) and ≈ -137.0 (II). The fallback alone: Pr[forge] <= B_F(Q + 1,237), 2^-59.456893 at Q = 2^128 at both budgets,
2^-185 (I) and 2^-169 (II) at Q = 1, for both freshness games: an intent never signed with the committed leaf during
the run, and an intent not signed when the spend is first accepted, which is the reading BAD uses (above). Here Q is a
deterministic cap on the adversary's calls before the stop, and the 1,237 terminal calls are added to it. A restored
wallet binds a wrong descriptor only on the event Spoof, of probability about 2^-161 (I) and 2^-137 (II) at Q = 1 and
≈ 2^-30 (I) and ≈ 2^-22 (II) at Q = 2^128 (an earlier figure of 2^-222.5 and 2^-214.5 at Q = 1 is withdrawn as an
unconditional bound). The figures of the last D40 rows and of this paragraph, the charge eps_TB, the prefix bound, the
recovery rows with eps_TB, the content-binding limits and the record-target counts are recomputed by `bip-sundial/bip_figures.py`
from the notes' bound functions (output `bip-sundial/bip_figures.out`, byte-identical on a second `python3 -I -B` run); the
classical re-count and the -122.54 / -130.54 values come from the notes' scripts `proof_e2_r12b.py` and
`proof_e2_e2e6.py`, the notes' own checks of the eps_TB rows from `proof_e2_r13b.py` and `proof_e2_e2e8.py`, the toys
for premises TD and TV with CB from `proof_e2_r14.py`, the toys for the release-frozen selection, Fork_P and Lemma FP
from `proof_e2_r15.py` and `proof_e2_r15b.py`, and the final figures (composed max log2(B(Q)/Q) = -151.972236621 at
budget I, -136.999999997 at budget II, -143.974472112 for budget II at Q = 2^128; the recovery weighting and
salt-coupling toys) from `proof_e2_r14b.py` and `proof_e2_e2e9.py`. The conditional-form toys, the target counts and
the common-weight toy of the current revisions come from `proof_e2_r16.py`, and the twelfth internal check recomputed
the headline figures independently with `proof_e2_check12.py` (composed bound, max log2(B(Q)/Q), B_F, the eps_TB
exponents, N_e and 64 N_e, the record terms 2^-166.15 and 2^-35.15, and the content-binding limits; every figure
equals the printed one). Each of these scripts was rerun twice with `python3 -I -B` against the current notes and
printed the same bytes both times. `proof_e2_r12b.py`, `proof_e2_e2e6.py`, `proof_e2_r13b.py`, `proof_e2_r15b.py` and
`proof_e2_check12.py` print exactly their saved outputs; `proof_e2_e2e8.py`, `proof_e2_r14.py`, `proof_e2_r14b.py`,
`proof_e2_r15.py`, `proof_e2_e2e9.py` and `proof_e2_r16.py` differ from theirs only in checks that look for the
wording or the status line of an earlier revision of the notes, since replaced, or that count the notes' tokens and
history matches, and no line with a computed figure differs.

**Premises.** SHAKE256 behaves as a random oracle (classical and quantum); Fork is excluded and not bounded; the wallet
follows W0 to W10 with W1' and W10-F3; each derivation label is used for one address and one creation descriptor
(premise DESC, discharged for restores by birth binding and a recovery theorem, both in draft); candidate fallback-leaf
inputs are distinct (premise R, discharged in draft for seed-derived wallets); population budgets I or II, with the
budget cap TB on the analysis experiment (N_T' = 16 N_A: at most 14 N_A candidate subtree evaluations in total plus a
distinguished leaf and root for every potential label, issued or not), whose firing is charged as eps_TB; the cap N_X on
the programs each run reads, a rule of every run; A_ent for the root (320 bits of conditional min-entropy); A_dev for F3
and recovery (one active signer per root, no clone or rollback of signing state, a one-time key recorded as used before
its signature leaves the device, as NIST SP 800-208 requires); rules RC0 to RC8 with RC3' for recovery; NV(W) for
recovery; for the Fork form of the theorems, the ledger premise **LP0** (premise TD, or TV with local CB, at every
height of every release, read strictly before the release; LP adds AV), under which the release-frozen selection
equals body\* and Fork_P is Fork; it is not assumed on every execution but enters jointly, and Pr[Fork or not LP0] is
not bounded; the ledger premises AV and CB (pre-release availability of valid block bodies, and content binding of
Bitcoin's own block commitments) for reading Fork as a reorganisation or an eclipse, and with them CPF for any
unconditional statement (above), CB itself being an assumption (the fixed-target estimate certifies the binding term
alone only up to about 2^109 calls, and a valid-body binding reduction is open); for liveness only, the network
assumption that at most W unseen blocks exist at broadcast.

**Known attacks, as estimates.** Preimage of a released chain value at the next position: about 2^160 quantum
queries. Record search with 64 N_e targets per query: about 2^147.1. Tree node with N_T = 2^36 owner nodes: about 2^142
(b = 320), 2^110 (b = 256). Intent collision with payee-chosen templates: about 2^170.7. 256-bit wallet seeds, 2^32
wallets: about 2^112.

**Fork is the residual risk, and it is economic.** The tiers make the reorganisation depth needed for a theft grow
with value; they do not make it negligible. For comparison only (Nakamoto's Poisson estimate at depth M_T + 1, which
ignores delay and selfish mining), an attacker with 10 % of the hash rate succeeds with probability about 2^-8.2 at
M_T = 3 and 2^-40.5 at M_T = 20; with 25 %, 2^-3.0 and 2^-13.8. Reorganisation theft is inherent to any signature-free
reveal. An eclipse of the signer with headers of real difficulty is also inside Fork; its price is not computed.

**What is open, in priority order** (following external review round 15's priorities, the same order as round 14's).
(1) **Price Pr[Fork or not LP0]**: the release-frozen terminal event is written through the games, and round 15
confirmed that no stopped-experiment proof is needed, so what is owed is a bound on that union over the population and
the horizon: per-tier common-prefix failure at depth M_T + 1 at every release, signer eclipse despite W2's header rule,
and timely bodies and verdicts over all releases (AV, TD, or TV with CB). The same term is what the conditional form
needs. The model supplies no numerical guarantee for any of them, and a confirmation estimate for a single release
cannot discharge them. (2) **Bitcoin content binding within the remaining budget**: a valid-body binding reduction
(through the BIP-141 witness commitment and the structure of valid transactions) or a quantitative binding assumption.
The generic fixed-target bound reaches one near 2^118.5 calls; its last certified integer is 2^109 - 3 for the binding
term alone, and about 2^66.03 (I) / 2^74.03 (II) below 2^109 once the composed hash bound is added. The binding,
ledger, device and hash terms must fit in the same Q 2^-128 for every Q. These two keep end to end at NO-GO.
(3) **Wallet premises and recovery scope**: 320 bits of conditional root entropy on real devices given the adversary's
side information, one active signer per root, persistent one-time signing state with an irrevocable state update
before a signature is released (the RFC 8554 style requirement), no cloning or rollback, NV(W); discovery and spending
liveness after a loss are open; the spend window is a necessary age condition only, and RC8's half window holds only
for coins that meet its age invariant at the loss (late deposits and reorganised sweeps can violate it); RC3' as an
implemented rule; a stateless recovery leaf. (4) **Implementation and review**: specify and test D40 and the 0xC8
verifier, with consensus test vectors written independently of this draft's reference code at both window edges;
check wallet and consensus code against the model; state the SHAKE256 / QROM instantiation assumption; independent
human cryptographic and consensus review. The ideal-oracle result is not a deployment guarantee and must stay distinct
from one. Also open, not ranked by round 15: an external check of the notes' latest revisions (the corrected
conditional form, the per-address form, Theorem 2's joint bound, the narrowed QROM sentence, the target count with one
owner identity per field, the common weights with j = j(sigma), the qualified repeated-restore statement and the
fixed-target label for content binding; checked once internally, no break, every figure reproduced); a classical form
of Lemma DP (it would only tighten the classical row).

## Costs and node resources

Per input: 41 vB outside the witness plus witness / 4. A one-input, two-output payment adds 10.5 vB of overhead and
two outputs of 43 vB (32-byte program) or 51 vB (40-byte program). Registration per record: 10 vB for the commitment
at witness weight plus 1/100 of a 407 vB sponsor carrier, 14.07 vB at batch 100 (30.35 at batch 20; 417 for a record
carried alone). The carrier figures are an estimate, not a measurement. The ladder adds 1.5 vB per transaction.

| Construction (n_v = 40, no ladder, batch 100) | witness bytes | spend input vB | + registration | 1-in/2-out vB | vs P2TR 154 |
|---|---|---|---|---|---|
| P2TR key path | 66 | 57.50 | 57.50 | 154.00 | - |
| variant O, two chains | 206 | 92.50 | 106.57 | 203.07 | +31.9 % |
| variant O, one chain | 126 | 72.50 | 86.57 | 183.07 | +18.9 % |
| D40, two chains | 133 | 74.25 | 88.32 | 200.82 | +30.4 % |
| **D40, one chain** | **93** | **64.25** | **78.32** | **190.82** | **+23.9 %** |
| F3 fallback (D40) | 3,560 | 931.00 | none | 1,043.50 | |

These rows compare weights for 1 input, 2 outputs, batch-100 registration, no ladder, and the hash path without
retries or fallback; equal weight does not mean equal fee percentage, and a weight figure is not a security level.
The D40 one-chain total is 191.07 vB (+24.1 %) once the spend transaction is rounded to whole vB.

**Node resources, measured on one machine** (C benchmark in the notes, SHAKE256 with one Keccak-f per step; the
machine, compiler and flags are not recorded with the result):

| Measurement | Result |
|---|---|
| one chain step (66-byte input, 40-byte output) | 159.5 ns |
| worst-case block: 13,468 hash-path inputs x 1,024 steps | 2.169 s on 1 thread; 0.575 s on 4; 0.376 s on 8; 0.317 s on 11 |
| worst case per input (1,024 steps) | about 160 to 165 µs (derived from the two lines above) |
| record window: 288 blocks x 262,144 bytes | 72.0 MiB |
| record lookup through an absolute pointer | 7.3 ns |
| replacing the oldest block of the window | 3.1 µs |

The worst-case block assumes every input is a two-chain D40 hash-path input at the full 1,024 steps. Consensus
validation would read recent block data, which Bitcoin Core does not do today; nodes started from a UTXO snapshot
would need the 288 blocks below it. A record cap of 262,144 bytes per block is about 6.5 % of the block weight limit at
witness weight (derived here, not in the notes).

## Backwards compatibility and deployment

- **Format D40** uses an unassigned witness version, so unupgraded nodes see P2SD outputs as anyone-can-spend (BIP-141)
  and the rules only restrict: a soft fork. Senders that follow BIP-350 can already pay bech32m addresses of unknown
  witness versions with 40-byte programs. The activation mechanism is not specified here.
- **Variant O** is a leaf-version rule on top of BIP-360, valid only if BIP-360 keeps the unknown-leaf-version rule.
- **Records** use the annex, which is non-standard for relay today; a relay policy and an annex TLV convention are
  needed. The annex TLV type 0x51 is a placeholder.
- **Mempool and reorganisations.** A hash-path spend is valid only in its window, judged at the inclusion height on
  each branch (R1, R2). Nodes already do not relay transactions that are not yet valid; they would also need to
  recheck spends returned from disconnected blocks and evict those whose window has passed or whose record or
  funding output is no longer on the active branch (R3). An eviction concerns the active branch only: a later
  reorganisation can make the spend eligible again, and wallets re-evaluate it after every disconnect. A consequence
  that reviewers will weigh: a confirmed spend whose block is
  disconnected can expire if the new branch passes the end of its window without re-including it, and its
  descendants become invalid with it. Bitcoin has so far avoided transactions that expire. This draft keeps the window
  fixed (extending it breaks the security argument, Rationale) and leaves the risk to recipients, who should wait for
  a confirmation depth of their choosing before treating a payment as settled (R4).
- **Wallets** need a signer that checks headers (W2), durable non-rollback state for F3 (RC5), and the QW1 root, which
  is not BIP-39 compatible. Partially signed transaction fields for releases are not specified.

## Prior art and credits

- **TESLA** (Perrig, Canetti, Tygar and Song, 2000; RFC 4082): one-way key chains whose keys are tied to time
  intervals and disclosed after a delay. Sundial is TESLA's security condition with block height as the clock.
- **Guy Fawkes protocol** (Anderson, Bergadano, Crispo, Lee, Manifavas and Needham, 1998); Lamport hash chains (1981);
  PayWord (Rivest and Shamir, 1996).
- **FawkesCoin** (Bonneau and Miller, 2014): commit-delay-reveal spending with no signatures, attempt chains, and the
  reorganisation theft problem. It keeps "earliest transfer wins" and an expiry; time-indexed sealed epochs that need
  no ordering are the step this proposal adds.
- **Tadge Dryja**, post-quantum commit/reveal as a soft fork (bitcoindev, 2025) and **Lifeboat**: the commit/reveal
  index, and the plain statement that "reorgs can steal coins". **Ruffing** (bitcoin-dev, 2018): commitments keyed by
  the hidden key.
- **DropKick** (conduition, 2026): no index and no ordering, with censorship leading to theft; Sundial keeps the
  absence of an index and turns censorship into a freeze. **Wandersleb** (2025), **Habovštiak** and **Nagaev** (2025),
  **Ilie, Knottenbelt and Stewart** (2019, per-risk delays, close to the tiers), **Aronesty** (2025-2026, a hash-reveal
  default path in a covenant vault) and **Q-Lock** (2025).
- **Stewart et al.**, "Committing to quantum resistance: a slow defence for Bitcoin against a fast quantum computing
  attack" (Royal Society Open Science, 2018): commit-delay-reveal for Bitcoin transactions. **Yuri da Silva Villas Boas**,
  Commit-Delay-Reveal (LVBsig, bitcoindev, 4 December 2026): commit-delay-reveal with a slashable deposit; Sundial needs
  no deposit and no ordering of commitments.
- **BIP-360 (P2MR)**, by Hunter Beast and co-authors, which variant O builds on, and BIP-141, BIP-341, BIP-342 and
  BIP-350. RFC 8391 (XMSS) for the randomiser pattern and checksum; NIST SP 800-208 for state handling of stateful
  hash-based keys.
- Proof tools: Unruh (one-way to hiding), Ambainis, Hamburg and Unruh, Zhandry (marked search, collision bound),
  Hülsing, Rijneveld and Song (tweaked hashing), Bennett, Bernstein, Brassard and Vazirani, Garay, Kiayias and
  Leonardos (common prefix), Bellare and Rogaway.
- **Attacks found during outside review of earlier drafts**, each fixed in this design: a witness that rebuilt the
  leaf script fails BIP-360's root check (hence the literal script in variant O and a separate witness program for
  D40); a shared wait across coins of one address is unsafe (hence the tier in the leaf); the chosen-message collision
  attack on the unrandomised fallback (hence R_o); the rebasing attack and the alternative-birth attack on recovery
  (hence birth binding and fail-closed restores); a secret-dependent selection of fallback candidates that skews the
  adversary's odds (hence W10-F3); counterexamples to two independence lemmas of an earlier quantum proof; the
  observation that the fork event had been redefined rather than enlarged; a false independence step in the recovery
  bound and, in its repair, slot values treated as independent of the adversary after an issuance, which fails on a
  pool collision (hence the charged exceptional events, Lemma DP and the projected mass argument); a ledger inclusion
  stated in the wrong direction; the claim that an evicted spend is dead (rule R3); a timely-verdict premise that
  does not fix the selected block body (two bodies under one header, the earlier one's verdict pending; hence premise
  TD, and TV with CB); a settlement depth that counted confirmations from a disconnected branch (rule R4); an
  inequality in the charge of the analysis cap TB that did not follow from its union bound, applied over an uncapped
  run (hence the prefix event and the sharper discard bound); a terminal event that still used the chain-level fork
  in games where validators receive masked answers, and a body selection read at a later key opening rather than at
  the release (hence the release-frozen selection, Fork_P and Lemma FP); a bad-event inclusion in Forge^acc written for
  both of its cases where only the fallback-leaf case belongs; recovery weights not conditioned on the good event, and
  a conditioning on no repeated seed through a salt-dependent stopping length (hence the common weights and the direct
  coupling); and a sentence that let a second preimage of one Merkle node stand for a second valid block body. The
  reviewers are thanked; any remaining error is the author's.

## Open questions

1. **Carrier.** The annex TLV format, its relay policy, how R_max is counted, and who sponsors records.
2. **Consensus details.** Witness and leaf version numbers; whether other leaf versions under D40 should stay invalid
   or become upgrade hooks; validation-cost accounting per block (hash-path and fallback inputs together); whether
   the expiry of a disconnected spend (R3) is acceptable to the ecosystem, and the mempool's "hold" state of R3.
3. **Choices left open.** One chain or two (or both, as here); whether the fee ladder is worth its pcode bit; the
   value caps; the 2,048-word list of the backup.
4. **Security.** The open items of section Security, in its order; F3 under Leaf40 as a consensus rule;
   confirmation of BIP-360's unknown-leaf-version rule.
5. **Implementation.** A node implementation, benchmarks on several machines, PSBT fields and the signer's header and
   inclusion proof format.
6. **Review.** Human review by cryptographers and Bitcoin Core developers of the proofs and of this specification;
   outside review of the latest revisions of the notes, above all the corrections made after external review round 15
   (the conditional form, Theorem 2's joint bound, the target count and the common weights).

## Reference implementation and test vectors

- `bip-sundial/ref/sundial_ref.py`: standard-library Python. Encodings, chain steps, rules V1 to V8 for D40 inputs (taking the
  spend height and the record commitments of the window as inputs), rules FV1 to FV3 for the fallback, the annex
  carrier and block ordinals, bech32m, and a wallet helper (QW1 root, QW1-32 backup, derivation with birth binding,
  address creation, records, the W2 tip window, spend witnesses, F3 signatures), and the reorganisation rules: the
  spend window of a record and the mempool recheck of R3 (`spend_window`, `mempool_recheck`; funding outputs are not
  modelled, so the recheck tests the record and the window only). `python3 -I sundial_ref.py` replays the worked
  example. Variant O is not implemented.
- `bip-sundial/ref/make_vectors.py` writes `bip-sundial/ref/vectors.json` deterministically: a chain-step vector, a bech32m check, wallet and
  address vectors, 50 spend vectors (11 valid, 39 invalid: wrong epoch, wrong or missing pointer, tampered chain value,
  tampered intent, outpoint or annex, tier cap, invalid pcode, ladder level and index errors, group order and mixed
  epoch lengths, fallback key index o >= 4, tampered randomiser, other intent, other leaf), carrier vectors, and 9
  reorganisation vectors with 53 checks. Each reorganisation vector gives the commitments of two or three branches A, B
  and C (some above the window), the fork height of B and a list of checks: a block carrying the spend at a height of a
  branch (judged from the blocks below it, and again with the later blocks present, which must not change the verdict:
  R1, R2) or the mempool recheck at the next height of a branch (keep, hold, or evict with the failing rule: R3). They
  cover both window edges of the worked example (930,068 rejected, 930,069 and 930,071 accepted, 930,072 rejected on
  every branch), a re-inclusion after a disconnect at each edge, a reorganisation to a lower tip (hold), the spend-only
  expiry of section Reorganisations (evict, V4), a record removed or replaced by the reorganisation (evict, V3 or V7),
  records in the first and the last block of their epoch, and both edges for a P = 12, tier 1, two-chain address. In the
  spend-only expiry and the two record vectors, a further reorganisation to a branch C (a tip inside the window, or the
  record back) makes the evicted spend eligible again (keep, then valid): an eviction is a verdict on one branch, not
  the end of the spend (R3). Two runs of `python3 -I -B make_vectors.py` write identical bytes.
- `bip-sundial/ref/check_vectors.py` replays every vector; `python3 -I check_vectors.py` passes 75 of 75 checks. These vectors come
  from the same author's reference code and are not independent test vectors.
- The chain step agrees with the notes' C benchmark vector (1,024 steps from 0x01 bytes with salt 0x02 bytes:
  `147e7453...dc50e587b1`), and the address, record and F3 code agree with the notes' own check scripts.
- All roots and txids are public test values, and the addresses use the regtest prefix with a placeholder witness
  version: never fund them.

## Annex: proofs (summaries and pointers)

The proofs are in the notes `bip-sundial/proofs/PROOF-E2.md` (revision 16: specification, reorganisation rules, ledger model, the
release-frozen selection and Lemma FP, classical theorem, liveness), `bip-sundial/proofs/PROOF-E2-QROM.md` (revision 14: quantum
theorems) and `bip-sundial/proofs/PROOF-E2-E2E.md` (revision 10: wallet derivation, fallback, recovery, ledger), each with check
scripts in standard-library Python. External review round 15 examined the previous revisions (15, 13 and 9, each with
its second part): main theorem GO under its model, Theorem F GO, recovery GO, end to end NO-GO, and no further blocking
mathematical step in the hash bounds under their stated premises. The current revisions make the expository items it
listed (main note section 14.18, QROM note section 30, E2E note section 24; script `proof_e2_r16.py`, 8 of 8 checks).
A twelfth internal check then examined them (`PROOF-E2-CHECK12.md`, script `proof_e2_check12.py`, 7 of 7 checks,
written without importing the authors' scripts): all nine items made correctly, no remaining division of the bound
alone by Pr[not Fork] and no bound that drops LP0 outside passages marked as earlier revisions, every figure
reproduced, and four wording fixes made in place (a qualifier on censorship and withholding, "proved in draft" in
place of a bare "proved" for Theorem 2, and two small fixes in the E2E note). No figure of any bound moved. The
earlier revisions are kept (`PROOF-E2-r15.md`, `PROOF-E2-QROM-r13b.md`, `PROOF-E2-E2E-r9.md` and older). One
correction from an earlier round could not be made: the QROM note's revision 13 was edited in place by the E2E
revision-9 pass, and no copy of it from before that edit was saved, so that version cannot be rebuilt byte for byte;
the notes disclose this and keep the versions on either side of it (`PROOF-E2-QROM-r12.md`, `PROOF-E2-QROM-r13.md`).
Each script named here prints the same bytes on a second `python3 -I -B` run. Every result below is proved in draft: a
written proof that no human has read.

- **Lemma K (key schedule), proved in draft.** After releases at (i_1, j_1), ..., the computable values are f_i for i
  at or above the least released index and g_q for q up to the largest released position. One release gives only its
  own epoch with two chains (single-release isolation is a two-chain property); with one chain, safety rests on the
  computable set above and on the closed windows of Lemma T.
- **Lemma T (timing), proved in draft.** For a release under W2 of epoch e_2, every height of every epoch e <= e_2, and
  every height at which V4 allows a spend for a record of an earlier epoch, is at least M_T blocks below the signer's
  tip; a block there created after the release implies Fork_P, and Fork on LP0. This is the only place D = 1 is used,
  and the reason the window may not be extended after a reorganisation (R4). Rules R1 to R5 are specification, checked
  on a toy ledger, and R3 also with two successive reorganisations.
- **Lemma C (record targets), proved in draft.** Record searches are counted against the commitments at ordinals below
  6,553 in the bodies the release-frozen selection picks under the signer's checked headers, stored at each release:
  at most 943,632 per member field and owner identity on every transcript, and 64 times that per record input when
  each field has one owner identity (on the good events of the proofs; 64 m N_e on the collision event B_coll), fixed
  before the key is exposed, with no ledger premise. On LP0 these are the valid published bodies (Lemma FP). Earlier
  versions derived the fixed targets from TV alone (refuted in external review round 13), then from premise TD or TV
  with CB read before the opening (replaced after round 14).
- **Lemma FP, proved in draft.** On every real execution in LP0 (at every release and checked height, the TD
  condition, or TV and local CB, read strictly before the release), the release-frozen selection equals body\* and
  Fork_P = Fork. It needs "published before" read strictly. AV is part of LP but is not used.
- **Theorem 1 (classical intent safety), proved in draft.** Pr[BAD and not Fork and LP0] <= Pr[BAD and not Fork_P] <=
  eps_cl + Adv_fb, in an experiment stopped at the earliest bad flag; the second inequality needs no ledger premise,
  and the first is Lemma FP. **Fork** is defined with the earliest valid block body published strictly before the
  release (since revision 11, **subject to revision**); under body availability and content binding it is exactly a
  header divergence at depth at least M_T + 1, and Fork is contained in CPF or not AV or not CB, the direction an
  unconditional union bound needs. The charge Pr[BAD] <= eps_cl + Adv_fb + Pr[Fork or not LP0] follows by inclusion;
  the stopped-experiment proof that revision 14 left open is not needed for it. The bound is on a joint probability,
  not on Pr[BAD | not Fork]; Pr[Fork or not LP0] is not bounded.
- **Theorem 1-Q (static population) and 1-Q' (adaptive creation), proved in draft.** Quantum random oracle model, via
  an adaptive one-way-to-hiding hybrid on a projected event and a staged marked-search lemma from Zhandry's bound; the
  figures are those of the Security table. Restated as Theorem 1, with Fork_P and the frozen targets in the masked,
  auxiliary and seed games: Pr[BAD and not Fork and LP0] <= Pr[BAD and not Fork_P] <= B(Q). A sentence of the QROM
  note's revision 12 that made these theorems conditional on TD is withdrawn. External review round 14: "conditional
  GO" with the release-frozen P predicate carried through the hybrids, which revision 15 does; round 15: GO under the
  model. One sentence of the QROM proof's record-search step is narrowed after round 15: before X opens, another
  input Y may already be open, so an earlier verdict can depend on the oracle at Y; the step needs only that the
  verdict is in the recorded history and that the target set is fixed before the oracle at X is used, which the
  construction gives.
- **Theorem 2 (liveness), proved in draft under an unverifiable network assumption.** Withholding and censorship only
  freeze; the deadline is on the final chain and no deadline a wallet can check suffices without a network assumption.
  Two conclusions are stated separately (after external review round 15). The deterministic inclusion under its
  hypotheses L1 to L5b uses no probability and no ledger premise. The authorization conclusion uses Theorem 1 per
  address and is one joint bound, with the hypothesis L4 inside the event: Pr[an unauthorised consumption of an owner
  coin at a member address, and L4, and LP0] <= eps_cl + Adv_fb (and the same bound without LP0 for a consumption
  without Fork_P at that address). LP0 cannot be dropped: on the notes' toy, 62,752 run and final-chain pairs outside
  LP0 have no Fork but have Fork_P. Round 15 found the joint bound sound; checked once internally.
- **Lemma W (seed derivation), proved in draft.** Replaces independent secrets by QW1-derived ones at a cost that meets
  the criterion with 320-bit roots, not with 256-bit seeds. Its admissible events are those decided by the listed
  public records (publication events with their times, honest verdicts with their times and prefixes) and the
  signer's header views; BAD and not Fork_P are among them.
- **Theorem F (fallback), proved in draft.** Pr[forge] <= B_F(Q + V_F), V_F = 1,237 (1,230 chain evaluations and 7
  others). External review rounds 12 to 15: GO for both freshness games (an intent never signed during the run, and an
  intent not signed when the spend is first accepted), under one-time signing, population and ideal-oracle premises;
  round 14 confirmed the deterministic Q cap plus 1,237 terminal calls and 2^-59.456893394 at Q = 2^128. In the
  composition, "a fallback spend without a valid owner signature" means intent authorization at acceptance (section
  Security), and a final-chain violation through the committed fallback leaf is contained in Forge^acc; a spend
  through another tree is charged to the tree-opening events. F proves freshness of an intent, not distinct signature
  bytes for an already signed intent.
- **Theorem RC (recovery provenance), proved in draft.** Part (i): off the event Spoof, a restored wallet binds only
  the descriptors originally issued; external review rounds 11 to 15: GO. Theorem RC uses no ledger premise. Part
  (ii), the Spoof bound, charges the exceptional events it uses, compares adaptive repeated scans with a scan of the
  issued descriptors over the range actually examined, up to the first Spoof, and names the cases in which a restore
  declines or misses a coin (two issued descriptors sharing a program, gap limits, funding removed by a
  reorganisation). Two restores bind the same program X only while X remains on chain, its (label, birth) pair stays
  in the scan range, and RC4's uniqueness tests pass at both restores (qualified after external review round 15).
  Round 13: quantitative GO with local edits; round 14: GO for the quantitative bound, with further local edits
  (common Good'-conditioned weights, Rep_K called an upper bound, the salt coupling used directly, outward rounding of
  the per-root figure); round 15, on the edited proof: GO for the quantitative Spoof bound, with one precision (the
  actual table size j = j(sigma) in both normalization factors), made and checked once internally, not externally
  (subject to revision). Discovery and spending liveness after a loss are separate and open.
- **Lemma BB (birth binding inside Theorem 1-Q') with Lemma DP, proved in draft as a re-count.** Lemma DP pre-samples
  a pool of leaf slots per label with permutation invariance before issuance; the display bounds Pr[(BAD or Spoof) and
  not Fork_P], with no ledger premise, and hence (BAD or Spoof) and not Fork and LP0. The masses are projected on Gamma
  through the reference run with common weights, the tree exception is charged once outside the hybrid, and TB is a
  cap on the analysis experiment whose firing is charged (eps_TB <= 2^(-1243.252 N_A) / 2^(-1139.252 N_A) through the
  prefix event). Round 14: it inherits the main theorem's ledger qualification; round 15 reproduced its figures.
  The common-weight precision of round 15 is checked once internally, not externally (subject to revision).

## Points marked in this draft

**Subject to revision** (the notes may still change, or the latest corrections are checked only internally): birth
binding (design, Lemma BB with Lemma DP and the local edits made after external review rounds 13, 14 and 15, rule
RC3', the TB cap, its prefix event and its charge eps_TB) and the figures 2^-24.527598 / 2^-16.530308 and 2^-23.972237
/ 2^-15.974472; Theorem RC (ii), the Spoof bound; the corrections made after external review round 15 (the conditional
form, the per-address form, Theorem 2's joint bound with L4 and LP0, the narrowed QROM sentence, the target count with
one owner identity per field, the common weights with j = j(sigma), the repeated-restore qualifier and the
fixed-target label for content binding; checked once internally, not externally); the release-frozen selection,
Fork_P, Lemma FP and the strict reading of "published before" (confirmed in external review round 15, not by a human);
premises TD and TV with CB; the redefined Fork event and the direction of its inclusion in the ledger failures; the
inclusion of a final-chain fallback violation through the committed fallback leaf in Forge^acc; the reworded rules R3
and R4; the value caps V_T.

**Proposals of this draft** (not in the notes): the names Sundial and P2SD; one value profile n_v = 40 for both
formats; both chain variants allowed and told apart by witness length; the placeholder witness version 3 and the
regtest prefix in the vectors; control byte 0xC9 for the fallback; other leaf versions under D40 invalid; byte orders
of the intent template; the carrier's eligible inputs and ordinal details; the fallback rule names FV1 to FV3; the
backup bit order and word list; the "hold" state of the mempool recheck (R3) and the reorganisation vector format.

## Copyright

This BIP and its auxiliary files (reference code and test vectors) are licensed under the MIT License.
