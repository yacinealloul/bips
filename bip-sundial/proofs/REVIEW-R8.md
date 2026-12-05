# External review of PROOF-E2.md rev 6 + PROOF-E2-QROM.md rev 4 (round 8, 2026-12-05)

Summary of an external reviewer's report, kept close to its wording.

**Verdict, for the theorem's own terms: "GO after the local corrections listed below."** "I found no remaining
fundamental counterexample to the main Good/Good' secrecy argument, the projected hybrid, or the repaired
staged-search applications. The displayed D40, n_v 40 bounds meet your stated per-query 128-bit criterion, including
the single-chain AC case. I would not mark the submitted pair literally correct as-is ... None presently appears to
require larger E2 values or a worse principal bound."

**End to end: not established.** "A 320-bit master secret is a good next choice, but the missing work includes the
wallet-KDF reduction, concrete fallback security, inner commitment widths, authenticated record inclusion, and
explicit ledger/network assumptions."

## Accepted

- Conditional exchangeability on Good is the right claim; the induction covers aliases, earlier hidden-set queries
  (read mask slots, not the terminal H_c slot), shared keys / overlapping records, adaptive disclosure, W10.
  Record invariant c = H_c(X_o) = W_c(X_o, r(X_o)) holds even if X_o was queried before the record existed.
- Good-projected hybrid correct: multiply the pointwise inequality by 1_Good(omega), L2 triangle inequality;
  mu_k^Good <= p_Good 64m/(N-Z+1) <= 64m/N; two-coordinate version for AC candidate leaves.
- Good' covers the round-7 candidate-key counterexample; log2 Pr[not Good'] about -189.0028 / -173.0028. Counter
  ranges sufficient. No extra multiplicity at window boundaries.
- Lemmas S' and D: withdrawal at w = t processed first, one-call construction, chain/record/tree searches, deferred
  leaf under D1-D5 all fine.
- G_det repairs the two-query example; exposed-label priority handles aliasing; overlap flag placed correctly;
  memoisation fine. Removing the classical factor L under W10 justified.
- W9 the right repair for salts.
- Theorem 2: unobservable L3 is the honest form; no assumption-free observable replacement exists (two executions
  with identical visible histories). Earliest release gives W + C <= P - M: P=6, M=3, C=3 allows W = 0; P=12 allows 6.
  A positive margin needs a larger epoch, stronger inclusion assumption, or a probabilistic network theorem
  Pr[h_b > h_view + W] <= eps_lead.
- Log-convexity endpoint argument exact. Figures reproduced: SP 140.4993/136.5000 (-24.9986/-17.0000), AC two chains
  140.4980/136.4999, AC single 140.2646/136.2652 (-24.5292/-16.5303); single-chain max log2 B(Q)/Q = -152.5292 (I),
  -137.0000 (II): meets -128.
- Costs unchanged: D40 input 64.25 vB; 1-in/2-out 190.82 vB (191.07 rounded). A longer seed adds no on-chain bytes.

## Local corrections (reviewer's table)

1. AC key-point argument (QROM 9.3) omits the case f_i hidden, g_{q(i,0)} exposed (i < i_0 after a release at i_0).
   Fix: symmetric argument (either component matching an exposed coordinate fixes the index; the remaining hidden
   one must match), or coarse mL/N per candidate-key query (dominated by 64mL/N, eps_S' unchanged).
2. Lemma L says "every register outside the owner's secret registers": too broad (private oracle tables, simulator
   randomness; e.g. c = H_c(X_K) correlates K with the full H_c table). Restrict to the public classical transcript,
   adversary-accessible quantum registers, and registers proved to be functions of that view; trace out private
   memory; state the factorisation for the adversary's state and query register (all Corollary P needs).
3. Classical salt cap: items 3, 4, 5 of main 4.2 use m = 2, only guaranteed outside B_salt, which is not in the stop
   set. Add a causal salt stop (stop when a third accepted address with the same salt appears; charge B_salt
   separately; bound other events on prefixes before it), or a capped analysis. Do not condition on the future
   event. (The QROM already halts on B_salt at setup.)
4. W10: say "still hidden under the formal exposure definition", not "not released" (public anchors F, G are
   allowed inputs to choices).
5. W9 presentation: prove the salt bound via the conditional probability of the next accepted salt (fresh root input
   uniform; duplicate rejection gives a small normalisation). For end to end, the distinct-root-input premise must be
   discharged (W6's entropy minimum alone does not prove different wallets cannot generate identical fallback data).
6. L1/L2 "valid at every height" fails after an ordinary early confirmation (replay invalid once its own inputs are
   spent). Fix: eligibility until first inclusion (at every relevant height, either already in the chain, or valid
   and fee-competitive for first inclusion against that prefix).
7. L5a must explicitly require the funding outputs to exist in the relevant final-chain prefixes. Counterexample
   under the natural reading: record confirmed in epoch e, funding tx seen in e+1, shallow fork after e removes it,
   no Fork_alpha, nobody consumes, spend cannot confirm.
8. Constant 216: the cited title is wrong. Correct source for Thm 7.3: Zhandry, "How to Construct Quantum Random
   Functions", ECCC Report 2012/140 (pi^2 (2q)^3 / (3N) < 27 q^3 / N). The 2015 collision reduction adds two
   verification queries: Pr[collision] <= 27 (q+2)^3 / N; 216 (q+2)^3 / N is looser and safe; for 216 (q+1)^3 / N use
   (q+2)^3 <= 8 (q+1)^3. Cite the results directly, not "the reviewer".
9. QROM section 6 still says a real multi-target search "matches" the 256-bit tree crossover: remove the exact match
   claim (N_T' includes discarded candidates), keep the generic vulnerability.
10. Optional 7.2 (whole-B salt + index) overstates: candidate-leaf prefixes can still collide ((F_a, G_a) = (F_b, G_b),
    or G_a = G_b for one chain). Keep a prefix-collision event or include B in leaf hashing.
11. "Every hierarchical wallet has the same 2^112 attack" is too broad: a common-function attack needs a candidate
    testable against many targets; wallet-specific public tweaks change that. Wording: "Untweaked deterministic
    wallet generation can admit multi-target seed search. We budget that attack for the specified generation
    function rather than relying on a single-wallet estimate."

## End-to-end work (substantive)

- **Seed:** 320 bits of actual master entropy recommended (common function: sqrt(2^s / N_W): 256 bits -> 2^112 /
  2^108 at 2^32 / 2^40 wallets; 320 bits -> 2^144 / 2^140). Criterion s >= 256 + log2 N_W + log2 c. Entropy, not
  output length: BIP-39 is 128-256 bits; PBKDF2's 512-bit output adds none; a 30-word mnemonic would be a new format.
  Requirements: root with >= 320 bits entropy, versioned backup encoding, no reduction to a 256-bit intermediate,
  domain-separated derivation for E2 secrets, fallback secrets, other purposes.
- **Public wallet tweak** alternative: t_{w,i} = H_addr(domain || u_w || S_w || i) with an independent public u_w,
  available at recovery, collisions counted, entering every derivation including fallback, no untweaked public seed
  fingerprint (u_w = H(S_w) is exactly such a target). Even then 256 bits leaves little room; 320 recommended.
- **QROM derivation lemma** connecting seed-derived values to the independent-uniform t_alpha experiment: shared seeds,
  adaptive creation, distinct labels, public fallback data from the same root, domain separation, seed collisions.
  Illustrative composition (sqrt(B_E2(Q)) + 2Q sqrt(N_W 2^-s))^2 + delta: at s = 320, log2 B_combined(2^128) about
  -24.13 / -16.13.
- **ML-DSA fallback bottleneck:** FIPS 204 KeyGen samples 32-byte xi; (rho, rho', K) = H(xi || k || l, 128); rho is in
  the public key. For N_pk exposed public keys still guarding coins, quantum search over xi matching rho costs about
  sqrt(2^256 / N_pk). Deriving xi from a 320-bit root does not remove it. Only exposed, still-spendable (reused) keys
  are targets; never-revealed per-coin keys do not expose rho. Options: higher-entropy keygen compatible with the
  stock verifier (own spec + argument), or a fully specified hash-based fallback. This is Adv_fb^Q, not a refutation
  of E2.
- **Inner commitments:** SHA256(pk) inside the Anchor fallback, or 32-byte WOTS pk commitments, stay 256 bits wide
  under the D40 tree. Specify width, tweaks, exposure population, keygen entropy, signature security, binding. An
  ML-DSA fallback makes overall authorisation depend on lattices; "the delayed path is hash-only" stays accurate.
- **Ledger:** Fork unbounded, arbitrary adversarial hash power: keep "128-bit cryptographic intent safety conditional
  on authenticated-ledger and common-prefix assumptions" or bound network failures. The hardware signer's record
  inclusion authentication (txid/wtxid, witness commitment: 256-bit) needs its own analysis.

## Reviewer's public status

"E2's D40 path has an AI-reviewed conditional QROM proof draft whose displayed bound meets our 128-bit target, subject
to local corrections; end-to-end wallet, fallback and ledger security is not yet established."
(For public use: never name the reviewer or say "AI-reviewed" in his texts; say "proof draft, under review".)
