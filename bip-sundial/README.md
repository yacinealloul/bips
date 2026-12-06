# Sundial: auxiliary files

Auxiliary files of the draft BIP `bip-sundial.md` (Sundial, P2SD). Everything here is MIT licensed, like the BIP.

- `Sundial-Litepaper.pdf`: a five-page summary of the proposal for readers who will not read the BIP first.
- `diagram/`: the protocol in one picture, on the worked example's heights (`sundial.png`, `sundial.svg`, and
  `sundial.excalidraw` to open and edit at excalidraw.com).
- `ref/`: reference code (`sundial_ref.py`), the deterministic vector generator (`make_vectors.py`), the vectors
  (`vectors.json`) and the replay script (`check_vectors.py`, 75 of 75 checks). Standard-library Python 3.
- `bip_figures.py` / `bip_figures.out`: recomputes every figure printed in the BIP from the notes' bound functions.
- `proofs/`: the proof drafts and their check scripts.
  - `PROOF-E2.md` (revision 16): specification, reorganisation rules, ledger model, classical theorem, liveness.
  - `PROOF-E2-QROM.md` (revision 14): the quantum random oracle model theorems.
  - `PROOF-E2-E2E.md` (revision 10): wallet derivation, the fallback leaf, wallet recovery, ledger.
  - `PROOF-E2-CHECK*.md`: hostile internal checks of earlier revisions, each answered in the notes.
  - `REVIEW-R*.md`: summaries of the external review rounds the notes answer.
  - `proof_e2_*.py` / `.out`: check scripts and their saved outputs (run with `python3 -I -B`). Some text checks of
    older scripts look for wording of the revision they were written for and now report it as changed; no computed
    figure differs.
  - `PROOF-E2*-r*.md`: earlier revisions, kept as the record.

The design, specification and proofs were written by AI agents run by Qlyphs Labs, with an independent AI model as
outside referee. They are drafts: no human cryptographer or Bitcoin developer has reviewed them yet.
