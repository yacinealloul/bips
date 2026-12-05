# Sixth check of the E2 notes (round-9 repairs: F3, recovery, Lemma W, Lemma IA)

Checked: `PROOF-E2.md` revision 9, `PROOF-E2-QROM.md` revision 7 and `PROOF-E2-E2E.md` revision 3, against the work
order `REVIEW-R9.md` (with `REVIEW-R8.md` and `PROOF-E2-CHECK5.md`). Written 2026-12-05 by an AI agent acting as a
hostile checker. **No human has reviewed these notes or this check.** Own script: `proof_e2_check6.py` (`python3 -I`,
standard library, written from the notes' text and not from the authors' scripts; 12 of 12 checks pass; output
`proof_e2_check6.out`, byte-identical on a second run).

Categories: **error** (a statement is false), **gap** (a step, rule or term is missing), **unclear** (correct but
misleading or out of sync), **ok** (checked, nothing found). Each finding gives a fix. The round-9 reviewer's attacks
(the chosen-message claw on F3 revision 2, the recovery rebasing attack) and repairs are credited to that reviewer; the
findings below are this check's own unless they say otherwise.

## Reruns

All 18 `proof_e2_*.py` scripts that existed before this check were rerun with `python3 -I`. All exit 0 and pass:

- bounds; check 5/5; check3 12/12; check4 22/22; check5 34/34; e2e 25/25; e2e3 20/20; lemmas 11/11 (it has no saved
  output);
- qrom 13/13; qrom3 26/26; r3; r4 14/14; r5; r6 18/18; r7 27/27; r8 17/17; r9 14/14; sim.

Every saved output is byte-identical except `proof_e2_r6.out`. Its single differing line is Y5's printed body line
count: `PROOF-E2.md` now has 2,084 lines and `PROOF-E2-QROM.md` 1,094, against 1,626 and 906 when the output was saved.
No check result changed, which matches both authors' explanation. The main author warned that `proof_e2_e2e.out`,
`proof_e2_check5.out` and `proof_e2_r8.out` might change once `PROOF-E2-E2E.md` revision 3 was saved. They did not:
all three are identical.

## A. F3 revision 3 and Theorem F (priority 1)

1. **gap: the 0xC8 validation rule does not bound the key index, so Theorem F's extraction misses a case.**
   - **What the text says.** E2E 4.5 states o < 4 only for key generation. The validation rule is "parse; recompute
     d[o] ...; climb the two path nodes and require R_fb". The authors' verifier (`proof_e2_e2e3.py`, `F3.verify`)
     also reads o = sig[0] with no range test.
   - **The missed case.** With o = 4 the validator uses non-owner tweaks: chain (P, 4, k, j), key commitment (P, 4)
     and node (P, 1, 2). It then compares node(2, 1, ...) with R_fb. No tweak on that path carries an owner value. So
     step 5.1's "the call there ... returned its target" has no target defined at tweak (2, 1). An accepted spend
     through o >= 4 is therefore neither (M) nor B_mask as written.
   - **Toy run.** K5 builds such a signature on a toy written from the 4.5 text (2-byte values, real SHAKE256). The
     only search is a 2^16-trial preimage of R_fb at node tweak (2, 1). The rule as written accepts the signature,
     and no call of its verification is at an owner tweak. Requiring o < 4 rejects it.
   - **Severity.** This is not a cheaper attack: at full size it still needs a 320-bit preimage, at the same cost as
     the case the proof counts, so no figure moves.
   - *Fix:* add "require o < 2^h" to the 0xC8 rule, to `F3.verify` and as a negative test in A2. The alternative is
     to define T(x) = {R_fb} at every top-level node tweak, which keeps one target per tweak.

2. **ok, with two places to write out: Theorem F's structure.** I tried to break each step.
   - **Hidden set.** S(t) is decided by the setup data and the release record, and the digits are part of the
     signature. So Lemma H's H1 to H3 transfer, but the note only says "as in the QROM note". *Fix:* write H1 to H3
     out for this S(t).
   - **Lemma F-L.** For each fixed hidden input a, the oracle at its tweak (H away from a, R at a) and the released
     H(a) are independent and uniform. So the posterior of a is exactly uniform, and the induction holds without the
     event Good, because every owner point has its own tweak on Good_P.
   - **The randomised target (step 3).** It is a reprogramming at a point that nobody evaluated before signing.
   - **Lemma S'.** All its hypotheses hold. The device that makes S1' hold is "D = every non-owner input of the four
     domains, plus x_o", with x_o withdrawn at signing: D is then fixed by rho even though x_o depends on the
     adversary's intent.
   - **Extraction.** For o < 4 the case split is complete. A chain whose forged start is at or above the signed digit
     but differs from the public value is caught by step 5.4's first-agreement argument.
   - **The hidden-start case.** The case "forged start equals the hidden owner value" is the one a pure
     second-preimage reduction misses. Here it is paid for by the hiding term, through validator calls in mu_k. From
     memory, and not checked by me, a gap of this kind in the published SPHINCS+ proof is what the Hülsing-Kudinov
     2022 repair addresses. That paper is unread by the authors (ePrint 403), and I did not fetch it.
   - **Multi-target.** One call carries one tweak, so it can meet at most one leaf. So mu_k <= 2^-320 and
     lambda = 2^-320 hold whatever N_fb is.
   - **Figures.** K3 reproduces them: 2^-59.4569 at 2^128; 2^-185 (I) and 2^-169 (II) at Q = 1; crossover
     2^157.73; maximum of log2(Adv/Q) -185 and -169; log-convex.
   - **Step 3's premise.** It needs "nobody reads H on Pre_o before signing". The owner's W9 self-test is not
     specified, and it must not evaluate QFB/msg under a real key's prefix. *Fix:* say so in W9.

3. **ok: the round-9 attack and the costs.**
   - **The attack.** 4.4 states the reviewer's claw attack correctly: 2^(320/3) = 2^106.67 to success, and the
     criterion is broken from 2^96, since q^3 2^-320 = q 2^-128 there. A1 reproduces it, and the 2^-58.43 estimate
     is withdrawn everywhere.
   - **Costs, recomputed (K4).** A 3,441-byte signature, a 3,560-byte witness, 931.00 vB per input and 1,043.50 vB
     per payment. The digest input is 185 bytes, still two Keccak-f blocks.
   - **Hashing.** The exact worst case is 1,230 chain steps. That gives 1,261 fallback-specific Keccak-f, chains,
     key commitment (25 blocks), two nodes, digest, leaf and branch included, which is within the stated 1,276.
   - **FB-R.** It follows RFC 8391's pattern (Algorithm 12: r = PRF(SK_PRF, toByte(idx_sig, 32))). A
     message-independent R_o is enough under one signature per key.

4. **unclear: F3's safety rests on signer hardware, and the public line does not say so.**
   - **The dependence.** RC5 is a hypothesis of Theorem F. No rule can detect an undetected clone or a rollback of
     non-volatile state (5.5 puts the rollback outside the model). So the fallback's 2^-59.46 is conditional on a
     device property, as in SP 800-208.
   - **Where it is said.** The status table says this. The suggested public status line ("now has a proof draft of
     its own") does not.
   - *Fix:* add "no undetected clone or rollback of the signing state" to Theorem F's hypotheses and to the status
     table as an assumption. Write "a stateful hash-based fallback" in the public line.

5. **unclear: citations.**
   - **Hülsing, Rijneveld and Song.** E2E 4.7 credits them (PKC 2016) for the per-target tweak argument, while 4.8
     says the paper was not read. *Fix:* mark it "from memory, not read", or drop it; the argument stands on its own.
   - **SP 800-208.** I did not re-read SP 800-208, sections 8.1 and 9.1. The authors say they read it.

## B. Recovery (priority 2)

6. **ok: the rebasing attack and RC1 to RC4.**
   - **Reproduced.** A10 and N7 reproduce the round-9 reviewer's attack with real SHAKE256: kappa_new is
     computable from a public g_1. The F3 consequence also holds: both births share P, x and R_o, so one one-time key
     signs twice.
   - **Blocked.** RC3 (a restored root never creates) together with RC1 (one descriptor per label, written before
     the program is shown) means no label ever gets a second descriptor. That is DESC.
   - **Scanning.** RC3 never creates while it scans, so a missed late funding cannot lead to recreating its label.
   - **Fallback after a restore.** RC6 removes the shared-leaf reuse, at the disclosed price: pre-restore addresses
     lose the hurry path, and a pre-restore address whose epochs are exhausted is frozen.
   - **Withheld releases.** The 5.4 argument about a lost device's withheld releases is right in outline. Releases
     come after the epoch's records are fixed and reveal only that epoch and earlier ones (Lemma K), and the restored
     wallet registers only in later epochs. An eclipsed lost device that released "future" epochs is a Fork case.

7. **gap: clones are an assumption, written as if they were a rule.**
   - RC2, RC4 and RC5 ("a signer that may have been cloned counts as ambiguous") require the wallet to stop when
     another live device acts on the same root. No device can observe that.
   - 5.4 itself says the single-owner model does not cover two live devices.
   - *Fix:* state a device assumption, "after a restore, no other device holding the root acts", next to A_ent.
     List it in the status table as an assumption, not as a specification. Keep 5.4 as "argued".

8. **unclear: the notes contradict each other on where descriptors live, and some pointers are stale.**
   - **Descriptor storage.** Main section 3 (DESC) says "immutable descriptors stored with the backup". E2E 2.2 says
     "The backup holds no creation descriptors", and RC1 keeps them in device storage.
   - **Stale pointers.** Main section 3 still calls E2E's recovery section "being added". The QROM header and its
     sources still cite `PROOF-E2-E2E.md` "revision 2, being rewritten". Main section 0 still calls E2E "revision 2,
     being rewritten after round 9".
   - K10 lists these passages.
   - *Fix:* in main section 3, write that descriptors are kept in durable device storage, the backup holds none, and a
     restore rebuilds them by scanning and never creates (RC3). Update the cross-references to E2E revision 3.

## C. Lemma W (priority 3)

9. **error (in a justification; the inequality survives): step 4's independence claim is false in tweak mode.**
   - **The claim.** Step 4 says G_seed "is independent of" (G, D_run, rho, u, Z), "since Sim never reads" e or R,
     and concludes P_right|G = Pr_ideal[E].
   - **Why it fails in v2.** G_seed asks for (u_w, e_w) and (u_w, R_w) to be distinct. Wallets with different tweaks
     satisfy that automatically, so G_seed depends on the tweaks u.
   - **Exact toy (K6).** Two wallets, a tweak space of 2, an entropy space of 4, a root space of 4. Then
     p = 25/32, and for the admissible event "u_1 = u_2" (tweaks are public) Pr[E | G_seed] = 9/25, while
     Pr_ideal[E] = 1/2.
   - **What still holds.** The inequality the lemma needs, p P_right|G <= Pr_ideal[E] (9/32 <= 1/2 in the toy), holds
     by the coupling the reviewer asked for. On G_seed take D' = D_run, and outside it take D' fresh. Then D' is
     uniform and independent of (G, u, Z, rho), so Pr_G[E and G_seed] <= Pr_ideal[E].
   - **Effect.** In v1 (u = 0, the recommended default) the equality is true. No figure moves.
   - *Fix:* replace step 4's equality and its independence sentence by this coupling, and say "<=".

10. **ok: the other round-9 Lemma W repairs.**
    - **A_ent.** Clause 1 (independence from the oracle) is needed, and A7's counterexample is valid. Clause 2
      conditions on Z, the tweaks and the other wallets' inputs, which is what step 5 uses.
    - **Steps 5 and 6.** The guessing bound (each measured input lies in one domain: mult 2^-k_in or mult 2^-s; the
      max form follows) and the sqrt(p) projection are right.
    - **The independence used.** In the G-run, G is uniform and independent of (e, R): the root inputs and every
      derivation point are in S, and H at derivation points is independent of the root values.
    - **delta_R.** It is charged inside the square root.
    - **Figures (K2).** -23.973593 (I) and -15.974477 (II) at 2^128; the max form gives -24.125560 and -16.126493;
      the maximum of log2(B/Q) is -151.974 and -137.000, log-convex. Adding Theorem F moves no sixth decimal. The
      seed criterion is s >= 259 + log2 N_W.
    - **Still owed.** AHU 2019 Theorem 3 has still not been read by any author or by this check. It rests on the
      round-9 reviewer's confirmation from an author-hosted copy. Quantum side information on the source stays open,
      as stated.

## D. Lemma IA integrated into the main proof (priority 4)

11. **gap: a privately kept creation body is not a function of the transcript that Lemma S' needs.**
    - **The two texts.** Main 2.2 lets the creation body be "produced, as a classical object, by anyone (published or
      kept private)". QROM 5.2 (c) then uses S4' with "each creation body is a function of the classical transcript
      before tau_g". The transcript defined in QROM section 3 is the public one, and Lemma H purifies the
      adversary's measurements.
    - **Why it matters.** S4' requires T*(X) to be computable at the opening, without touching the adversary's
      registers. A body the adversary keeps in its own memory, possibly never measured, does not meet that.
    - **Effect.** No attack follows: a body fixed only later is already Fork through "same header, different body" or
      "no body created before tau".
    - *Fix:* define creation operationally. Either a body is created when it is published (delivered to an honest
      party), or when it is copied into an environment register by deferred measurement, as the QROM already does
      for validators' calls. A body not created by tau is a placeholder, hence Fork if it is final. No figure moves.

12. **ok: the rest of the T* rewrite.**
    - **Counts.** At most N_e = 144 x 6,553 = 943,632 per field and 64 N_e per input (64 m N_e on B_coll). The record
      terms are unchanged.
    - **Case split.** The B1/B2 split on (header, creation body) is right. Fork is not narrowed: a different body
      under a checked header stays inside it.
    - **No use of the inclusion proof.** I went through Lemma T, F1 and case B, and none uses the signer's inclusion
      proof. A false claimed inclusion only makes the owner's pointer fail. It is correctly called intent safety,
      with the burnt-epoch and forced-fallback cost, and Theorem 2's L3 now needs the proof to be true.
    - **Toy.** N2 (an exhaustive toy ledger) reproduces.

13. **unclear: W9's "own coins".**
    - **The inconsistency.** Revision 9 of the main note drops "and the wallet's own coins" from what a discard may
      read, because "coins can be influenced by the adversary". E2E 3.4 (R-c) still allows it.
    - **The word.** Elsewhere the notes use "coins" for random coins: the owner's and the adversary's "coins" in W10
      and in QROM section 3. Read that way, the adversary cannot influence them, so revision 9's stated reason
      misreads the word. Dropping them is still safe, because it is stricter.
    - *Fix:* align E2E 3.4 with the main note, and write "random bits" or "UTXOs" wherever "coins" appears.

## E. Other items

14. **ok: the main-theorem figures and the constant.**
    - **Figures (K1).** Recomputed from the printed Theorem 1-Q': -24.529242 (I) and -16.530315 (II) at 2^128,
      B(1) = 2^-161.000 and 2^-137.000, crossovers 2^140.2646 and 2^136.2652.
    - **The constant.** The corrected explanation of 632 is right: 27 (q + 2)^3 <= 216 (q + 1)^3 < 632 (q + 1)^3
      for every q >= 0, with equality of the first pair at q = 0 (K9). The published 2015 version stays unread (it is
      paywalled), and the notes say so.
    - **N_I.** Theorem F sends intent collisions to B_E2 with N_I counting fallback-signed intents. Even N_I = 2^60
      moves no printed digit (K9).
    - *Fix:* none; optionally say this in 4.7.

15. **ok: ML-DSA and the ledger wording.**
    - **ML-DSA (K8).** With two calls per Grover iteration, the one-key maximum of log2(p(Q)/Q) is about -128.5. The
      multi-key thresholds are 2^108, 2^96 and 2^88.
    - **F2's tester.** It matches FIPS 204: rho'' = H(K || rnd || mu, 64), y = ExpandMask(rho'', kappa).
    - **Ledger (K7).** The Poisson estimate first falls below 2^-128 at M_T = 67 (10 %) and 203 (25 %); the fixed
      deficit at 40 and 80. Both are correctly labelled, and so are the bound crossovers.

16. **unclear (minor): one letter for two things.**
    - P is F3's public seed in E2E 4.5. In main section 3, DESC's "(e_0 and pcode, hence P, Lambda and the tier)"
      means the epoch period P_alpha.
    - *Fix:* write P_alpha in DESC, or rename F3's seed P_fb.

## Verdict

- **F3 (priority 1).** I found no break of revision 3. Theorem F's structure holds up under every attack I tried:
  adaptive chosen messages, a forger-chosen randomiser, multi-target over the population, the hidden-start case and the
  per-query criterion. Its figures reproduce independently. It has one gap: the key index is not range-checked
  (finding 1). The gap moves no number, and the fix is one validation rule. F3's safety is conditional on
  durable, unclonable signer state (findings 4 and 7).
- **Recovery (priority 2).** RC1 to RC4 block the rebasing attack. Clones are an unstated device assumption
  (finding 7), and the notes contradict each other on where descriptors live (finding 8).
- **Lemma W (priority 3).** The repairs are right, with one false justification in tweak mode (finding 9). The
  inequality survives through a coupling, and no figure moves.
- **Lemma IA (priority 4).** The T* rewrite is right in count and in its case split. It needs an operational
  definition of when a creation body exists (finding 11).
- **End to end.** Still **not established**, as all three notes say: every new proof is an unchecked draft, F3
  depends on device state, and the ledger and Bitcoin's 256-bit content binding are assumptions.
- **Review.** No human has reviewed any of it.
