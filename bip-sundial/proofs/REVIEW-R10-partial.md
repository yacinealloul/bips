# External review round 10 (2026-12-05): withheld, progress notes only

Both the round-10 request and a narrower proof-check request were withheld by the reviewer platform's
cybersecurity filter ("This content can't be shown"). No verdict. The progress notes shown before the block
contain three remarks, recorded here close to their wording:

1. Lemma IA: "The published-body change makes the ledger model more precise, and the F3 bound's arithmetic
   appears consistent." The reviewer was then checking whether masking and disclosure preserve the
   independence required by the search lemma (Theorem F), including across adaptive signing requests. No
   conclusion shown.
2. Lemma W: "the new step-4 coupling works, but step 5 still uses an independence claim that can fail outside
   the distinctness event. There is a local repair for the default 320-bit, untweaked sum bound. The optional
   tweak and 'max' refinements need separate attention; they do not follow from the stated average
   guessing-entropy assumption."
3. Recovery scan (RC rules vs premise DESC): "an attacker can fund a different birth descriptor using the
   original address's public anchors. If the original address is still unfunded, the scan sees only the
   attacker's version and can adopt it, causing a release that exposes future keys of the original address.
   This breaks the claim that the scan establishes DESC; it does not refute the theorem that assumes DESC."

Not rephrased further after the second block.
