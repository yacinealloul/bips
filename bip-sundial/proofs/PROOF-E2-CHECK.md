# Independent check of PROOF-E2.md (sealed epochs)

Status: written by an AI agent acting as checker, on 2026-12-05. **No human has reviewed PROOF-E2.md or this
check.** I read PROOF-E2.md line by line, the design sources it names (`vault_record_fixes.md` 3 and 4.1,
`vault_redteam.md` E2-P, E2-S, E2-D, `spec.md` 4.1, 7.1 to 7.3, 8.2, 10.1), and the three scripts, and reran
them.

**Count: 2 errors, 7 gaps, 7 unclear, 7 ok (23 findings).** Neither error breaks the two-chain design or Theorem 1 (classical).
Error 1 is a missing step and term in Theorem 1-Q. The term matches a real 2^128 attack, but the stated number
barely moves (2^122.5 becomes 2^122.4). Error 2 is the claim that the single-chain variant is covered by the same
proof: as specified, it is not.

## Reruns

| Script | Result |
|---|---|
| `python3 -I proof_e2_sim.py` | 21 of 21, as claimed (0.14 s) |
| `python3 -I proof_e2_lemmas.py` | 6 of 6, as claimed |
| `python3 -I proof_e2_bounds.py` | output identical, byte for byte, to `proof_e2_bounds.out` |
| `python3 -I proof_e2_check.py` (mine) | 5 of 5; output in `proof_e2_check.out` |

`proof_e2_check.py` contains X1 (the next-epoch preimage attack on toy 16-bit chain values), X2 (an untweaked key
input against a tweaked one), X3 (the bounds with my corrections), X4 (mixed-P spend windows over all 41 allowed
pairs) and X5 (14 numbers from the note, recomputed).

## Findings

### 1. Theorem 1-Q, step Q3 and eps_G (section 5): a Grover term is missing. Severity: **error**

- **What is wrong.** The classical event E_K has two clauses: (1) a query lands on a hidden chain value, and
  (2) a query *returns* an owner chain value from a different input, which is a second preimage. In the quantum
  proof, the O2H set S(t) covers clause 1 only. Q3 bounds blind guesses of hidden values (2 m Q 2^-256), but
  nothing bounds a quantum search for another preimage of a public or released chain value. That search is not a
  query to S, so O2H does not catch it.
- **The attack is real (X1).** Let the owner release epoch e at tip t in [(e+1)P + M_T - 1, (e+2)P - 2].
  - f_{i+1} is one forward step from the released f_i.
  - Any preimage x of the released g_{q(i,0)} at tweak (sigma, q(i,0) + 1) passes V5 for epoch index i + 1.
  - The attacker then sets kappa' = Hk(f_{i+1} || x). Epoch e + 1 is **still open** at the release, so the
    attacker puts its own record there and spends in epoch e + 2's window.
  - This needs no reorg and no guess of the owner's intent. It reaches coins still at the address: a withheld
    attempt, or address reuse.
  - Cost: one 256-bit preimage at one tweak, so Grover needs about 2^128. In the toy, an exhaustive search over
    2^16 values found 3 preimages, and one that is not the owner's value passes verification.
- **Exact fix.**
  - Add to eps_G the marked-search term `8 (Q + 1)^2 m 2^-256`. Each chain-step input (x, sigma, pos) is marked
    if its output equals the owner chain value at that tweak. Since the tweak names at most m owner values, an
    input is marked with probability at most m 2^-256, independently across inputs (by Q1). Cite Hulsing,
    Rijneveld and Song, as for the other terms.
  - New crossing (X3): 2^122.38 instead of 2^122.50. On its own, the term reaches order one at 2^126.
  - Rewrite the "best attack" sentence in sections 0 and 5 as: "a preimage of a released chain value at the
    next position (about 2^128 Grover iterations, no intent needed), or Grover on kappa against a published
    record when the intent is guessable."

### 2. Single-chain variant "covered by the same proof" (1.7, last paragraph; section 12; author summary 10). Severity: **error**

- **What is wrong.** In the single-chain variant, kappa = SH("SE2/key", g_{q(i,0)}, 32). The key input is not
  tweaked.
  - The bound for E_k, q_k (2^-256 + N_A L 2^-512), rests on "a fixed f equals at most one owner value": in the
    two-chain design, the known f fixes (alpha, i).
  - With g alone, one key query lands on *some* owner's hidden g with probability up to N_A Lambda L 2^-256.
    X2 shows the N factor appears exactly: 0.985 against 0.072 at toy size.
  - Classically, E_k becomes q_k N_A Lambda L 2^-256, which is 2^-78 at q = 2^128 with N_A = 2^40.
  - In the QROM, eps_S is at least N_A Lambda L 2^-256, about 2^-206, so the square-root form reaches order one
    at **Q = 2^101** (X3).
- **Whether this is an attack.** Probably not in practice: kappas are never published untweaked, so the
  attacker cannot tell which address a hit belongs to without tweaked queries. But the proof as written does not
  cover the variant.
- **Exact fix.**
  - Tweak the key in both variants, at no on-chain cost:
    `kappa_{alpha,i} = SH("SE2/key", sigma || le24(e) || f_i || g_{q(i,0)}, 32)` (two chains) and
    `SH("SE2/key", sigma || le24(e) || g_{q(i,0)}, 32)` (single chain).
  - Bound E_k by m q_k 2^-256.
  - Only then does "two chains add no security in this model" become true. Update 1.3, V6, section 12 and the
    sim.

### 3. Lemma C, Theorem 1 case B1, eps_cl and eps_G: the record target set is not N_e per query. Severity: **gap**

- **What is wrong.** E_C is defined as "for some release rho_g ... found in V(tau_g)'s blocks".
  - One Hc query has up to 64 member fields. Each field may belong to a different address with its own
    releases, and so to a different view V(tau_g).
  - For one address, several releases with e2 >= e give several views.
  - The union of these target sets is not bounded by N_e until Fork is excluded, and Fork is excluded only
    later.
- **Exact fix.**
  - In case B, fix rho_g as the *earliest* release at alpha with e2 >= e. A later release cannot make
    (alpha, e) computable sooner.
  - Define E_C with that view, one view per member field.
  - Bound: `64 q_c N_e 2^-320`, which is 2^-166.2 at q = 2^128 (the note says 2^-172.2).
  - In Theorem 1-Q, use lambda = 64 N_e 2^-320; the record term then reaches order one at 2^145.6, not 2^148.6.
  - Optional tightening: the allowed P values nest (6 | 12 | 36 | 144), so with one shared view the union over
    members is the commitments of one P = 144 epoch. That needs the view argument done first.

### 4. Section 1.3 and BAD(iii): the rest of the P2MR tree is not specified. Severity: **gap**

- **What is wrong.** Section 1.3 fixes only the hash-path leaf and says the sibling is "the fallback subtree".
  The design sources allow more in that subtree:
  - `spec.md` 4.1 allows `B = Branch(L_fallback, L_optional)`.
  - `spec.md` 8.2 recommends the optional BIP-342 Schnorr leaf for wallets that want no wait before Q-day.
- **Why it matters.** Against the model's adversary, which breaks discrete logarithms, that leaf is spendable
  as soon as its key is exposed: by any earlier spend through it at the same address, or from the mempool when
  it is used. Adv_fb is defined only as the forgery advantage against "the fallback signature leaf", so the
  bound silently assumes the classical leaf is absent.
- **Exact fix.** Add to 1.3:
  `root = Branch(TapLeaf(0xC6, S_alpha), B)`, where every leaf under B is a post-quantum signature leaf
  (WOTS+ 0xC8 or Anchor 0xC4). Then state in Theorem 1:
  "a tree containing a classical leaf is outside the theorem (Adv = 1 once its key is exposed)".

### 5. Section 1.3 against V5: two definitions of the salt. Severity: **unclear**

- **What is wrong.** Section 1.3 defines sigma as the first 16 bytes of the *depth-1 sibling*. V5 takes it from
  the *first path node*, which is the leaf's own sibling. The two agree only when the leaf sits at depth 1.
- **Consequence.** At depth 2 or more, an owner following 1.3 fails V5. That costs liveness, not safety.
- **Exact fix.** In V5 require "depth exactly 1". Or define sigma in both places as the first path node of the
  control block, and say the wallet computes it the same way.

### 6. Sections 0, 5 and 12: the 128-bit post-quantum target is not met for E2's own terms. Severity: **gap**

- **What is wrong.** The note certifies order one at Q = 2^122.5 (2^122.4 after finding 1), and that rests on
  the sketched step Q2. The status line calls this "attack cost 2^128; certified 2^122.5 (constant gap)". The
  task's requirement is >= 128-bit for the recommended parameters, which is not met.
- **Why it cannot be met as designed.** The hidden values are 256-bit SHA-256 outputs, the largest that one
  compression per step allows. A 256-bit preimage is about 2^128 by Grover, so any sound bound with constants
  lands slightly below 2^128.
- **Exact fix.** In sections 0 and 12, write "not met: certified 2^122.4 for E2's terms (sketch), attack about
  2^128; 128 bits up to a constant factor is the best possible with 256-bit chain values". Keep the separate
  "not met" line for the P2MR tree term (2^110.5).
- **If a strict 128 is wanted.** Use chain values longer than 256 bits, for example SHAKE256 steps with 40-byte
  values. That gives up the one-compression step of E2-D, so it is a design trade-off.

### 7. Q2 (one-way-to-hiding for a hidden set that shrinks): sketch, correctly labelled. Severity: **gap**

- **What is wrong.** The labelling is right, but the open step has two parts, and the note names only the first.
  - (a) The AHU Theorem 1 hybrid with S_k fixed by the classical history before query k.
  - (b) The AHU Theorem 2 search bound 4 Q eps when the history reveals elements of S over time. This needs the
    remaining hidden values to be independent of everything revealed. Q1 gives that only in the G world, and
    only because G is fresh on S.
- **Exact fix.**
  - Write (a) and (b) as a lemma: for adaptively shrinking S_k, with Pr[x in S_k | history before k] <= eps
    for all x and k, Pr[Find] <= 4 Q eps.
  - Or bypass O2H with a compressed-oracle argument (Zhandry 2019). The bad event would be "the database holds
    an input that is a not-yet-released owner chain point, or an output equal to an owner chain value at its
    tweak". Per-query progress bounds in the style of Chung, Fehr, Huang and Liao (2021) give O(Q^2 m 2^-256).
    This also covers finding 1 in one place.
  - Until then, the 2^122.4 figure stays conditional.

### 8. Section 2.4, BAD(ii), against the fee ladder. Severity: **unclear**

- **What is wrong.** "tx differs from the owner's transaction outside the witness" is undefined once a level
  j_rel is released. Levels 0..j_rel are authorised, and each one is a different transaction: output u is
  v_u0 - j s. Read literally, a third party's lower-level rebuild, which section 4 calls harmless, is BAD.
- **Exact fix.** Define tx_o(I, j) as the unique transaction whose template is I, at level j. Change BAD(ii) to:
  "I(tx) = I for an authorised (I, j(tx)) but tx != tx_o(I, j(tx))". Case A1 then reads "tx = tx_o(I_o, j)
  unless E_I".

### 9. W2, sections 2.2 and 6: the eclipse branch of Fork has no price. Severity: **gap**

- **What is wrong.** Fork includes "a signer shown a false chain". The estimate (a/(1-a))^(M_T+1) prices only a
  reorg.
- **The attack.** If W2's "headers at minimum work from a checkpoint" accepts headers below the network's real
  difficulty, a host can show the signer cheap headers that close epoch e while the real epoch e is still open.
  On the release, the attacker places its own record in the real epoch e and spends. No real reorg is needed,
  at a cost far below the estimate.
- **What is fine.** With real-difficulty headers, the host must out-mine the network over about P + M_T
  blocks, which is a race at least as hard as the reorg.
- **Exact fix.** In W2, require each header to meet the difficulty the retarget rules allow from the checkpoint,
  with no allowance below it. Say in section 6 that the estimate assumes this. Keep "specify the signer's header
  proof" open, and mark the Fork estimate as conditional on it.

### 10. Theorem 2 against V7 (mixed-P and mixed-tier groups): liveness of groups. Severity: **gap**

- **What is wrong.** Theorem 2 is stated for one address. A group spend must fall in the **intersection** of
  its members' windows, and W2 must hold for every member at the same tau.
- **X4, over the 41 pairs of allowed (P, M_T) with different P.**
  - 21 pairs never have a common window, for example P = 6 (M 3) with P = 144 (M 20).
  - The others have one only for records in the last P_small blocks of a P_big epoch: a fraction
    P_small / P_big of record heights, at most 1/2.
  - So a mixed-P group record is usually a dead attempt from the start.
- **What still holds.** The note's sim S9 (P = 3 and 4, which do not nest) shows safety. That is right, but it
  says nothing about liveness under the real parameter set.
- **Exact fix.** Either forbid mixed P in a group by consensus, so that S9 is no longer needed, or add a wallet
  rule and a Theorem 2 condition: the window is the intersection of the members' windows, it must be nonempty,
  and C must not exceed its length. For a group with one P and mixed tiers, the window starts at the largest M_T.

### 11. Section 3, "Assumption on secrets", against `spec.md` 10.1: seed entropy. Severity: **gap**

- **What is wrong.** The note assumes a 256-bit seed. `spec.md` 10.1 says "seed (BIP-39 or similar)", and a
  12-word BIP-39 mnemonic carries 128 bits. Every address secret then falls to Grover in about 2^64, and the
  attack is multi-target over wallets.
- **Exact fix.** Add to 1.6: "W6: the wallet seed has at least 256 bits of entropy (24 BIP-39 words)". Name it
  in section 9.

### 12. V5 notation. Severity: **unclear**

- **What is wrong.** V5 writes "g_0' = the value after j steps", but g_0 is already G, the bottom of the chain.
  The value meant is g'_{q(i,0)}.
- **Exact fix.** Rename it g_key' in V5 and V6.

### 13. Section 1.7 against the sources: some differences are not listed. Severity: **unclear**

- **What is wrong.** These changes from `vault_record_fixes.md` 3.2 have no row in the 1.7 table:
  - Lambda is in {1, 4}, not {1, 2, 4, 16}.
  - The D options of the pcode are gone; the table lists D = 1 but not that the pcode no longer encodes D.
  - S_max is 1,024 instead of 2,048. This halves the hash-path lifetime, for example 43 days instead of 85 at
    P = 6 with Lambda = 1.
  - The record domain is renamed ("SE2/rec" for "SE/rec").
  - The witness carries j explicitly (row 8), so the ladder search is gone.
- **What does match.** The encodings of u (1 byte) and s (4 bytes) follow E2, not `spec.md` 7.2 (2 and 8
  bytes), and the ladder direction matches `spec.md` 7.3.
- **Exact fix.** Add a row each for the Lambda set, the pcode layout and the S_max lifetime trade-off.

### 14. Author summary item 3 and Theorem 1: small omissions. Severity: **unclear**

- **What is wrong.** The summary's bound drops the q_k N_A L 2^-512 term that the note keeps. Theorem 1 also
  drops Lemma K's (1 + o(1)).
- **Exact fix.** Copy eps_cl verbatim into the summary. Replace (1 + o(1)) by an explicit factor, for example
  `1 + 2^-200` when q_F + N_A S_max <= 2^56.

### 15. Q1, "this is the random-oracle distribution exactly". Severity: **unclear**

- **What is wrong.** Patching is exact only if the owner's inputs are pairwise distinct. Key inputs and
  same-salt chain points can collide, though with negligible probability.
- **Exact fix.** Say "up to a collision term at most (N_A (L + Lambda L + 2))^2 2^-257" and add that term to
  eps_G.

### 16. Record cap R_max as a censorship vector without hash power (sections 6, 7, 9). Severity: **unclear**

- **What is wrong.** A consensus cap of 262,144 record bytes per block makes record space scarce. A non-miner
  can push records out by outbidding, which costs about 65.5 kvB per block. Theorem 2's L2 absorbs this
  abstractly, but the note never names it. Safety is unaffected.
- **Exact fix.** Add one line to section 9 and to the threats list: "a fee-paying spammer can delay records by
  filling R_max; this is a freeze, priced at the cost of the record bytes per block of the epoch".

### 17. Lemma K (a), (b), and K (c) for the two-chain design. Severity: **ok**

Reachability and independence are correct. K1 checks them exhaustively. With two releases, the epochs between
them become computable, and the note says so. The two-chain hiding argument is correct, including the
key-input count (a known f fixes (alpha, i)). The only defects are findings 1 and 2.

### 18. Lemma T, cases A2 and B2, and F1. Severity: **ok**

- Every inequality holds: (e+2)P - 1 <= (e2+1)P - 1 <= t2 - M_T, and the record heights are
  <= (e2+1)P - 1 <= t - M_T.
- One precision would help in A2: take rho_2 as a release that precedes the *witness output*. Monotone
  computability then gives tau_2 <= tau_b.
- Remark: the "T" check in `proof_e2_lemmas.py` restates the same inequality. It is arithmetic, not
  independent evidence.

### 19. Theorem 1 case split. Severity: **ok**

A1, A2, B1 and B2 cover every hash-path spend. B1 follows from not-Fork alone; it does not need "created before
tau_g". Other leaves fall under E_T or the fallback, subject to finding 4. I found no attack on the two-chain
design that the classical theorem claims impossible. The cheapest one I found is finding 1's, and it sits inside
the classical E_K term.

### 20. Theorem 2 arithmetic. Severity: **ok**

- At t_1 = (e+1)P + M_T - 1, L3 gives t_1 + C <= (e+2)P - 1.
- CP(M_T) puts the record at the same (h_r, ord) in V and C_inf, since h_r <= t_1 - M_T.
- The re-registration claim holds for both key schedules.
- The sim's C (extra delay, <= P - M_T - 1) and the theorem's C (<= P - M_T) differ by one by definition. Both
  are right.

### 21. Numbers. Severity: **ok**

- All 14 numbers I recomputed match (X5): 68.25, 69.75 and 60.25 vB; 14,652 inputs; N_e = 943,632; 2^-120.9;
  2^-172.2; 2^110.5; 2^148.6; 2^122.5; the three catch-up values; 43 days.
- The value caps V_T match the 45 % hard bound in `vault_record_fixes.md` 4.1.
- The 11 allowed (P, T) pairs are right.
- 52 + 9 padding bytes <= 64 confirms one compression per step.

### 22. Tools cited in the QROM part. Severity: **ok**

- AHU (CRYPTO 2019) is used correctly: Theorem 1 in its square-root form with (q + 1), and Theorem 2 as
  Pr[Find] <= 4 q eps under independence.
- The marked-search bound 8 lambda (q + 1)^2 is Zhandry's, in the form Hulsing, Rijneveld and Song use, and is
  used correctly.
- The compressed oracle is honestly marked as not used.
- Modelling one SHA-256 compression under a fixed tag midstate as a random oracle is an explicit assumption and
  is stated as one.

### 23. Simulator scope. Severity: **ok** (remark)

- `proof_e2_sim.py` uses real hashes and matches the closed form.
- Its adversary tries only single-member records of its own, never group records. It does not implement V2.
  It never attempts hash events (by design), so it cannot find finding 1.
- The note's sentence "The scripts check toy versions and arithmetic" is accurate.

## What the author should change, in order

1. Tweak the key input with sigma and the epoch (finding 2). It is free, and it makes the single-chain variant
   provable.
2. Add the chain-preimage term to Theorem 1-Q and fix the "best attack" sentence (finding 1).
3. Fix the tree shape: post-quantum leaves only beside the hash-path leaf, at depth exactly 1 (findings 4, 5).
4. Fix rho_g as the earliest release and add the factor 64 to the record term (finding 3).
5. Say "not met (2^122.4, sketch)" for 128 bits (finding 6), and write the Q2 lemma or a compressed-oracle
   version (finding 7).
6. Add the wallet rules W2 (header difficulty floor) and W6 (256-bit seed), and a group-window rule or a ban on
   mixed P (findings 9, 10, 11).
7. Make the definition and notation fixes (findings 8, 12 to 16).
