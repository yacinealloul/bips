# Sealed epochs (E2): intent safety and liveness proof

Status: revision 2 (2026-12-05), written by an AI agent after one adversarial check by another AI agent
(`PROOF-E2-CHECK.md`, 2 errors and 7 gaps, all addressed in section 13). **No human cryptographer or Bitcoin
Core developer has reviewed this note, nothing is implemented, and this revision has not itself been
rechecked.** In the stated model: Theorem 1 (classical random oracle model) is proved; Theorem 1-Q (quantum
random oracle model) is now proved, the step that was a sketch being written out as Lemmas H and S
(section 5); Theorem 2 (liveness) is proved. **The 128-bit post-quantum target is met for E2's own terms only
with 40-byte chain values (profile n_v = 40, certified 2^145.6 oracle calls); with 32-byte SHA-256 chain values it
is not met (certified 2^123.3, best attack about 2^128).** Two inherited terms stay below 128 bits and are
outside E2: the P2MR tree term (2^110.5 at 2^32 tree nodes) and wallet-seed guessing. The chain enters only
through one excluded event, Fork, whose probability is not bounded here.

Sources: `vault_record_fixes.md` section 3 (E2), `vault_redteam.md` (E2-P, E2-S, E2-D, self-carry), `spec.md`
(tree 4.1, intent digest 7.2, ladder 7.3, classical era 8.2, secrets 10.1), `REPORT.md`, `VAULT_REPORT.md`.
Structure follows `../anchor-xpub-proof/PROOF.md`.

Checks (all `python3 -I`, standard library, in this folder): `proof_e2_sim.py` (26 of 26), `proof_e2_lemmas.py`
(11 of 11), `proof_e2_bounds.py` (all conditions hold; output in `proof_e2_bounds.out`). Section 11.

## 0. Result

For the design of section 1, a coin whose owner follows the wallet rules is never spent in the final chain with
an intent, or a fee level, that the owner did not release, unless one of these happens:

- **Fork:** the final chain differs from the chain the owner's signer checked at a release, at a height inside
  or before the released epoch. By the release rule this means a reorganisation, or an eclipse of the signer
  with real-difficulty headers, that removes at least M_T + 1 blocks, where M_T >= M(val) is the address's
  wait tier.
- **A hash event.** Classical, with q_X oracle calls of each kind and n = 8 n_v bits per hidden value:

      eps_cl = (2 m q_F c_F + m q_k + 64 m q_c + m q_s) 2^-n + 64 q_c N_e 2^-320 + q_T N_T 2^-256
               + q_I N_I 2^-512 + q_I^2 2^-513 + N_A^3 2^-257,

  with m = 2, c_F <= 1 + 2^-(n-130) (section 4), plus the forgery advantage of the post-quantum fallback leaves.
  The term q_T N_T 2^-256 is inherited from every 32-byte script-committed output.

Censorship of any length and a host that withholds the released spend can only **freeze** the coin
(Theorem 2): the attempt dies at the end of a known window and the owner registers again in a later epoch whose
key nobody else can compute.

Quantum (Theorem 1-Q): Pr <= (sqrt(eps_G) + 2 Q sqrt(eps_S))^2 + Adv_fb^Q + small constants, with
eps_S = 64 m 2^-n. E2's own terms reach order one at Q = 2^123.3 for n = 256 and 2^145.6 for n = 320. The
cheapest attacks we know: one Grover preimage of a released chain value at the next position (about 2^(n/2)
iterations, no reorg, no intent guess; it opens the next epoch, still open at the release), Grover on an epoch
key against a published record when the owner's intent is guessable (also about 2^(n/2)), and a Grover search
for a record collision (about 2^147). **The inherited P2MR term reaches order one at 2^110.5 with 2^32 tree
nodes; 128 bits there needs longer P2MR programs, a BIP-360 matter.**

Design changes needed to make the theorems true, each shown necessary by a counterexample or a check:
- **a one-epoch spend window (D = 1)** (sim S3);
- **the wait bound to the address, not to the coin** (sim S5);
- **the epoch key tweaked by salt and epoch** (`proof_e2_check.py` X2, lemma K3): without it the single-chain
  variant loses the multi-target protection;
- **post-quantum leaves only beside the hash-path leaf, at depth exactly 1** (otherwise the model's adversary
  spends a classical leaf);
- **one P per group** (lemma GRP: 21 of 41 mixed-P pairs never have a common spend window);
- **a header-difficulty rule for the signer** (otherwise an eclipse with cheap headers steals while the real
  epoch is open);
- **40-byte chain values** for the 128-bit claim (section 5).

## 1. Specification proved

### 1.1 Encodings and value profile

- `TH_t(m) = SHA256(SHA256(t) || SHA256(t) || m)`, the BIP-340 tagged hash, `t` an ASCII tag.
- `SH(d, m, n)` = the first n bytes of SHAKE256(`byte(len(d)) || d || m`), `d` an ASCII domain string.
- `le24`, `le16`, `le32`: little-endian; `be32`: big-endian. `op` = txid (32) || le32(vout), 36 bytes.
- **Value profile** n_v, a consensus constant of the deployment: **n_v = 32** (chain values, keys and address
  secrets of 32 bytes) or **n_v = 40** (40 bytes). n = 8 n_v. The analysis covers both; **n_v = 40 is the one
  recommended for the 128-bit target** (section 5).
- **Chain step** at tweak (sigma, pos):
  `Step_t(x, sigma, pos) = TH_t(x || sigma || be32(pos))` if n_v = 32 (52-byte input, one SHA-256 compression
  after the tag midstate), `SH(t, x || sigma || be32(pos), 40)` if n_v = 40 (66-byte input, one Keccak-f).
- Every hash input below is a concatenation of fixed-length fields, except the intent template of 1.4, which
  is length-prefixed as in BIP-341. All encodings are therefore injective.

### 1.2 Parameters

| Name | Value | Role |
|---|---|---|
| leaf version | 0xC6 (control byte 0xC7) | hash-path leaf of a P2MR output (BIP-360) |
| n_v | 32 or 40 bytes (deployment constant) | size of chain values, keys, address secrets |
| P | 6, 12, 36 or 144 blocks | epoch length, per address |
| Lambda | 1 or 4 | fee ladder levels per epoch |
| L | 1,023 if Lambda = 1, 255 if Lambda = 4 | epochs per address (hash-path lifetime) |
| S_max | 1,024 | chain steps per input, worst case (implied by L) |
| tiers T | 0..4 with M_T = 3, 6, 20, 50, 100 and value caps V_T = 80,000; 290,000; 13,800,000; 12,800,000,000 sat; none | wait after the epoch closes, by address |
| allowed (P, T) | M_T <= P - 3 | window of at least 3 blocks |
| R_max | 262,144 record bytes per block (6,553 records) | ordinals fit 2 bytes; bounds N_e |
| retention | 288 blocks | oldest record a spend may point to |
| n_max | 64 members per record | |

`M(val)` = the smallest M_T with val <= V_T. The value caps are the hard bound of `vault_record_fixes.md` 4.1 at
a 45 % coalition; they are a policy input, not part of the proof. The proof only uses M(val) <= M_T.

`pcode` (1 byte): bits 0-1 select P, bit 2 selects Lambda (0: 1, 1: 4), bits 3-5 the tier T, bits 6-7 zero.
A pcode with T > 4, nonzero bits 6-7 or M_T > P - 3 makes the hash path invalid. The pcode has no D field:
D = 1 always.

### 1.3 Address, tree and key schedule

Owner side, per address alpha (hardened derivation only, as `spec.md` 10.1):

```
t_alpha  = SH("SE2/addr", kseed || c (1) || idx (4), n_v)                        secret
B        = the sibling subtree; every leaf under B is a post-quantum signature leaf
           (WOTS+ 0xC8 or Anchor 0xC4), unique per address                         (rule W7)
sigma    = first 16 bytes of B                                                    public salt
f_0      = SH("SE2/ftop", t_alpha || sigma, n_v);   f_{i+1} = Step_"SE2/f"(f_i, sigma, i),  i = 0 .. L-1;  F = f_L
N        = Lambda * L
g_N      = SH("SE2/gtop", t_alpha || sigma, n_v);   g_{q-1} = Step_"SE2/g"(g_q, sigma, q),  q = N .. 1;    G = g_0
epoch index i = e - e_0 in [0, L);  level j in [0, Lambda);  g-position q(i, j) = Lambda i + j + 1
key       kappa_{alpha,i} = SH("SE2/key", sigma || le24(e_0 + i) || f_i || g_{q(i,0)}, n_v)
release (i, j)            = the pair ( f_i , g_{q(i,j)} )
leaf script S_alpha       = F (n_v) || G (n_v) || le24(e_0) || pcode (1)             2 n_v + 4 bytes
output                    = P2MR root = TapBranch( TapLeaf(0xC6, S_alpha), B )        depth exactly 1
```

- f runs forward and g backward, so a release (f_i, g_q) gives every f at index >= i and every g at position
  <= q. One release gives the key of its own epoch only, at levels <= j (Lemma K).
- The key input names its address and epoch through (sigma, e): one key query can hit at most m owner keys.
- The wallet keeps the salts of its addresses distinct (the fallback leaf is already unique per address).
- **Single-chain variant:** no f; `kappa_{alpha,i} = SH("SE2/key", sigma || le24(e_0 + i) || g_{q(i,0)}, n_v)`;
  leaf `G || le24(e_0) || pcode`; witness without f. Every statement below holds for it with the computable set
  of Lemma K(a), single-chain clause. It saves n_v / 4 vB per input (8.0 vB at n_v = 32, 10.0 at n_v = 40). Two
  chains add literal independence (Lemma K(b)) but no security in this model; which to deploy is a design
  decision, left open.

### 1.4 Records and intent

- **Carrier.** An annex TLV of a new type (placeholder 0x51) in any Taproot or P2MR input. Its value is a
  nonempty list of 40-byte commitments. A block holds at most R_max record bytes. Commitments are numbered in
  block order (transaction index, then input index, then position) by an ordinal in [0, 6553).
- **Commitment** of one owner for one transaction spending n owner coins (1 <= n <= 64) of addresses with one
  common P, members in input order:

```
c = SH("SE2/rec", byte(n) || [ kappa_k || sigma_k || le24(e_k) || op_k ] for k = 1..n || I, 40)
```

  `kappa_k`, `sigma_k`, `e_k` are member k's epoch key, salt and the epoch the record is meant for. The salt and
  epoch cost nothing on chain (validators know them); they make every key field a tweaked input.
- **Intent** `I = SH("SE2/intent", T, 64)`, with T the template of `spec.md` 7.2 except that the ladder flag is
  `0x00 | 0x01 || u (1) || s (le32)` (the sizes of `vault_record_fixes.md` 3.2): version, locktime, the ladder
  flag, every input (outpoint, sequence, spent amount, spent scriptPubKey, annex hash), every output with the
  level-0 template value `value'[u] = value[u] + j s` in ladder mode. It covers the whole transaction except
  witnesses.
- **The owner's transaction at a level.** For an intent I with template T and a level j, `tx_o(I, j)` is the
  unique transaction without witnesses whose template at level j is T: output u carries value'[u] - j s, so the
  fee is fee_0 + j s (`spec.md` 7.3). Without the ladder only j = 0 exists.

### 1.5 Spend: witness and validation

Witness of a hash-path input: `[ W , control block ]`, optional annex.
`W = f (n_v) || g (n_v) || le24(e_0) || pcode (1) || le24(h_r) || le16(ord)`, 2 n_v + 9 bytes (73 or 89). In
ladder mode the first hash-path input's W adds `j (1) || u (1) || s (4)`. The control block is 33 bytes: the
control byte and one 32-byte path node.

A transaction `tx` in a block at height s is valid only if every hash-path input x (spent value val, spent P2MR
program) passes:

- **V1 Format.** W parses; pcode is valid; the control block has exactly one path node. Ladder mode: every
  hash-path input has Lambda = 4, `j < 4`, `u < n_out`, `value[u] + j s <= MAX_MONEY`. Otherwise j = 0.
- **V2 Tier.** M(val) <= M_T.
- **V3 Pointer.** `h_r < s`, `s - h_r <= 288`, and the block of this chain at height h_r has a commitment with
  ordinal `ord`; call it R. (Absolute pointer: the same witness is valid at every height of the window.)
- **V4 Epoch.** `e = floor(h_r / P)`, `i = e - e_0`, `0 <= i < L`, `floor(s / P) = e + 1` and
  `s - (e + 1) P >= M_T`.
- **V5 Chains and leaf.** Let B' be the path node and sigma its first 16 bytes. Step f forward from position i
  through L - 1 to F'. Step g backward from position q(i, j) down to 1 to G', and let g_key' be the value at
  position q(i, 0), reached after j steps. With S' = F' || G' || le24(e_0) || pcode,
  `TapBranch(TapLeaf(0xC6, S'), B')` must equal the spent program.
- **V6 Key.** `kappa = SH("SE2/key", sigma || le24(e) || f || g_key', n_v)`.
- **V7 Group.** The hash-path inputs of tx with the same (h_r, ord), in input order, form the group (n <= 64).
  **All members have the same P**, else tx is invalid. `R = c(group members' (kappa, sigma, e, op), I(tx))`.
- **V8 Ladder.** The fee at level j is fee_0 + j s, as `spec.md` 7.3.

Old nodes see an unknown leaf version and accept, so the rules only restrict (soft fork).

### 1.6 Wallet and signer rules (Pi)

- **W0.** One coin per address is recommended. The tier is chosen for the expected value; a larger payment
  makes V2 fail and the coin uses the fallback leaf.
- **W1.** A record for epoch e is broadcast while epoch e is open. At most one owner record per (coin, epoch).
  Never key a record for an epoch at or below the address's released counter. A group record joins only
  addresses with the same P.
- **W2 (release rule).** The signer releases (f_i, g_{q(i,j)}) for (alpha, e, j), to anyone including its own
  host, only if, in the chain V it has checked, the record is at (h_r, ord) with floor(h_r / P) = e, and V's tip
  t satisfies `(e + 1) P + M_T - 1 <= t <= (e + 2) P - 2`. **Header rule:** V starts at a checkpoint the signer
  trusts, less than one retarget period (2,016 blocks) below h_r, and every header of V meets the target that
  the consensus retarget rules assign to it, with no allowance below it; the record's inclusion is proved
  against V. The signer then sets the released counter to e. A group release satisfies W2 for every member,
  so the tip is at least (e + 1) P + max M_T - 1.
- **W3.** A ladder bump releases a higher level for the same (alpha, e) and the same record.
- **W4 (release unit).** Releasing (alpha, e) releases every owner record keyed by kappa_{alpha,e}. At a reused
  address the wallet treats all of them as released.
- **W5.** If the window passes without confirmation, the attempt is dead; register again for a later epoch.
- **W6 (seed).** The wallet seed has at least 256 bits of entropy (24 BIP-39 words). 12-word seeds (128 bits,
  about 2^64 Grover iterations) are not allowed for wallets that use this leaf.
- **W7 (tree).** Every leaf under B is a post-quantum signature leaf. The optional BIP-342 Schnorr leaf of
  `spec.md` 4.1 and 8.2 is not allowed: the model's adversary computes discrete logarithms, so that leaf is
  spendable by anyone once its key is exposed. A tree with a classical leaf is outside the theorem.
- Self-carry (`vault_redteam.md`): the record for the next spend of a change output may ride in the annex of the
  transaction that creates it, when the change address uses the same P (then its epoch is known: e + 1).

### 1.7 Choices made where the sources were ambiguous or the theorem needed it

| # | Choice | Reason |
|---|---|---|
| 1 | Independent per-epoch keys as two hash chains (f forward, g backward) | Literal independence: one release reveals only its own epoch, at levels <= j (Lemma K). A Merkle tree of keys would also be independent but costs 32 bytes per level (about +80 vB). |
| 2 | Spend window D = 1 epoch (E2 had D = 24, 12, 4, 1); the pcode no longer encodes D | With two releases at one address, epochs between them become computable whatever the key schedule; only D = 1 keeps their spends below the second release's sealed heights (Lemma T, sim S3). |
| 3 | Wait tier fixed per address in pcode, consensus cap M(val) <= M_T | Keys cannot be per coin at a reused address; binding the wait to the address answers the shared-key point (sim S5). |
| 4 | Absolute pointer (le24 height, le16 ordinal) | E2-P. |
| 5 | Chain steps with one compression or permutation each, S_max = 1,024 (sources: 2,048) | E2-D. S_max = 1,024 halves the hash-path lifetime (43 days instead of 85 at P = 6, Lambda = 1) to halve worst-case validation work; 2,048 would be equally safe at twice the work. |
| 6 | Retention 288 as an explicit rule | Mandated; redundant with D = 1 for P <= 144 (Lemma Ret). |
| 7 | Salt and epoch inside each record member | Tweaked multi-target bounds at zero on-chain cost. |
| 8 | Ladder level j explicit (1 byte), same j for all inputs, Lambda in {1, 4} (sources: {1, 2, 4, 16}), Lambda = 4 required in ladder mode | Removes a search; one rule for groups; fewer pcode values. |
| 9 | Record cap R_max = 262,144 bytes | 2-byte ordinals; bounds N_e. |
| 10 | Unknown pcode values invalid, not anyone-can-spend | Safer reading. |
| 11 | Release unit is (address, epoch) (W4) | What the key schedule can express. |
| 12 | Key input `sigma || le24(e) || f || g` (revision 2) | Without the tweak, one key query tests every owner's hidden g in the single-chain variant (finding 2). |
| 13 | Tree `TapBranch(TapLeaf(0xC6, S), B)` at depth exactly 1, post-quantum leaves only under B (revision 2) | The salt has one definition, and no leaf is spendable by a discrete-log adversary (findings 4, 5). `spec.md` 8.2's classical leaf is excluded. |
| 14 | One P per group, consensus rule V7 (revision 2) | Mixed-P groups rarely have a common spend window (finding 10). |
| 15 | Value profile n_v in {32, 40}; 40 recommended for the 128-bit target (revision 2) | 32-byte values cap any certified bound just below 2^128 (finding 6). |
| 16 | Domains "SE2/..." (sources: "SE/rec"); chain tops under "SE2/ftop", "SE2/gtop" | Separate from the chain steps in both profiles. |
| 17 | Ladder fields u (1 byte) and s (4 bytes) as `vault_record_fixes.md` 3.2, not `spec.md` 7.2 (2 and 8) | Follows the E2 source. |
| 18 | Signer header rule (W2) and seed rule (W6) (revision 2) | Findings 9 and 11. |

## 2. Model

### 2.1 Oracles

The chain steps Step_f and Step_g, the key map Hk, the record map Hc, the intent map HI, the chain-top
derivations Hs ("SE2/ftop", "SE2/gtop"), and the tagged TapLeaf and TapBranch hashes are independent random
oracles. For n_v = 32, a single SHA-256 compression under a fixed tag midstate is modelled as a random oracle on
its one-block input (an explicit assumption). Classical counts q_F, q_k, q_c, q_I, q_s, q_T bound the
evaluations of each oracle by anyone other than the owner: the adversary, relays, and validators (validation
evaluates witnesses through the same oracles). Convention: the adversary evaluates the chain step at every
chain value it puts in a witness, at the moment it outputs it (one extra call each). The address-secret
derivation "SE2/addr" is not modelled (assumption on secrets, section 3).

### 2.2 Ledger

- Each block has a height, a parent and a creation time (the time it was first produced by anyone).
- `V(tau)`: the chain the owner's signer has checked at time tau. It contains only blocks created before tau.
- `C_inf`: the final chain, the honest chain at the end of the experiment's horizon.
- A **release** rho = (alpha, e, j, tau) is the moment the signer hands out (f_i, g_{q(i,j)}). A transaction
  releasing several inputs makes one release per input address, at the same tau. Every block that uses a
  released value is created after tau.
- **Fork(rho):** `C_inf` and `V(tau_rho)` differ at some height <= (e_rho + 1) P_alpha - 1.
  `Fork` = the union over all releases.

**Fact F1.** If a block b of `C_inf` has height <= tip(V(tau)) and was created after tau, then `C_inf` and
`V(tau)` differ at height(b). (V(tau) holds only blocks created before tau, so its block at that height is
not b.)

**Relation to a common-prefix assumption.** Let CP(k) say: for every tau, `V(tau)` and `C_inf` agree at every
height <= tip(V(tau)) - k (Garay, Kiayias and Leonardos's common prefix, applied to the signer's view). Under
W2, tip >= (e + 1) P + M_T - 1, so Fork(rho) needs a disagreement at depth >= M_T + 1: **CP(M_T) excludes
Fork.** In words: the excluded event is a fork reaching back into the closed epoch, removing at least
M_T + 1 >= M(val) + 1 blocks the signer had checked, or a signer shown a chain that is not the final one
(eclipse). W2's header rule makes an eclipse cost real-difficulty blocks; without it, an eclipse with cheap
headers would close epoch e in the signer's view while the real epoch e is still open, and Fork would cost
almost nothing. Fork's probability is not bounded here; section 6 gives an idealised estimate.

### 2.3 Adversary

The adversary breaks discrete logarithms, sees every broadcast at once (mempool), learns every release at its
time (it may be the signer's host), front-runs, orders and censors transactions without limit, mines with any
share of the hash rate, and creates any blocks and forks the ledger lets it create. It may choose fields of the
owner's transactions that a payee chooses (its own output scripts and amounts). Theorem 1 puts no limit on
censorship or reorganisation: chain behaviour enters only through the event Fork.

### 2.4 Authorised intents and the bad event

An **owner record keyed for (alpha, e)** is a commitment the owner computed whose member list contains
(kappa_{alpha,e}, sigma_alpha, e, op). For an owner coin op at address alpha, the pair (I, j) is **authorised**
if some owner record keyed for (alpha, e) contains op with intent I, and the owner released (alpha, e) at a
level >= j.

**BAD:** `C_inf` contains a transaction tx spending an owner coin op such that
(i) tx uses the hash path and (I(tx), j(tx)) is not authorised for op; or
(ii) (I(tx), j(tx)) is authorised for op but tx differs from tx_o(I(tx), j(tx)) outside the witness; or
(iii) tx spends op through a leaf under B without a valid owner signature, or through any tree other than the
owner's.

A third party's rebuild of the owner's transaction at a released lower level is tx_o(I, j') for an authorised
(I, j'): not BAD, as intended (it only lowers the fee).

## 3. Lemmas

All hidden values (chain values, epoch keys, address secrets) have n = 8 n_v bits.

### Lemma K (key schedule). Status: proved.

(a) *Computable set.* After releases at indices (i_1, j_1), ..., let i_min be the least released epoch index
and q_max the largest released g-position. The values obtainable by hashing are f_i for i >= i_min and g_q for
q <= q_max, so (alpha, i, j) is **computable** iff i >= i_min and Lambda i + j + 1 <= q_max. Single-chain
variant: iff Lambda i + j + 1 <= q_max. In both, (alpha, e) computable at time t implies that some release of an
epoch >= e happened at or before t.

(b) *Independence.* After one release (i_0, j_0) the computable set is {(i_0, j) : j <= j_0}. No other epoch.

(c) *Hiding (classical).* Let E_K be the event that some non-owner evaluation of Step_f or Step_g either has as
input an owner chain point (x, sigma_alpha, pos) whose value x is not yet computable, or returns an owner chain
value at its tweak from an input other than the owner's chain point there. Let m bound the number of owner
addresses sharing a salt (m = 2 outside an event E_salt of probability at most N_A^3 2^-257). Then

    Pr[E_K] <= 2 m q_F 2^-n c_F,   c_F = (1 - (q_F + N_A S_max) 2^-n)^-1 <= 1 + 2^-(n-130)
                                    when q_F + N_A S_max <= 2^129.

Outside E_K: any (f', g') that verifies for (alpha, i, j) (V5) equals (f_i, g_{q(i,j)}), and these values were
computable when the adversary first output them, hence before the block containing them was created.

*Proof.* (a) and (b) are reachability in two one-directional chains (checked exhaustively in
`proof_e2_lemmas.py` K1). (c): chain values are uniform; the points are distinct because positions are in the
input. Fix a non-owner query at (x, sigma, pos). At most m owner addresses use salt sigma, each with one value at
position pos. Until the first event, the adversary's view depends on a not-yet-computable value only through
values it does not hold, so that value is uniform over at least 2^n - q_F - N_A S_max strings: the input hits it
with probability at most m / (2^n - q_F - N_A S_max) = m 2^-n c_F. A fresh output equals one of the at most m
chain values at that tweak with probability m 2^-n <= m 2^-n c_F. Summing over q_F queries gives the bound.
Verification: walk the chain from the top. The validator's step into F (or G) has output F at tweak
(sigma, L - 1); outside E_K its input is f_{L-1}; by induction f' = f_i, and likewise g' = g_{q(i,j)}. The
adversary evaluated f_i when it output the witness (convention); outside E_K that evaluation happened when f_i
was computable. QED.

**Key, record and top hiding.** E_k: a non-owner Hk evaluation at an owner key input
(sigma || le24(e) || f_i || g_{q(i,0)}) before (alpha, i) is computable. The input names (sigma, e), so at most m
owner key inputs qualify, and each has a hidden n-bit component: **Pr[E_k] <= m q_k 2^-n**, for both variants
(this is where revision 1's untweaked single-chain key failed: there one query met N_A Lambda L candidates).
E_pre: a non-owner Hc evaluation whose input has a member field (kappa, sigma, e) equal to that of an owner key
not yet computable; Pr <= 64 m q_c 2^-n (64 fields, at most m owner keys per (sigma, e)). E_s: an evaluation of
a chain-top derivation at an owner's (t_alpha || sigma); Pr <= m q_s 2^-n.

**Assumption on secrets.** The proof takes the address secrets t_alpha as independent and uniform n-bit
strings. Deriving them from a wallet seed (W6: at least 256 bits) adds the wallet's own seed-guessing advantage.
That term is multi-target over wallets (a seed guess can be tested against every revealed leaf), about
Q^2 N_W 2^-256 for N_W wallets in the quantum case, and every hierarchical wallet with a 256-bit seed has it,
whatever its output type. It is excluded from the theorems, and it caps the n_v = 40 profile's address
secrets at the seed's strength (section 9).

### Lemma T (timing). Status: proved.

Let rho release (alpha, e_2, j_2) at tau under W2, with view tip t >= (e_2 + 1) P + M_T - 1. For every e <= e_2:
(i) every height of epoch e is <= (e_2 + 1) P - 1 <= t - M_T;
(ii) if e < e_2, every height at which V4 allows a spend for a record of epoch e is <= (e + 2) P - 1
     <= (e_2 + 1) P - 1.
Hence by F1, a block of `C_inf` at any such height created after tau implies Fork(rho).

*Proof.* (i) h <= (e + 1) P - 1 <= (e_2 + 1) P - 1. (ii) V4 forces floor(s / P) = e + 1 <= e_2. QED.
(`proof_e2_lemmas.py` T: 39,468 cases, no exception; with a two-epoch window it fails. The check restates the
inequality; it is arithmetic, not independent evidence.)

This is the only place D = 1 is used, and it is what makes the theorem hold with several releases at one
address (re-registration after a withheld attempt, or reuse).

### Lemma C (records). Status: proved (classical).

For an owner key of (alpha, e), let **rho_g(alpha, e)** be the earliest release at alpha of an epoch e_2 >= e,
at time tau_g. By Lemma K(a), (alpha, e) is not computable before tau_g. For a member field of an Hc input X that
equals (kappa_{alpha,e}, sigma_alpha, e), its **target set** is the set of commitments in the blocks of
V(tau_g) at heights of epoch e (of P_alpha); it has at most N_e = P_alpha * 6,553 <= 943,632 < 2^19.85
elements. T(X) is the union over X's owner-key member fields: |T(X)| <= 64 N_e. T(X) is fixed once every owner
key in X is computable.

E_C: the first evaluation of Hc at some non-owner input X happens when every owner key in X is computable, and
returns an element of T(X). Then

    Pr[E_C] <= 64 q_c N_e 2^-320.

*Proof.* At that first evaluation, every tau_g of X's members is in the past, so T(X) is fixed before it; the
output is fresh and uniform on 320 bits; union over at most 64 N_e targets and q_c evaluations. QED.
(`proof_e2_lemmas.py` C measures the one-member rate.)

### Lemma M (leaf and path) and Lemma I (intent). Status: proved, standard.

E_T: a non-owner TapLeaf or TapBranch evaluation returns one of the N_T owner tree node values from a different
input; Pr <= q_T N_T 2^-256. Outside E_T, a spend of an owner coin uses the owner's tree: a hash-path spend uses
S_alpha and B, hence the owner's salt, and any other spend uses a leaf under B. **This term is inherited from
every 32-byte script-committed output (P2TR, P2WSH, P2MR): the nodes carry no per-output tweak.**
E_I: some HI evaluation outside the owner's returns an owner intent from a different template, or two HI
evaluations collide; Pr <= q_I N_I 2^-512 + q_I^2 2^-513. The collision term is kept because a payee chooses
template fields (2.3).

### Lemma Ret (retention is harmless). Status: proved.

(a) Removing valid spends cannot create a BAD spend: BAD asks for a valid spend in `C_inf`, and no step of
Theorem 1 uses the existence of a valid spend. (b) V4 already forces s - h_r <= 2P - 1 <= 287 for P <= 144, so
the retention rule never removes a spend the epoch rule allows (no liveness cost). (c) If a future table made
P > 144, an authorisation older than 288 blocks would die and the owner would register again in a later epoch,
whose key no earlier release reveals (Lemma K): a freeze, covered by Theorem 2. (d) Nodes need record bytes of
the last 288 blocks only. (`proof_e2_lemmas.py` RET, `proof_e2_bounds.py` 1.)

## 4. Theorem 1 (intent safety, classical random oracle model)

**Theorem 1. Status: proved.** For every adversary of section 2.3 and an owner following Pi (W0 to W7),

    Pr[BAD and not Fork] <= eps_cl + Adv_fb,

    eps_cl = (2 m q_F c_F + m q_k + 64 m q_c + m q_s) 2^-n + 64 q_c N_e 2^-320 + q_T N_T 2^-256
             + q_I N_I 2^-512 + q_I^2 2^-513 + N_A^3 2^-257,

where Adv_fb is the forgery advantage against the post-quantum signature leaves under B, N_A the number of owner
addresses, N_T owner tree nodes, N_I owner intents, and c_F is from Lemma K. With m = 2 the first group is
(4 c_F q_F + 2 q_k + 128 q_c + 2 q_s) 2^-n. It holds for both value profiles and both chain variants. No
condition on censorship. Excluded: Fork (a fork that removes >= M_T + 1 checked blocks reaching into a released
epoch, or a false view at the signer), and the hash events above. Out of scope: trees with a classical leaf
(W7), seeds below 256 bits (W6).

*Proof.* Let E be the union of E_K, E_k, E_pre, E_s, E_C, E_T, E_I, E_salt. Assume BAD, not Fork, not E, and
take the BAD spend tx in `C_inf`, at height s, spending owner coin op at address alpha, in a block created at
tau_b. If it spends through a leaf under B, BAD(iii) needs a forgery (Adv_fb); a different tree is E_T. So it
uses the owner's hash-path leaf (Lemma M), with pointer (h_r, ord) to R in `C_inf`, e = floor(h_r / P),
i = e - e_0, level j. By Lemma K(c), its witness values are (f_i, g_{q(i,j)}) and (alpha, i, j) was computable at
the time tau_w < tau_b at which the adversary first output them. Let X be the record input the validator
computes (V7); it contains (kappa_{alpha,e}, sigma_alpha, e, op) and I(tx).

- **Case A: X is the input of an owner record**, intent I_o. Then I(tx) = I_o.
  - A1: (alpha, e) was released at a level >= j. Then (I_o, j) is authorised, and tx = tx_o(I_o, j) unless
    E_I (the template at level j is injective in the transaction). Not BAD.
  - A2: otherwise. g-position q(i, j) was computable at tau_w, so a release rho_2 with tau_2 <= tau_w reached a
    position >= q(i, j). It is not a release of epoch e (none reaches level j), nor of an epoch below e (those
    reach only positions < q(i, 0)), so e_2 > e. The spend is at height s with floor(s / P) = e + 1 <= e_2, in a
    block created after tau_w >= tau_2. Lemma T(ii) and F1 give Fork(rho_2).
- **Case B: X is not the input of any owner record.** Let rho_g = rho_g(alpha, e), a release of an epoch
  e_2 >= e. Outside E_pre, the first evaluation of Hc at X happens when every owner key in X is computable.
  The height h_r is in epoch e, so h_r <= (e_2 + 1) P - 1 <= tip(V(tau_g)) - M_T.
  - B1: `C_inf` and V(tau_g) agree at h_r. Then R is a commitment of V(tau_g) at a height of epoch e, so
    R is in T(X), and that first evaluation returned R: this is E_C.
  - B2: they differ at h_r. That is Fork(rho_g) by definition.

Every case contradicts the assumption, so BAD and not Fork imply E or a forgery. Summing the lemma bounds gives
eps_cl. QED.

**Values** (`proof_e2_bounds.out` 5). At q = 2^128 classical calls, n = 256: hiding group 2^-120.9, records
2^-166.2, intents 2^-257, salts 2^-137; the inherited tree term is 2^-96 at N_T = 2^32. n = 320: hiding group
2^-184.9, the rest unchanged. E2's own terms reach order one near 2^248.9 calls (n = 256) and 2^294.2 (n = 320,
bound by the record term).

**Fee ladder.** A spend at a level above the released one is a case-A2 spend (higher g-position): theft of fee by
a miner needs Fork or E_K. Anyone may rebuild lower levels; those are tx_o(I, j') at a lower fee.

## 5. Theorem 1-Q (quantum random oracle model)

**Model.** The adversary makes quantum calls in superposition to all oracles (domain-separated into one
oracle); blocks, records, witnesses and releases are classical. Q counts every call in the experiment by anyone
other than the owner, including honest validation (classical calls). The owner's own evaluations are classical
and not counted. Classical steps of the environment (relaying, validation, the owner's decisions) are written as
unitaries that copy values into environment registers in the computational basis (deferred measurement).

### Lemma H (adaptive hybrid). Status: proved.

Consider an experiment with Q oracle calls interleaved with arbitrary unitaries. For call k, let S_k be a set of
oracle inputs that is a function of computational-basis registers at that point (environment records and
secret registers), let Pi_k project onto "call k's input register holds an element of S_k", and let G_k be an
oracle with G_k(x) = H(x) for every x not in S_k (G_k may depend on the same registers and on extra
randomness). Let phi_k be the joint state just before call k in the run where calls 1 .. k-1 use G_1 .. G_{k-1}.
Then for every event E decided by a final measurement,

    | sqrt(Pr_H[E]) - sqrt(Pr_G[E]) |  <=  2 sum_k || Pi_k phi_k ||  <=  2 sqrt( Q sum_k || Pi_k phi_k ||^2 ),

where Pr_G uses G_k at every call k, and ||Pi_k phi_k||^2 is the probability that measuring call k's input in the
G-run gives an element of S_k.

*Proof.* Let psi^(k) be the final state when calls 1 .. k use G and calls k+1 .. Q use H; psi^(0) is the H-run
and psi^(Q) the G-run. psi^(k-1) and psi^(k) share calls 1 .. k-1 (state phi_k) and calls k+1 .. Q, so
psi^(k-1) - psi^(k) = V_k (O_H - O_{G_k}) phi_k with V_k unitary. Pi_k is diagonal in the basis of the input and
the registers that fix S_k, so it commutes with both oracle unitaries, and O_H - O_{G_k} vanishes on the range of
1 - Pi_k. Hence ||psi^(k-1) - psi^(k)|| = ||(O_H - O_{G_k}) Pi_k phi_k|| <= 2 ||Pi_k phi_k||. Telescope, use the
triangle inequality, then | ||P_E psi_H|| - ||P_E psi_G|| | <= ||psi_H - psi_G|| and Cauchy-Schwarz. QED.

This is the hybrid argument of Bennett, Bernstein, Brassard and Vazirani (1997) in the form of Unruh's
one-way-to-hiding lemma (2014), written for a set that may change from call to call. Nothing in it needs S_k to
be fixed in advance: the semi-classical version of Ambainis, Hamburg and Unruh (CRYPTO 2019), which revision 1
tried to use, has a better dependence on the guessing probability but is stated for a fixed set; for our
purpose (a per-call guessing probability bounded by eps) the plain hybrid gives 2 Q sqrt(eps), a smaller
constant than the 4 (Q + 1) sqrt(eps) revision 1 used. (`proof_e2_lemmas.py` HYB checks the inequality on a
64-dimensional statevector with a set that shrinks at two release times.)

### Lemma S (staged marked search). Status: proved, from Zhandry's bound.

Let F: D -> {0,1}^l be uniform, with D split into parts D_u that **open** at times t_u fixed by the classical
transcript. Before t_u, calls at points of D_u are answered by an independent uniform function; from t_u on, by
F. For x in D_u let T(x) be a set of size at most lambda 2^l (lambda 2^l an integer), determined at time t_u by
the transcript and by randomness independent of F restricted to D_u. Then a Q-call quantum algorithm (some calls
may be classical) makes a classical call at, or outputs, an open x with F(x) in T(x) with probability at most

    8 (Q + 1)^2 lambda.

*Proof.* Reduce to distinguishing a function b: D -> {0,1} with independent Bernoulli(lambda) values from the
zero function, which needs advantage at most 8 lambda q^2 with q calls (Zhandry, CRYPTO 2012, the bound
Hulsing, Rijneveld and Song use in PKC 2016). The distinguisher runs the whole experiment, sampling every other
oracle and secret itself (it need not be efficient), and answers a call at an open x with F(x) built from b(x)
and its own independent randomness r1(x) uniform in [0, lambda 2^l), r2(x), r3(x): F(x) is element r2(x) of T(x)
if b(x) = 1 and r1(x) < |T(x)|, and element r3(x) of the complement of T(x) otherwise. Each y in T(x) then has
probability lambda (|T(x)| / (lambda 2^l)) / |T(x)| = 2^-l and each y outside has (1 - |T(x)| 2^-l) /
(2^l - |T(x)|) = 2^-l, independently over x; T(x) is known when x opens and calls before that are answered by the
distinguisher's own function, so the simulation is exact. With b = 0 no open x is ever marked. The
distinguisher outputs 1 when a classical call or the final output is a marked open x (one more call to b for
the output). Its advantage is at least the success probability, with Q + 1 calls. QED.
(`proof_e2_lemmas.py` SRCH runs Grover's algorithm, the best generic search, with half of the domain opened
half-way: success stays below the bound at every Q, at most 0.18 of it.)

### Theorem 1-Q

**Theorem 1-Q. Status: proved (revision 2; not yet rechecked).** For every quantum adversary of section 2.3
and an owner following Pi,

    Pr[BAD and not Fork] <= ( sqrt(eps_G) + 2 Q sqrt(eps_S) )^2 + Adv_fb^Q + N_A^3 2^-257 + Pr[E_coll],
    eps_S  = 64 m 2^-n,
    eps_G  = 2 m Q 2^-n + 8 (Q + 1)^2 ( m 2^-n + 64 N_e 2^-320 + N_T 2^-256 ) + C_Z (Q + N_I + 1)^3 2^-512,
    Pr[E_coll] <= ( N_A (2L + Lambda L + 2) )^2 2^-(n+1),

with m = 2, Adv_fb^Q the quantum forgery advantage against the leaves under B, and C_Z the constant of Zhandry's
quantum collision bound for random functions (Zhandry, QIC 2015), not tracked here; any C_Z <= 2^28 changes no
figure below. Excluded events and scope as in Theorem 1.

*Proof.*

- **Q1, owner values (exact up to E_coll).** Outside E_coll the owner's oracle inputs (chain points, chain tops,
  key inputs) are pairwise distinct, so the owner's values are independent and uniform: each chain value, key
  and top output is a value of H at its own point. The real experiment and the one where they are sampled
  independently differ only on E_coll (identical until bad). E_salt (three owner addresses with one salt) is
  excluded the same way; outside it, m = 2.
- **Q2, hiding (proved, Lemma H).** A value is *hidden* at time t if it is not computable then (Lemma K(a)),
  and keys and tops follow their components. S(t) is the set of: owner chain points whose input value is hidden;
  the owner's chain-top inputs (t_alpha || sigma); owner key inputs with a hidden key; and every Hc input, owner
  or not, with a member field (kappa, sigma, e) whose kappa is an owner key hidden at t. Let R be an
  independent uniform function and G_k = R on S(t_k), H elsewhere, where t_k is the time of call k. By Lemma H,
  sqrt(Pr_H[E]) <= sqrt(Pr_G[E]) + 2 sum_k ||Pi_k phi_k||.

  *Claim Q2.1: for every call k, ||Pi_k phi_k||^2 <= eps_S.* In the G-run, H at an owner point is used only after
  the point has left S, i.e. after its input became computable, and then its output is computable too
  (computability is closed under the chain steps and the key map; a top never leaves S). Every other point is
  answered by R or by H at a non-owner point: independent uniform values whatever the owner's values are. A
  non-owner Hc input X whose member kappa equals a hidden owner key is answered by R(X) until that key becomes
  computable and by H(X) afterwards, while an X without such a field is answered by H(X) throughout: before the
  key becomes computable both are one fixed uniform value, so the difference shows only after the key is no
  longer hidden. The owner's published values (F, G, leaves, commitments, released pairs) are separate values
  of Q1. So the G-run state before call k is a function of randomness independent of the values hidden at t_k
  and of the values already computable, and the values hidden at t_k are uniform given it (lazy sampling: sample
  each owner value when it becomes computable). An input x is in S(t_k) only if one of its fields equals a
  hidden value at that field's tweak: at most m candidates for a chain point, a top or a key input (the input
  names (sigma, pos) or (sigma, e)), and at most 64 m for an Hc input. So Pr[x in S(t_k)] <= 64 m 2^-n = eps_S
  for every x, and measuring call k's input gives an element of S(t_k) with probability at most eps_S. Hence
  2 sum_k ||Pi_k phi_k|| <= 2 Q sqrt(eps_S). (`proof_e2_lemmas.py` HYB checks this average on the toy.)
- **Q3, the G-run (proved, Lemma S and the classical case analysis).** In the G-run, BAD and not Fork imply one
  of:
  - (a) *blind guess:* a classical output (a witness value) equals a value hidden at its output time. By
    Claim Q2.1 the output is independent of the hidden values: at most m 2^-n per value, at most Q values
    (convention), so 2 m Q 2^-n for f and g together, conservatively.
  - (b) *chain second preimage:* a call at a non-owner chain point (x, sigma, pos) returns the owner value at
    its tweak. Non-owner chain points are never in S, so G = H there; T(x) is the at most m owner values at that
    tweak, independent of H at non-owner points (Q1). Lemma S with every point open from the start and
    lambda = m 2^-n: 8 (Q + 1)^2 m 2^-n. This is the term revision 1 lacked (finding 1): after a release of epoch
    e, one preimage of the released g at the next position, with f one step forward, opens epoch e + 1, which is
    still open at the release (`proof_e2_lemmas.py` PRE: every value found verifies).
  - (c) *record hit (case B1):* a classical call at a non-owner Hc input X whose owner keys are all computable
    returns an element of T(X) (Lemma C's sets). X's part opens when the last of its owner keys becomes
    computable; before that G answers with R, so H on that part is untouched; T(X) is fixed by then because
    every tau_g of X's members has passed. Lemma S with lambda = 64 N_e 2^-320: 8 (Q + 1)^2 64 N_e 2^-320.
  - (d) *tree:* a call at a non-owner TapLeaf or TapBranch input returns an owner node value (fixed by Q1).
    Lemma S with lambda = N_T 2^-256: 8 (Q + 1)^2 N_T 2^-256.
  - (e) *intent collision (case A1, BAD(ii)):* two different templates with one intent, one of them possibly the
    owner's (count the owner's N_I classical evaluations as calls): at most C_Z (Q + N_I + 1)^3 2^-512.
  - (f) *a forgery against a leaf under B*, which is BAD(iii) and is counted separately as Adv_fb^Q in the real
    run (those oracles are never in S).

  Outside (a) to (e), the witness values are the owner's (by (b)) and were computable when output (by (a));
  case A and case B of Theorem 1 then run unchanged on the classical transcript of the G-run, with B1 now
  being (c). Every step there is classical. No rewinding, measurement of the adversary's state, or extraction
  is used.

Combining: Pr[BAD and not Fork] <= Adv_fb^Q + Pr[E_salt] + Pr[E_coll] + (sqrt(eps_G) + 2 Q sqrt(eps_S))^2. QED.

**Refinement, not used in the figures.** If calls to Hc are counted separately (Q_c of them), the hiding term is
2 sqrt(m 2^-n) (Q - Q_c + 8 Q_c).

**Values** (`proof_e2_bounds.out` 6).

| | n = 256 (n_v = 32) | n = 320 (n_v = 40) |
|---|---|---|
| eps_S | 2^-249 | 2^-313 |
| hiding term alone reaches 1 at | 2^123.5 | 2^155.5 |
| chain second preimage alone | 2^126.0 | 2^158.0 |
| record term alone | 2^145.6 | 2^145.6 |
| **E2's own terms together** | **2^123.27** | **2^145.57** |
| with the inherited tree term at N_T = 2^32 | 2^110.5 | 2^110.5 |
| E2 total at Q = 2^64 | 2^-118.5 | 2^-163.1 |

32-byte record commitments would bring the record term to 2^113.6; 40 bytes is why the commitment has 40 bytes.

**Against the 128-bit target.**
- **n_v = 32: not met.** Certified 2^123.3 for E2's own terms; the best attack we know costs about 2^128
  (one Grover preimage of a 256-bit chain value). The gap is the constant of the hybrid (2 sqrt(64 m) = 2^4.5)
  and of Zhandry's bound. With 256-bit hidden values no sound bound of this shape reaches 2^128.
- **n_v = 40: met for E2's own terms.** Certified 2^145.6, set by the record term; the matching attack, a Grover
  search for a record collision, costs about 2^147. The cost of the profile is +4 vB per hash-path input (two
  chains) or +2 vB (single chain), and a Keccak-f permutation instead of a SHA-256 compression per chain step
  (section 8; validation time not measured).
- **Inherited, not met:** the P2MR tree term reaches order one at Q = 2^((253 - log2 N_T) / 2): 2^110.5 at
  N_T = 2^32, and below 2^128 for every N_T >= 1 under this bound. Meeting 128 bits there needs 48-byte programs
  (+16 vB per output), which BIP-360 would have to adopt; every 32-byte script-committed output has the same
  term. Seed guessing (W6) is excluded and inherited (section 9).

## 6. Theorem 2 (liveness: withholding and censorship only freeze)

**Theorem 2. Status: proved.** Assume, for one attempt by an owner group (one address, or a V7 group of
addresses with one P and tiers M_1 .. M_n; write M = max M_k):
- L1: an honest broadcaster (the owner itself or any honest relay) broadcasts the record at a tip t_0 with
  t_0 + 1 >= eP and t_0 + C <= (e + 1) P - 1, and the spend at release;
- L2 (inclusion): a transaction broadcast at tip t that stays valid at every height in (t, t + C] is in `C_inf`
  at a height <= t + C;
- L3: C <= P - M;
- L4: CP(M) for the signer's views; the transaction is otherwise valid (fee competitive, other inputs unspent,
  record space available).

Then the coins are spent in `C_inf` with the owner's intent (at a level <= the released one) by height
(e + 2) P - 1, except with probability eps_cl + Adv_fb.

*Proof.* The record lands in (t_0, t_0 + C], inside epoch e, and stays (CP). At tip t_1 = (e + 1) P + M - 1 the
signer releases every member (W2 holds for each, since M_k <= M). The spend is valid at every height of
(t_1, (e + 2) P - 1] (V4 for every member), which contains (t_1, t_1 + C] by L3, so L2 puts it in `C_inf` by
t_1 + C. Any earlier spend of a coin carries an authorised intent (Theorem 1). QED.
(`proof_e2_sim.py` S8 for one address, S9 for a same-P group with mixed tiers: the group spend is valid exactly
from (e + 1) P + max M_T to (e + 2) P - 1.)

**Why one P per group.** With different P the members' windows intersect only for records in the last P_small
blocks of a P_big epoch, and for 21 of the 41 allowed mixed pairs never (`proof_e2_lemmas.py` GRP,
`proof_e2_check.py` X4). Such a record would usually be a dead attempt from the start, so V7 forbids it.

**Freeze only.** Without L1 to L3 (a host that withholds, censorship longer than the window, the record pushed
into the next epoch), Theorem 1 still holds with no condition on censorship: the coin stays unspent, or is spent
with a released intent. The attempt dies at (e + 2) P - 1 (W5). A later attempt in an epoch above the released
counter uses a key that no earlier release reveals (Lemma K), so the host's knowledge gives nothing, and the
attempt succeeds once L1 to L4 hold for it. With signatures a censoring majority also freezes, so E2 matches
signatures here. The fallback leaf is always available. **Record space as a censorship vector:** R_max makes
record bytes scarce, so a fee-paying spammer without hash power can delay records by filling R_max in every
block of an epoch, about 65.5 kvB of witness-weight record bytes per block. That is a freeze, priced at those
fees, never a theft; L2 and L4 absorb it.

Windows W = P - M (`proof_e2_bounds.out` 8): 3 blocks at P = 6, M = 3; 124 at P = 144, M = 20; 44 at P = 144,
M = 100. A short window means more re-registrations under fee spikes (the ladder helps), never a loss.

**Estimate of the excluded event, not a theorem.** An attacker that learns the key at release must mine, after
the release, a block at a height of epoch e and then outrun the honest chain from at least M_T + 1 blocks
behind; pre-mining stops at height (e + 1) P - 2, because every later block of its fork must come after its
record. With Nakamoto's idealised race (no selfish mining, ties to the attacker) the success probability is about
(a / (1 - a))^(M_T + 1) for hash share a: 2.7e-3 at M_T = 6, a = 0.30; 1.5e-2 at M_T = 20, a = 0.45;
1.6e-9 at M_T = 100, a = 0.45 (`proof_e2_bounds.out` 7). **This estimate assumes W2's header rule.** Under it, an
eclipse must show the signer real-difficulty blocks that run at least M_T blocks ahead of the honest chain, a
race of the same kind; its exact price is not computed here. Without the rule an eclipse would be almost free.
Whether that price is acceptable is the economic question of `vault_record_fixes.md` 4.1, outside this note.

## 7. Specific threats (corollaries of Theorems 1 and 2)

- **Copied records.** A copy in the same epoch has the same commitment, hence the same intent: harmless. A copy
  in another epoch is checked with that epoch's key and epoch field, so it opens only through E_C. Front-running a
  record or delaying it into the next epoch is a freeze (W2 checks the epoch). Sim S6.
- **Withholding host.** The host is an adversary that learns the release: Theorem 1 applies (no theft), Theorem 2
  (freeze until the owner re-registers with another broadcaster). Sim S2 (two releases, every fork depth), S8.
- **Preimage of a released value.** After a release, a second preimage of the released g at the next position
  opens the next epoch while it is open (no reorg). It costs a 2^(n/2) Grover search at one tweak and is counted
  in Theorem 1-Q (term (b)) and classically in E_K.
- **Address reuse.** Coins at one address share keys and tier. A coin arriving after a release has records only in
  computable epochs, all of them sealed at the release (they are <= the released epoch), or in later epochs,
  whose keys are not computable: Theorem 1 covers it, with no maturity rule and no sweep window. The cost is W4:
  a release opens every owner record of that (address, epoch). Shared keys with per-coin waits would be unsafe
  (sim S5: depth 2 instead of 4); the tier rule fixes it.
- **Epoch-boundary races.** A record mined outside its keyed epoch is inert, because both kappa and e enter the
  commitment (sim S6). A reorg that moves the owner's record across the boundary invalidates the owner's spend
  (liveness only); an attacker record in epoch e after a release needs Fork. A spend outside
  [(e + 1) P + M_T, (e + 2) P - 1] is invalid. Releases at the window's edges are covered by Lemma T for every
  tip allowed by W2.
- **Multi-target over all coins.** Chain steps, keys and record members are tweaked by salt, position and
  epoch, so the hiding terms carry m <= 2, not N_A (`proof_e2_lemmas.py` K2 for chains, K3 for keys). Records
  carry 64 N_e per query (40 bytes absorb it). The tree term carries N_T and is inherited.
- **Groups.** One P per group (V7); each member is protected by its own tier; theft of a member needs a fork
  into its released epoch (sim S9).
- **Classical leaf in the tree.** Excluded by W7; with one, a discrete-log adversary spends the coin as soon as
  the leaf's key is exposed, whatever E2 does.
- **Eclipse with cheap headers.** Excluded by W2's header rule; without it, it would be the cheapest theft.
- **Record-space spam.** A freeze (section 6).
- **Pointer.** Absolute: one witness is valid at all P - M_T heights of the window (124 at P = 144, M_T = 20);
  the relative pointer of E2 was valid at one height (sim S7).

## 8. Parameter conditions

| Condition | Where used | Holds (`proof_e2_bounds.out` 1, 6) |
|---|---|---|
| Spend window inside epoch e + 1 (D = 1) | Lemma T, case A2 | by V4 |
| M_T <= P - 3 | non-empty window, Theorem 2 | 11 allowed (P, T) pairs |
| M(val) <= M_T | Fork depth >= M(val) + 1 | V2 |
| one P per group; window P - max M_T >= 3 | Theorem 2 for groups | V7; 3 to 44 blocks at the largest tier |
| 2P - 1 <= 288 | Lemma Ret | max 287 |
| (L - i) + q(i, j) <= S_max = 1,024 | validation budget | 1,024 and 1,021 |
| chain step: one SHA-256 compression (n_v = 32) or one Keccak-f (n_v = 40) | E2-D | 52 bytes <= 55; 66 bytes < 136 |
| 6,553 records per block < 2^16 | 2-byte ordinal | yes |
| commitment 40 bytes, 64 N_e <= 2^25.85 | Lemma C, Q3(c) | 2^145.6 |
| key input tweaked by (sigma, e) | E_k, Claim Q2.1 | 1.3, V6 |
| depth exactly 1, post-quantum leaves only under B | salt, Lemma M, BAD(iii) | V1, V5, W7 |
| salts unique per wallet, m <= 2 globally | Lemma K | wallet rule; N_A^3 2^-257 |
| W2 release window, checked view, header rule | Fork definition | wallet rule |
| seed >= 256 bits | assumption on secrets | W6 |
| C <= P - max M_T | Theorem 2 only | 3 to 141 blocks |
| n_v = 40 | 128-bit claim for E2's own terms | 2^145.6 |

Costs of the specified encoding (`proof_e2_bounds.out` 2, 3). n_v = 32: 68.25 vB per hash-path input (69.75 with
the ladder); single chain 60.25. n_v = 40: 72.25 (73.75 with the ladder); single chain 62.25. With records at
witness weight, batch 100, 1 input: 82.32 vB (+43.2 % over P2TR) at n_v = 32, 86.32 (+50.1 %) at n_v = 40;
1 input, 2 outputs: 178.8 vB (+16.1 %) and 182.8 (+18.7 %); single chain 170.8 and 172.8. Worst-case block,
n_v = 32: 14,652 hash-path inputs, 15.1 M SHA-256 compressions, 0.75 s at 50 ns and 3.0 s at 200 ns per
compression; n_v = 40: 13,840 inputs, 14.2 M Keccak-f permutations, 1.4 s at 100 ns and 5.7 s at 400 ns per
permutation (all per-call costs assumed, not measured). Hash-path lifetime: 43 days at P = 6 to 1,023 days at
P = 144 (Lambda = 1).

## 9. What this does and does not say

- It is a statement about the final chain under an explicit excluded event, Fork. It does not bound the
  probability of Fork; that depends on hash-rate distribution, the signer's header checks and incentives.
  Reorg theft is inherent to any signature-free reveal (Dryja: "reorgs can steal coins"); E2 moves it to "a fork
  into the closed epoch, at least M_T + 1 blocks deep". The price of an eclipse under W2's header rule is not
  computed.
- It covers exactly the design of section 1 (both value profiles, both chain variants). It does not cover E2 as
  written in `vault_record_fixes.md` (relative pointer, D > 1, SHAKE steps of 32 bytes with 2,048 steps,
  per-coin wait, no salt in members, untweaked keys), nor `spec.md`'s optional classical leaf; sim S3 and S5 and
  `proof_e2_check.py` X2 show three of those differences are exploitable.
- 128 bits: met for E2's own terms only at n_v = 40. Not met at n_v = 32 (2^123.3), not met for the inherited
  P2MR tree term (2^110.5 at 2^32 nodes).
- Seed guessing is excluded: with a 256-bit seed (W6) a single wallet is about as hard as a 2^128 Grover search,
  and the attack is multi-target over wallets (about 2^112 at 2^32 wallets). Every hierarchical wallet with a
  256-bit seed has this, whatever its output type; at n_v = 40 it is the weakest point of the key material.
- Nothing about the fallback leaves beyond their forgery advantage, about relay policy, pinning through
  children, fee markets, privacy (a spend links to its record and carrier), or implementation. The constant
  C_Z of the quantum collision bound is not tracked (the term is negligible for any C_Z <= 2^28).
- Not a proof that every constant-success attack needs a given number of operations: the bounds are upper bounds
  on success probability for a given number of oracle calls.

## 10. Prior work and credit

- **TESLA** (Perrig, Canetti, Tygar and Song, IEEE S&P 2000; RFC 4082): one-way key chains, keys tied to time
  intervals and disclosed after a delay, receivers accept only what provably arrived before disclosure. E2 is that
  condition with block height as the clock; the chain itself supplies the "arrived before" proof.
- **Guy Fawkes protocol** (Anderson, Bergadano, Crispo, Lee, Manifavas and Needham, 1998); Lamport hash chains
  (1981); PayWord (Rivest and Shamir, 1996).
- **FawkesCoin** (Bonneau and Miller, SPW 2014): commit-delay-reveal spending, attempt chains, reorg theft.
- **Ruffing** (bitcoin-dev, 2018): commitments keyed by the hidden key. **Dryja**, Lifeboat (2025): the
  commit/reveal index and "reorgs can steal coins". **DropKick** (conduition, 2026), **Wandersleb** (2025),
  **Habovstiak and Nagaev** (2025), **Ilie, Knottenbelt and Stewart** (2019, per-risk delays, close to the tiers).
- **Aronesty / simul** (Delving Bitcoin t/2168, 2025-12, and bitcoindev 2026-02) and **BIP-345** (O'Beirne and
  Sanders): moving the coin instead of recording; relevant to the sponsor question, not used here.
- **Two hash chains in opposite directions** so that a disclosed pair opens exactly one interval: a known
  key-management idea (dual or two-way hash chains for time-bound keys). We have not traced the first source and
  claim nothing for it.
- **Tools:** Bennett, Bernstein, Brassard and Vazirani (1997), the hybrid argument and Grover optimality;
  Unruh (2014, J. ACM 2015), one-way to hiding, whose hybrid form Lemma H follows; Ambainis, Hamburg and Unruh
  (CRYPTO 2019), semi-classical one-way to hiding, used in revision 1 and replaced here; Zhandry (CRYPTO 2012),
  the Bernoulli distinguishing bound behind Lemma S; Zhandry (QIC 2015), quantum collision bound; Hulsing,
  Rijneveld and Song (PKC 2016), tweaked hashing against multi-target attacks and the marked-search form of
  Zhandry's bound; Zhandry (CRYPTO 2019), compressed oracle, and Chung, Fehr, Huang and Liao (2021), per-query
  progress bounds, an alternative route suggested by the checker and not used; Garay, Kiayias and Leonardos
  (EUROCRYPT 2015), common prefix.
- **Project sources:** E2 is the design of `vault_record_fixes.md` section 3; E2-P, E2-S, E2-D and self-carry are
  from `vault_redteam.md`; the shared-key point across coin values is an external reviewer's; the findings
  fixed in revision 2 are from `PROOF-E2-CHECK.md`.

New here, to our knowledge: the written proof for this exact profile, the consensus conditions it needs (D = 1,
the address-bound tier, tweaked keys, one P per group) with counterexamples or checks showing each is needed,
the tweaked record members, and the staged form of the marked-search bound (Lemma S), which is a direct
consequence of Zhandry's bound.

## 11. Checks run

- `proof_e2_sim.py`, 26 of 26: real hashes at the specified sizes, toy heights, both value profiles. S1: one
  release, 453 cases per key schedule and profile, theft iff the fork reaches the released epoch, 0 mismatches.
  S2: two releases with an abandoned record between, 221 cases each, 0 mismatches. S3: a two-epoch window lets a
  later release revive an abandoned record with no reorg. S4: releasing before the epoch closes lets a
  withholding host steal with no reorg. S5: per-coin waits at a reused address: stolen at fork depth 2 instead of
  4; with the address tier, depth 4. S6: copies, boundary, ladder. S7: pointer. S8: liveness iff the spend lands
  inside the window, re-registration works, a withheld release gives no later key. S9: a same-P group with mixed
  tiers (256 cases: valid exactly from (e + 1) P + max M_T, theft iff the fork reaches the released epoch) and a
  mixed-P group rejected (it would be valid without V7's rule). The simulated adversary uses single-member
  records of its own and the owner's records; it does not attempt hash events or group records of its own.
- `proof_e2_lemmas.py`, 11 of 11: K1 (1,356 release sets, closed forms exact), K2 (tweaks remove the N factor
  for chain steps), T (39,468 cases), C (search rate within q N_e 2^-n), RET (287), RUIN (gambler's ruin against
  simulation), K3 (key tweak: 0.985 untweaked against 0.040 tweaked at toy size), PRE (chain second preimage:
  rate about q m 2^-n, every value found verifies for the next, open epoch), HYB (Lemma H on a statevector, 240
  instances, and Claim Q2.1's average), SRCH (Grover under Lemma S's bound), GRP (group windows).
- `proof_e2_bounds.py`: every number in sections 4 to 8 for both profiles; output in `proof_e2_bounds.out`.
- The checker's `proof_e2_check.py` still passes 5 of 5; its X5 recomputes revision 1's figures, several of
  which revision 2 replaces (section 13).

The scripts check toy versions and arithmetic. HYB and SRCH check instances of Lemmas H and S, not the lemmas
themselves; no script checks the probabilistic arguments in general.

## 12. Status per claim

| Claim | Status |
|---|---|
| Lemma K (computable set, independence, classical hiding) | proved |
| Lemma T (timing, needs D = 1) | proved; necessity shown by counterexample |
| Lemmas C, M, I, Ret | proved |
| Theorem 1, classical ROM, bound eps_cl | proved (AI-written, checked once by an AI agent, unreviewed by humans) |
| Lemma H (adaptive hybrid) | proved (revision 2, not rechecked) |
| Lemma S (staged marked search) | proved from Zhandry 2012 (revision 2, not rechecked) |
| Claim Q2.1 (G-run independent of hidden values) | proved, prose argument (revision 2, not rechecked) |
| Theorem 1-Q, QROM | proved (revision 2, not rechecked) |
| Theorem 2, liveness, freeze-only, groups | proved under L1 to L4 |
| Sealing, D = 1, address tier, key tweak, one P per group are each necessary | shown by explicit attacks or checks |
| 128-bit post-quantum, E2's own terms, n_v = 40 | met: certified 2^145.6 |
| 128-bit post-quantum, E2's own terms, n_v = 32 | **not met**: certified 2^123.3, best attack about 2^128 |
| 128-bit for the inherited P2MR tree term | not met at 2^32 nodes (2^110.5); needs 48-byte programs |
| Seed guessing (W6) | excluded; inherited by every hierarchical wallet |
| Probability of Fork, price of an eclipse under W2 | not bounded; idealised reorg estimate only |
| Single-chain variant | covered by the same proof (key tweaked); saves n_v / 4 vB |

Open: a recheck of revision 2 (Lemmas H and S, Claim Q2.1 in particular); choose n_v (40 for the 128-bit claim)
and measure chain-step speed for both profiles; price the eclipse under W2's header rule and specify the
signer's header proof and PSBT fields; decide two chains against one; the inherited P2MR term (BIP-360).

## 13. Revision (findings of `PROOF-E2-CHECK.md`)

| # | Finding (severity) | What was done |
|---|---|---|
| 1 | QROM: no term for a second preimage of a chain value (error) | **Fixed.** Term 8 (Q + 1)^2 m 2^-n in eps_G, from Lemma S (Q3(b)). "Best attack" sentences rewritten (sections 0, 5, 7). Check PRE. |
| 2 | Single-chain variant not covered: untweaked key (error) | **Fixed.** Key input `sigma || le24(e) || f || g` in both variants (1.3, V6); E_k = m q_k 2^-n. Sim rerun for both variants and both profiles; check K3. |
| 3 | Lemma C: target sets from up to 64 views (gap) | **Fixed.** rho_g is the earliest release of an epoch >= e; T(X) is the union over members; bound 64 q_c N_e 2^-320 (2^-166.2 at 2^128); QROM lambda = 64 N_e 2^-320 (2^145.6). Case B now splits on agreement at h_r, as finding 19 noted. |
| 4 | Rest of the tree unspecified; classical leaf allowed by `spec.md` (gap) | **Fixed.** Tree fixed in 1.3, rule W7 (post-quantum leaves only), BAD(iii) and Theorem 1 restated; a classical leaf is out of scope. |
| 5 | Two definitions of the salt (unclear) | **Fixed.** Depth exactly 1 (V1, V5); sigma is the first 16 bytes of the only path node B. |
| 6 | 128 bits not met for E2's own terms (gap) | **Fixed in wording, and addressed by a parameter.** n_v = 32 is stated as "not met" (2^123.3); the new profile n_v = 40 meets it for E2's own terms (2^145.6) at +4 vB per input and a Keccak-f per step. The inherited tree term and the seed stay below 128 bits and are labelled so. |
| 7 | Step Q2 a sketch, with two missing parts (gap) | **Fixed.** Part (a): Lemma H, the plain hybrid, which holds for sets that change per call. Part (b): Claim Q2.1 bounds each call's hit probability in the G-run directly, so AHU's search bound is not needed. The searches (records, second preimages, tree) are Lemma S. Theorem 1-Q is now marked proved, with the note that this revision is unchecked. |
| 8 | BAD(ii) undefined with the fee ladder (unclear) | **Fixed.** tx_o(I, j) defined in 1.4; BAD(ii) and case A1 use it. |
| 9 | Eclipse branch of Fork has no price (gap) | **Fixed in the rule, price left open.** W2 header rule (real difficulty from a recent checkpoint); section 6 estimate marked conditional on it; eclipse price listed as open. |
| 10 | Mixed-P groups usually have no common window (gap) | **Fixed.** V7 requires one P per group; Theorem 2 extended to groups (window P - max M_T); sim S9 rewritten; check GRP. |
| 11 | Spec allows 12-word seeds (gap) | **Fixed.** W6: at least 256-bit seeds; the seed term is named as excluded and inherited (sections 3, 9). |
| 12 | Notation g_0' (unclear) | **Fixed.** g_key' in V5 and V6. |
| 13 | Differences from the sources not listed (unclear) | **Fixed.** Rows for the Lambda set, the pcode without D, S_max and the halved lifetime, domain names, ladder field sizes, and the revision-2 changes (1.7). |
| 14 | Summary drops a term; (1 + o(1)) (unclear) | **Fixed.** Section 0 gives eps_cl in full; c_F made explicit in Lemma K. |
| 15 | Q1 not exact under collisions (unclear) | **Fixed.** Pr[E_coll] <= (N_A (2L + Lambda L + 2))^2 2^-(n+1) added (2^-153.8 at n = 256). |
| 16 | R_max as a censorship vector (unclear) | **Fixed.** Named in sections 6 and 7: a freeze priced at the record fees. |
| 17 | Lemma K for two chains (ok) | No change needed. |
| 18 | Lemma T, A2, B2, F1 (ok, one precision) | Precision adopted: rho_2 precedes the first output of the witness (tau_w). |
| 19 | Case split of Theorem 1 (ok, one remark) | Remark adopted: B1 uses only agreement at h_r. |
| 20 | Theorem 2 arithmetic (ok) | No change needed. |
| 21 | Numbers (ok) | Several numbers change with the fixes (classical records 2^-166.2, intents 2^-257, QROM crossing 2^123.27 at n = 256); all regenerated in `proof_e2_bounds.out`. |
| 22 | Tools cited (ok) | Tools updated: AHU no longer used in a step; the hybrid (BBBV, Unruh), Zhandry 2012 and 2015 cited where used. |
| 23 | Simulator scope (ok, remark) | Left as is and stated in section 11: the simulated adversary does not try hash events or its own group records. |

Nothing was disputed. One change goes beyond the checker's text: the hiding constant is 2 Q rather than
4 (Q + 1), because Lemma H replaces the semi-classical lemma; with the checker's own corrections and the old
constant the n = 256 crossing would be 2^122.38 (`proof_e2_bounds.out` 6), with the new constant it is 2^123.27.
