# External review of PROOF-E2.md rev 8 + PROOF-E2-QROM.md rev 6 + PROOF-E2-E2E.md rev 2 (round 9, 2026-12-05)

Summary of an external reviewer's report, kept close to its wording.

**VERDICT 1, theorem's own terms: GO** "as a conditional proof draft for D40, n_v 40, including the single-chain AC row,
with the stated population budgets and fallback advantage left symbolic. I found no new blocking mathematical defect
in the repaired delayed-path core." Round-8 repair list closed for the concrete delayed-path model (items 1-11 all
judged correctly repaired). Recomputed: log2 B_E2(2^128) = -24.529242 (I), -16.530315 (II); log2 B(1) about -161 /
-137. Still conditional on premise R, population budgets, wallet rules, ROM, Fork exclusion, symbolic Adv_fb.

**VERDICT 2, end to end: NO-GO.** F3 estimate invalid (chosen-message collision attack), Lemma W needs local formal
repairs, recovery needs invariants, ledger conditional.

## Main-theorem remarks (small)

- N_A = sum of address caps assigned at setup (not addresses actually created/funded).
- Premise R discharge: state the root-domain independence used: condition on Der outputs and WOTS computations (domains
  separate from Leaf40); candidate fallback-leaf inputs (0xC8, P || R_fb) distinct -> independent uniform Leaf40
  outputs; duplicate rejection = sampling without replacement; union over setup-capped potential addresses. Avoid the
  general sentence (with shared/nested subtrees an input can contain an earlier root output, revealing an earlier salt).
- 632: valid and conservative (arXiv v3 general-domain argument, 24 C' = 64 pi^2 = 631.65...). But "27(q+2)^3/N only
  for domain <= 2x range" is wrong for the published 2015 version (Thm 7, section 3.2: enlarge range to KN, simulate
  the projection with one query and a uniform ancilla, K cancels). Fix the explanation; keep 632 as conservative.

## Lemma W (wallet) — right reduction, local repairs

- AHU 2019 Theorem 3 confirmed (reviewer obtained an author-hosted copy): arbitrary joint distributions of S, G, H, z;
  non-unitary oracle algorithm; |sqrt(P_left) - sqrt(P_right)| <= 2d sqrt(P_guess); P_guess defined in the G-run;
  d <= q_D by sequentialising. Factor 2 q_D legitimate.
- K0 right: hide both S_root (actual QW1/root(u_w, e_w) inputs) and all legal Der inputs with an honest (u_w, R_w):
  one hybrid covers all children, adaptive labels, public fallback values. The public 32-byte fallback seed P is not a
  256-bit secret intermediate.
- Repair 1: A_ent must require the source distribution independent of the random oracle, entropy stated against the
  adversary's initial side information, tweaks, other wallets' inputs (or conditional quantum min-entropy if
  correlated quantum side info allowed). Counterexample to entropy-only wording: source uniform over many preimages of
  a fixed R_0. "At least two sources" is policy, not a theorem.
- Repair 2: exact conditioning. With G_seed (distinctness), p = Pr[G_seed]: show p P_guess|G <= eps_seed and couple so
  p P_right|G <= P_ideal; multiply AHU by sqrt p; then P_real <= (sqrt(P_ideal) + 2 q_D sqrt(eps_seed))^2 + delta_seed.
- Repair 3: "independent of everything else in z" is false (z holds the full H). Restrict to adversary-visible state,
  masked oracle, relevant public randomness, non-QW1 domains. "For every event" too broad: state it for events preserved
  by the abstraction (BAD, not Fork) and show they qualify.
- Repair 4: charge delta_R <= N_T'^2 2^-257:
  P_real <= (sqrt(B_E2(Q) + delta_R + Adv_fb^Q) + 2Q sqrt(eps_seed))^2 + delta_seed.
  At s = k_in = 320: -23.973593 (I), -15.974477 (II) at Q = 2^128; max log2 B(Q)/Q about -151.974 / -137.
  Optional tightening: max instead of sum for root vs Der domains.

## F3 fallback — chosen-message collision attack (main new finding)

- d_o(T) = SH("QFB/msg", P || o || R_fb || I(T), 40) is a public deterministic 320-bit function once the leaf is
  disclosed. Attack: owner signs with o = 0, withheld/censored, attacker learns P, R_fb; d_1 public; build families
  T_g(x) (payment the owner approves, attacker-chosen payee script x) and T_b(y) (same coin, diverts value); find
  d_1(T_g(x)) = d_1(T_b(y)) by quantum collision/claw search, about 2^(320/3) = 2^106.7 evaluations (much memory);
  get the one signature under o = 1 on T_g, reuse on T_b. No fork, no OTS reuse, no 512-bit intent collision.
  So 2^-58.43 is not an upper bound; withdraw it.
- Repair (10 vB): unpredictable 40-byte signer randomiser R_o in the message hash (XMSS / RFC 8391 pattern), fixed
  message before revealing R_o, derived from the root under a distinct secret label with address candidate and OTS
  index (or a specified entropy source), included in the signature. Needs a randomised-target analysis; does not fix
  state recovery. F3 is a custom tweaked Winternitz/Merkle construction, not standard WOTS+.
- Costs (checked): l1 = 80, l2 = 3, l = 83; |sigma| = 3401; witness 3520 B; 921 vB.

| Fallback | Sig bytes | Input vB | 1-in/2-D40-out vB | Note |
|---|---|---|---|---|
| F3, w16 h2 | 3,401 | 921.00 | 1,033.50 | attacked |
| + 40-byte randomiser | 3,441 | 931.00 | 1,043.50 | preferred repair; proof needed |
| randomised w16 h0 | 3,360 | 910.75 | 1,023.25 | one OTS; CPFP not new signing |
| randomised w256 h2 | 1,801 | 521.00 | 633.50 | fewer bytes, much more hashing |
| sign full 64-byte I, w16 h2 | 5,321 | 1,401.00 | 1,513.50 | no 320-bit compression; 131 chains |
| sign full I, w256 h2 | 2,721 | 751.00 | 863.50 | 66 chains, more hashing |

- 1,276 Keccak-f is reproducible for fallback-specific work; caption must exclude hashing the template into I.
- FB2 mixes fail-closed with risk reduction. Safe choices: non-rollback signing state (durable update before release,
  clone protection; NIST SP 800-208 guidance), a separately committed stateless recovery path, or refusal after
  ambiguous recovery. A reserved recovery key bounds one recovery, not repeated restores.
- No ready proved hash-only stateless fallback near 3.4 kB at this target. Compact stateful + larger stateless
  recovery is sensible; SHRINCS explores it but targets category 1 and its proof is unfinished.

## ML-DSA corrections

- Stock keygen attack table mixes oracle calls with Grover iterations (a phase test costs ~2 hash calls per
  iteration; false rho preimages need full-key filtering). The exact one-key failure at 2^126.15 is not established;
  ideal single-mark gives p(Q) = sin^2(Q / 2^128) <= Q 2^-128. Keep the qualitative multi-target weakness; withdraw the
  exact one-key conclusion.
- F2 "no public test of K" is false for deterministic signing (rnd = 0^32): rho'' = H(K || rnd || mu), y =
  ExpandMask(rho'', kappa); guess K, enumerate kappa, rebuild y, test the challenge; recovered y exposes z - y = c s1.
  F2 needs a specified signing mode and nonce analysis.

## Ledger and Lemma IA

- IA credible route: define targets T*(X) from the actual immutable block bodies of the authenticated headers at
  release (not the checked view's record contents); record count still <= N_e, union <= 64 N_e; a false claimed owner
  inclusion only makes the owner's pointer fail. Must hold at every relevant release; needs actual valid block bodies
  fixed before release. Main proof still uses the checked view's contents: IA stays a sketch until rewritten; do not
  narrow Fork silently. "Only freezes" is intent safety: a false proof can still burn attempts/epochs/force fallback.
- Nakamoto: 67 / 203 reproduced for the Poisson estimate with z = M_T + 1, but section 5.3 wrongly calls it a fixed
  z-block deficit. Fixed deficit gives (q/p)^z; Poisson averages attacker progress. Label: "Nakamoto's Poisson
  confirmation estimate, evaluated with z = M_T + 1, for comparison only." Not an E2 requirement.
- 256-bit binding crossovers 2^118.5 / 2^114.5 correct as bound crossovers; a node second preimage does not give a
  valid alternate block body. Say the bound fails to certify the target; not a demonstrated attack. Replace "M_T + 1
  blocks at full difficulty" with "blocks satisfying the branch's consensus difficulty rules".

## New end-to-end gap: E2 recovery rebasing

Single chain: an old address with t, B, sigma, G has exposed some g_q, so g_1 is public. A restored wallet reusing the
same labels rebuilds t, B, sigma, G but picks a new e_0'; new program differs, yet kappa_new = H_key(sigma || le24(e_0')
|| g_1) is computable: attacker registers an intent while that epoch is open and spends normally. Not a counterexample
to the theorem (violates fresh-address premise) but the spec must forbid it: immutable creation descriptors, no
derivation-namespace reuse across recovery, never rebase an old chain to a new birth epoch, fail closed on ambiguous
restore (fresh root simplest). Including birth parameters in secret derivation could prevent it at no on-chain cost
but changes AC setup and needs a proof update.

## Priority order (reviewer)

1. Repair F3 message hashing and prove the signature construction; withdraw the current estimate.
2. Specify recovery for E2 and F3 (immutable descriptors, derivation non-reuse, durable signing state, clones, repeated
   restores).
3. Finish Lemma W (entropy model, projected conditioning, restricted claims, delta_R).
4. IA actual-record-target rewrite; keep explicit authenticated-ledger and common-prefix assumptions.
5. Implementation-level consensus spec and independent review (validation work, signer context checks, a carrier
   construction supporting the fee model; tie the 407 vB carrier to a spec).

190.82 vB (191.07 rounded) stays the weight model, not yet a full deployment cost.

## Reviewer's public status

"E2's D40 delayed path has an AI-reviewed conditional QROM proof draft meeting our stated 128-bit criterion;
end-to-end security remains unestablished, and the fallback and recovery specification require corrections."
(Public use: drop "AI-reviewed"; say "proof draft, under review".)
