# External review of PROOF-E2.md revision 2 (round 6, 2026-12-05)

Summary of an external reviewer's report, kept close to its wording. Verdict: "not yet a correct proof draft
establishing 128-bit post-quantum security, even for its stated model. Major revision." No efficient theft attack
was found on the corrected closed-window construction under the fork exclusion; the temporal case analysis
(Lemma K reachability, Lemma T, one-epoch spending window) is judged credible and should be kept.

## Blocking

1. **Witness incompatible with BIP-360 (section 1.5, V5).** The witness is [W, control] and V5 reconstructs
   S' = F' || G' || e0 || pcode, then checks TapLeaf(0xC6, S'). BIP-360 hashes the literal second-to-last witness
   element as the script and checks the Merkle root before any leaf-version rule; unknown leaf versions do not
   bypass the root check. So a BIP-360 node checks TapBranch(TapLeaf(0xC6, W), B), not (0xC6, S). "Old nodes see an
   unknown leaf version and accept" is wrong. Fix inside ordinary P2MR: transmit [A, S, control] (A = authorization
   data, S = the committed script with the anchors) and have the leaf semantics check the chain values against the
   anchors in S. Or keep reconstruction in a separately specified witness-program type (new witness version).
   This also corrects the smaller costs accepted in earlier rounds.
2. **Claim Q2.1 is false.** Counterexample: two hidden owner epoch keys a, b at different salts (same period and
   epoch allowed). Take non-owner two-member record-hash inputs (x, y) with candidate key x in a's member field and
   y in b's, correct tweaks and outpoints, two fixed intents (t in {0,1}). Before a's release the simulator answers
   R(...) unless x = a or y = b (then H); after a is computable but b is not, it answers H only when y = b. Query all
   (x, y, t) before the release, then (a, y, t) after; the column y whose both answers did not change is y = b
   (both R/R), every other column changes except with probability 2^-640 per pair. So b is identified while still
   "hidden"; the next query can contain b, giving hidden-set query mass about one instead of 64m 2^-n. Classical,
   so also a quantum counterexample. Costs about 2^(2n+1) queries, so it is NOT an efficient attack on E2 and does
   not by itself refute the final inequality; it refutes the intermediate independence claim and the proof that
   uses it, and Q3(a)'s blind-output argument, which relies on it. Root cause: a record input can contain several
   owner keys; opening one changes the masking pattern and leaks about another. Domain separation or one fixed R do
   not fix it; a permanent mask is not an immediate fix either (later verification against H-generated commitments
   must still be simulated). Required: a consistent adaptive-exposure or compressed-oracle argument, or a different
   simulator, that tracks correlations when one member of a multi-key input is exposed. Withdraw the 2^145.57 (and
   2^123.3) certification until then.
3. **Theorem 2 false as written (late release).** P = 6, M = 3, C = 3, epoch e: records at 6e..6e+5, valid spend
   heights 6e+9..6e+11; W2 permits release at any tip 6e+8..6e+10. Release at 6e+10: valid only in block 6e+11; omit
   it there and it expires. L1, L3 hold; L2 does not apply. The proof silently uses the earliest release. Fix: with
   M = max M_T and valid interval [(e+1)P + M, (e+2)P - 1], require release and broadcast at the earliest valid tip,
   or in general t_rel + C <= (e+2)P - 1; at the earliest release this is exactly C <= P - M.

## Major

4. **Classical marginal bounds invalid (Lemma K(c) and the key, record and top hiding bounds).** Example: an
   epoch-0 release makes f public; the adversary tests candidate address secrets t through f_top(t || sigma) = f,
   with probability about q 2^-n finds the real t, computes the hidden g through g_top, and makes one Step_g query at
   the genuine hidden point; so E_g occurs with probability about q 2^-n while its stated bound assumes otherwise.
   Fix: one chronological first-bad experiment; bound each category only when it is the first failure; one
   consistent sampling argument across all oracle types; recompute constants and denominators. Lemma K(c) also
   needs authenticated owner anchors as a premise (a tree collision is not a chain-hiding failure).
5. **Intent collisions omit owner-owner pairs.** The bound gives 0 for two owner templates although they collide
   with probability about N_I^2 2^-512. Add the term or narrow the event and prove it. Define tx_o(I, j) via the
   stored owner template, not "the unique transaction" (circular before excluding digest collisions).
6. **Tree generation collisions.** Lemma M counts non-owner tree-hash evaluations only. Add E_treeown (distinct owner
   tree-hash inputs with equal outputs), counting discarded generation candidates too, and prove the owner-versus-
   adversary hit term chronologically. About 2^-193, not driving the estimate, but a real accounting error. Q3(d)'s
   "owner tree targets fixed by Q1" is not established by Q1; specify adaptive tree generation.
7. **Group CP condition.** CP(max M_T) protects an atomic group release at the maximum delay but not earlier
   lower-delay disclosures relevant to a reused address. Assume agreement at every relevant disclosure, or restrict
   to fresh group attempts, or give a common-prefix condition covering earlier disclosures.
8. **Group conclusion overlooks authorized conflicting spends.** Either require every group input to stay unspent
   through the inclusion interval, or conclude "the group transaction confirms, or an authorized conflicting
   transaction consumes an input". The carrier transaction must also stay valid through the interval.
9. **Overall 128-bit claim fails at the 256-bit tree layer.** The tree term 8(Q+1)^2 N_T 2^-256 reaches one at
   2^110.5 for N_T = 2^32; arithmetic right; it is a bound crossover, not an exact attack cost, but a real generic
   multi-target quantum search exists (about sqrt(2^256 / N) queries over attacker-controlled openings against N
   eligible roots; P2MR's depth-zero rule makes the opening search direct). Crossover (b - log2 N_T - 3)/2:
   256 bits 2^110.5; 296 bits 2^130.5; 320 bits (40 bytes) 2^142.5; 384 bits 2^174.5. So 48 bytes is NOT needed and
   does not fit: SegWit programs are 2 to 40 bytes. Clean direction: a separately specified 40-byte witness program
   with 40-byte leaf and branch commitments throughout and explicit anchor verification; widening only the outer
   root is insufficient; fallback key commitments need their own analysis.

## Quantum pieces judged usable

- **Lemma H** substantially correct when the registers determining S_k are read-only controls during the call, the
  projector does not depend on the response register being modified, and adaptivity uses the same controlled
  circuits in all hybrids. The failure is the estimate of the hidden mass, not the changing set.
- **Lemma S** a defensible reduction to Zhandry 2012 Thm 7.2 once explicit hypotheses are stated: fixed disjoint
  partition independent of unopened values; no advice exposing an unopened restriction; pre-opening answers from an
  independent function; target family fixed at opening from information independent of that restriction and never
  changed; coherent simulation. No mandatory factor two (a one-call phase-query construction exists). Applying it to
  Q3(c) still requires proving those hypotheses for the actual simulator (honest owner calls, owner/non-owner input
  split, adaptive disclosure).
- **Q1** needs an unconditioned coupling: an auxiliary experiment with an independently sampled owner-value table,
  programmed consistently, coupled to the real one until a defined bad event; account for adversarial quantum
  queries before owner programming.
- **Constants.** Zhandry's collision theorem gives C (q+2)^3 / N; a conservative explicit form 216 (q+1)^3 / N is
  available. **Salt residual:** at the population implied by the note's salt figure the residual is about 2^-137,
  which dominates the advertised n_v = 40 "E2 total" 2^-163.1: include it or relabel the row "query-dependent terms
  only". State population budgets and salt-generation assumptions.

## Corrections

10. "Independent per-coin keys" overstates: the key formula has the address salt and epoch, not the outpoint.
    Accurate: address/epoch separation, address as disclosure unit, outpoint bound in the record. Two chains give
    single-release isolation; two releases can expose intermediate epochs, whose safety rests on closed windows.
11. Annex binding defeats stripping but makes self-carry a forward dependency: the current intent commits to the
    annex holding the next record, so the next record must be known before the current registration; fee-ladder
    variants change the parent txid and hence the child outpoint. Options: advance planning, per-variant child
    records, a later carrier, or a separately analysed unbound carry field.
12. Freeze-only is conditional: attempts expire at the end of the next epoch; retry only while valid epochs remain;
    finite chain lifetime can force fallback; a censoring majority can create the excluded Fork. The 288-block
    retention is compatible with the window (2P - 1 <= 287) but authorisations still expire. The eclipse paragraph
    overstates: real difficulty on the signer's branch does not prove the attacker is M blocks ahead.
13. Numerical totals, population assumptions and retries overstated: include salt residuals, state budgets, qualify
    finite lifetime, publish complete carrier accounting.

## Costs (n_v = 40, no ladder, batch-100 registration allowance 14.07 vB taken from the note, not certified)

Ordinary P2MR witness, two chains: authorization 85 + script 84 + control 33 bytes, 206 serialized -> 92.5 vB input;
single chain 126 bytes -> 72.5 vB. n_v 32 -> 40 inside P2MR: +8 vB (two chains), +4 vB (single). Ladder +1.5 vB per
transaction. Raw 40-byte commitment 10 vB.

| Construction | Spend input | + registration | 1-in/2-out total | vs 154 vB |
|---|---|---|---|---|
| P2TR key path | 57.50 | 57.50 | 154.00 | - |
| Ordinary P2MR, two chains | 92.50 | 106.57 | 203.07 | +31.9 % |
| Ordinary P2MR, single chain | 72.50 | 86.57 | 183.07 | +18.9 % |
| Dedicated reconstruction, 32-byte root, two chains | 72.25 | 86.32 | 182.82 | +18.7 % |
| Dedicated reconstruction, 32-byte root, single chain | 62.25 | 76.32 | 172.82 | +12.2 % |
| Dedicated reconstruction, 40-byte tree, two chains | 74.25 | 88.32 | 200.82 | +30.4 % |
| Dedicated reconstruction, 40-byte tree, single chain | 64.25 | 78.32 | 190.82 | +23.9 % |

Before per-transaction vsize rounding (e.g. last two become about 201.07 and 191.07). None of the dedicated rows is
implemented or proved.

## Suggested public status (reviewer's)

"E2 is a candidate signature-free, epoch-delayed Bitcoin spending design with a credible conditional safety
argument, but review has identified proof and integration defects, so we do not yet claim a 128-bit post-quantum
security proof."
