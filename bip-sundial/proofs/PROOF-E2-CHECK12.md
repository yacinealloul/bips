# Internal check 12: PROOF-E2.md revision 16, PROOF-E2-QROM.md revision 14, PROOF-E2-E2E.md revision 10

Status: written by an AI agent on 2026-12-06 as a hostile internal check of the answers to external review round 15.
It is not a human review. Nothing in the three notes has been reviewed by a human. Script `proof_e2_check12.py`, output
`proof_e2_check12.out` (`python3 -I -B`; two runs print the same bytes). The script uses the formulas printed in the
notes and does not import or copy the authors' scripts.

## 1. Method

- Diffed each note against its backup: `PROOF-E2-r15.md` (revision 15 header), `PROOF-E2-QROM-r13b.md` (revision 13)
  and `PROOF-E2-E2E-r9.md` (revision 9). The main note has 26 hunks, the QROM note 7 and the E2E note 11. Every hunk is
  one of the nine round-15 items, a status or verdict-table update, or a new history section (main 14.18, QROM 30,
  E2E 24). No proof step, definition or figure changed apart from those items.
- Searched all three notes for divisions by Pr[not Fork], conditional wording ("| not Fork", "given no Fork"), bounds
  of the form "Pr[... and not Fork] <=" without LP0, unqualified "no theft" claims, "proved" without "in draft" in
  status statements, claims of human review, and AI model names in the new text.
- Recomputed the headline figures (section 3) and reran `proof_e2_r16.py` after the fixes below.

## 2. The nine round-15 items

| Item | Verdict |
|---|---|
| 1. Conditional form (main 2.2 and section 9, E2E 6.1) | **Correct.** Pr[BAD and not Fork] <= Pr[BAD and not Fork and LP0] + Pr[not Fork and not LP0] <= B + Pr[not Fork and not LP0], divided by a positive Pr[not Fork]. The exception now needs not Fork and LP0 on every execution, and "not Fork alone on every execution gives Pr[BAD] <= B(Q) + Pr[not LP0]" is right. The 2^-100 example carries the extra term. The E2E section 7 row that still led with revision 6's wording is fixed. C1 confirms the bound on every law of a finite grid and finds laws where B / Pr[not Fork] alone fails. |
| 2. Section 4 per address | **Correct.** The paragraph opens with Pr[BAD at a coin of alpha and not Fork_P,alpha] <= eps_cl + Adv_fb with no ledger premise; the Fork_alpha form is stated on LP0 only. |
| 3. Theorem 2 | **Correct.** The deterministic inclusion under L1 to L5b uses no probability. (a) gives the dichotomy under L1 to L5a. (b) gives the joint bound Pr[unauthorised and L1 to L5a and LP0] <= Pr[unauthorised and L4 and LP0] <= eps_cl + Adv_fb (monotone in the event; L4 with LP0 gives not Fork_P,alpha by Lemma FP). The proof's last sentence, the section 0 item and the section 12 row match. |
| 4. QROM 5.2 (c) | **Correct.** The rho-measurability sentence is quoted and replaced. Verdicts may depend on F(Y) for an input Y opened earlier. S4' uses only (i) the verdict in the recorded classical history before t(X) and (ii) the target fixed before F(X) is used. |
| 5. 64 N_e | **Correct.** Truncation gives 6,553 per height, so N_e = 943,632 per owner identity on every transcript. 64 N_e = 60,392,448 needs one identity per field (Good, Good', or outside B_coll); 64 m N_e otherwise. The remaining "64 N_e on every transcript" phrases carry "on Good", "on Good'" or "outside B_coll". |
| 6. Common weights | **Correct.** j = j(sigma) in c_D / (N - j + 1) and in Pr[Good' given sigma] <= (N - j + 1) / N, and J only in Pr[not Good'] < J^2 2^-(n+1). C2 confirms on exact tables, and finds 31 triples (N, j, J) with j < J where the J form of the second factor fails. |
| 7. E2E 5.5 restores | **Correct.** X on chain, the pair in R_t and RC4's two tests, at both restores. One nit fixed (below). |
| 8. Content binding | **Correct.** The crossovers are labelled as those of a fixed-target estimate. Pricing CB for adversarially chosen headers and valid bodies needs a reduction through the BIP 141 witness commitment, and that reduction is open. The figures do not move. |
| 9. Status | **Correct.** The section 0 and E2E section 7 public status lines use round 15's wording verbatim. The verdict table, the end-to-end row and the open list follow round 15. |

## 3. Figures recomputed (`proof_e2_check12.out`, 7 of 7 pass)

- N_e = 943,632; 64 N_e = 60,392,448 (log2 25.847865 < 25.85); 64 m N_e = 120,784,896. Record terms at 2^128:
  2^-166.152135 (classical) and 2^-35.152135 (quantum).
- eps_TB exponents per N_A: c = -1243.252979590 (I) and -1139.252979590 (II).
- B_F(2^128 + 1,237) = 2^-59.456893394 at both budgets.
- Composed bound: 2^-23.972236621 (I) and 2^-15.974472112 (II) at Q = 2^128; 2^-160.999999178 and 2^-136.999999997
  at Q = 1. The maximum of log2(B/Q) over a 1,025-point log grid is -151.972236621 (I, at 2^128) and -136.999999997
  (II, at Q = 1). The criterion is met.
- Content binding: the last certified integer of the binding term alone is 2^109 - 3 (2^16 targets) and 2^101 - 3
  (2^24 targets). With the composed bound it is 2^109 - 2^66.027763 (I) and 2^109 - 2^74.025528 (II).

Every figure equals the printed one.

## 4. Problems found and fixed (small edits, all in place)

1. **Unqualified "no theft" (main section 0).** "Censorship of any length and a host that withholds the released
   spend do not make a theft" had no qualifier. It now says "do not by themselves make a theft". It adds that BAD and
   not Fork_P still has probability at most eps_cl + Adv_fb, and that the Fork form holds only jointly with LP0.
2. **Bare "proved" for Theorem 2 (new revision-16 text and the statuses it edited).** These now read "proved in draft":
   section 12's Theorem 2 row ("proved (arithmetic...", the observable form, and revision 16's "(proved; the joint
   bound proved in draft)"), 14.18's "the deterministic inclusion proved", the section 0 heading, the section 6 status
   line, its quoted form, and E2E section 7's "Liveness (Theorem 2)" row. Pre-existing bare "proved" remains in
   history tables and in lemma statuses that section 12 defines as a separate status ("Statuses: proved, proved in
   draft, ..."). The QROM note states that every "proved" there means "proved in this draft". These were left as they
   are.
3. **E2E 5.5 nit.** "no other scanned pair gives X's program" now reads "gives X", because X is the program
   (RC4, 5.5).
4. **E2E section 24 omission.** Its item-1 row did not mention the section 7 "Fork / common prefix" fix that main
   14.18 reports. The row now mentions it.

After these edits, `proof_e2_r16.py` still prints 8 of 8. Its output differs from the saved `proof_e2_r16.out` only
in H5's token counts (7,499 to 7,502 and 6,281 to 6,283; no token lost, nothing new unlisted) and in one more
history-section match in H6 (the new sentence in E2E section 24). Unmarked matches stay at 0. The saved `.out` is
kept as the record.

## 5. Not problems, noted

- The editor's report says the backups "were absent" and were made then. Their timestamps (00:03 and 00:14) are
  earlier than the round-15 summary. Their headers are revisions 15, 13 and 9, and the diffs hold only round-15
  edits, so they are valid backups whichever way they were made.
- The remaining "Pr[BAD and not Fork] <=" strings are three kinds: the split inequality in main 2.2 and E2E 6.1,
  revision 14's statement in 2.2, which is marked as such and holds when LP0 holds on every execution, and history
  records.
- E2E section 7's first row still cites `PROOF-E2-QROM.md` revision 13 for Theorem 1-Q'. Revision 14 did not change
  the theorem, so the citation is accurate.
- Not rechecked: 14.18's claim about the 41 earlier scripts and their baselines.

## 6. Verdict

All nine round-15 items are made correctly, and nothing else changed in substance. Four small wording problems are
fixed. No figure moves. Status: main theorem, Theorems 1-Q and 1-Q' and Theorem F are **proved in draft**. End to
end is **open** (NO-GO for an unconditional claim). No human has reviewed any revision.
