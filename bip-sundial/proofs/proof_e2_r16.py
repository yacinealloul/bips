"""Checks for PROOF-E2.md revision 16, PROOF-E2-QROM.md revision 14 and PROOF-E2-E2E.md revision 10
(external review round 15).

Run with `python3 -I -B proof_e2_r16.py` (standard library only); a second run prints the same bytes. The toy ledger
of proof_e2_r15.py and the bound functions of proof_e2_e2e9.py are imported (their directory is put on the path
explicitly, since -I does not add it); neither module runs its checks on import.

  H1  Not Fork does not give LP0. On the exact two-height toy of proof_e2_r15.py: (run, final chain) pairs with not
      Fork and not LP0, how many of them have Fork_P, and how many have a late verdict (a candidate published strictly
      before tau_1, under the checked header and on the true prefix, whose honest verdict comes at or after tau_1).
      One pair is printed where the final chain equals the signer's checked chain (body*) at both heights, LP0 fails
      because of a late verdict, and Fork_P holds. On LP0, not Fork gives not Fork_P on every pair (Lemma FP).
  H2  The conditional form, on an exact finite probability space (fractions) whose events satisfy the relations the
      notes use (Fork_P = Fork on LP0, Fork_P inside Fork or not LP0) and Pr[BAD and not Fork_P] <= B: the division of
      B alone by Pr[not Fork] is false as a bound on Pr[BAD | not Fork], and
      (B + Pr[not Fork and not LP0]) / Pr[not Fork] is an upper bound; Pr[BAD and not Fork and LP0] <= B.
  H3  The record-target count: N_e = 144 * 6,553 = 943,632 per owner identity on every transcript (truncation), and
      64 N_e = 60,392,448 only with one owner identity per field; with m identities per field (a B_coll branch) 64 m N_e.
      A small exact toy: fields that each equal one identity stay within 64 * heights * cap; a field equal to two
      identities can exceed it.
  H4  Common weights with the actual table size. Exact small tables of j i.i.d. uniform values in [0, N), Good' =
      injective: Pr[Good'] <= (N - j + 1) / N for every j >= 1, and for every w, Pr[Good' and the last value = w]
      <= 1 / N (so c_D / (N - j + 1) times (N - j + 1) / N gives c_D / N); with a population bound J > j the factor
      (N - J + 1) / N is not an upper bound on Pr[Good'] for some j < J.
  H5  No figure moved. Numeric tokens of each revised note against its backup (PROOF-E2-r15.md,
      PROOF-E2-QROM-r13b.md, PROOF-E2-E2E-r9.md): no token occurs fewer times than before, and every token that is new
      to a note either occurs in one of the three backups already or is in the list of values introduced and
      recomputed here (H3, H7) or is a reference (a section, a revision, a line number of the reviewed revision).
  H6  The search for divisions by Pr[not Fork] and for statements that drop LP0: the patterns, every match with its
      classification, and the rewritten passages present.
  H7  Figures that round 15 reproduced, recomputed: composed bound at Q = 2^128, max log2(B/Q), Theorem F, cap-tail
      exponents, content binding (binding term alone; with the composed bound), N_e and the record terms.
  H8  Text: the nine round-15 edits are in the notes, the replaced sentences are gone, the backups exist and differ
      from the notes, and no note claims human review.
"""
import os
import re
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import product

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import proof_e2_r15 as T  # noqa: E402  (toy ledger)
import proof_e2_e2e9 as E  # noqa: E402  (bound functions)
from decimal import Decimal, getcontext  # noqa: E402

RESULTS = []


def say(s=""):
    print(s)


def check(label, ok):
    RESULTS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + label)


def read(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read()


def flat(text):
    return " ".join(text.split())


# ------------------------------------------------------------------------------------------------ H1
def late_verdict(C0, C1, star):
    lim = T.TAU1
    for c in T.order(C0, lim):
        if C0[c]["vt"] >= lim:
            return True
    s0 = star[0]
    if s0 is not None:
        for c in T.order(C1, lim):
            if C1[c]["vt"][s0] >= lim:
                return True
    return False


def h1():
    say("H1  not Fork does not give LP0 (toy ledger of proof_e2_r15.py)")
    st = dict(pairs=0, nf_nl=0, nf_nl_fp=0, nf_nl_late=0, nf_nl_fp_late=0, nf_l_fp=0)
    example = None
    for C0, C1 in T.runs():
        r = T.analyse(C0, C1)
        late = late_verdict(C0, C1, r["star"])
        for fin in T.finals(C0, C1):
            st["pairs"] += 1
            F = T.fork(fin, r["star"])
            FP = T.fork(fin, r["P"])
            if F:
                continue
            if r["L0"]:
                st["nf_l_fp"] += FP
                continue
            st["nf_nl"] += 1
            st["nf_nl_fp"] += FP
            st["nf_nl_late"] += late
            st["nf_nl_fp_late"] += FP and late
            if example is None and FP and late and fin == r["star"]:
                example = (T.describe(C0, C1), fin, r)
    say(f"    pairs: {st['pairs']:,}; with not Fork and not LP0: {st['nf_nl']:,}, of which with Fork_P: "
        f"{st['nf_nl_fp']:,}; with a late verdict: {st['nf_nl_late']:,} (with Fork_P and a late verdict: "
        f"{st['nf_nl_fp_late']:,})")
    say(f"    pairs with not Fork, LP0 and Fork_P: {st['nf_l_fp']}")
    if example:
        d, fin, r = example
        say(f"    example: {d}")
        say(f"      body* = {r['star']}, P_rho = {r['P']}; C_inf = {fin} equals the checked chain at both heights "
            f"(not Fork); LP0 {r['L0']}; Fork_P True")
    check("H1 some pairs have not Fork, not LP0 (a late verdict) and Fork_P, one with C_inf equal to the checked chain; "
          "on LP0 not Fork gives not Fork_P on every pair",
          st["nf_nl_fp_late"] > 0 and example is not None and st["nf_l_fp"] == 0)


# ------------------------------------------------------------------------------------------------ H2
def h2():
    say("H2  the conditional form on an exact finite space")
    B = Fr(1, 2 ** 20)
    # atoms: (prob, Fork, LP0, Fork_P, BAD)
    atoms = [
        (None, True, True, True, False),                       # a reorganisation (Fork), verdicts timely
        (Fr(1, 2 ** 10) - Fr(1, 2 ** 12) - Fr(1, 2 ** 20), False, True, False, False),
        (Fr(1, 2 ** 12), False, False, True, True),            # agreement, late verdict, Fork_P, a theft
        (Fr(1, 2 ** 20), False, True, False, True),            # a hash event: BAD and not Fork_P
    ]
    rest = 1 - sum(a[0] for a in atoms[1:])
    atoms[0] = (rest,) + atoms[0][1:]
    pr = lambda f: sum(a[0] for a in atoms if f(a))  # noqa: E731
    rel = all((a[3] == a[1]) if a[2] else True for a in atoms) and all((not a[3]) or a[1] or (not a[2]) for a in atoms)
    jointP = pr(lambda a: a[4] and not a[3])
    joint0 = pr(lambda a: a[4] and not a[1] and a[2])
    nf = pr(lambda a: not a[1])
    nfnl = pr(lambda a: not a[1] and not a[2])
    cond = pr(lambda a: a[4] and not a[1]) / nf
    old = B / nf
    new = (B + nfnl) / nf
    say(f"    Pr[not Fork] = 2^-10, Pr[not Fork and not LP0] = 2^-12, B = 2^-20; relations hold: {rel}; "
        f"Pr[BAD and not Fork_P] = {jointP} <= B: {jointP <= B}; Pr[BAD and not Fork and LP0] <= B: {joint0 <= B}")
    say(f"    Pr[BAD | not Fork] = {cond} (= 2^-2 + 2^-10); B / Pr[not Fork] = {old}: an upper bound: {cond <= old}; "
        f"(B + Pr[not Fork and not LP0]) / Pr[not Fork] = {new}: an upper bound: {cond <= new}")
    check("H2 dividing B alone by Pr[not Fork] fails; (B + Pr[not Fork and not LP0]) / Pr[not Fork] holds",
          rel and jointP <= B and joint0 <= B and cond > old and cond <= new)


# ------------------------------------------------------------------------------------------------ H3
def h3():
    say("H3  record-target count")
    P_max, cap = 144, 6553
    Ne = P_max * cap
    tot = 64 * Ne
    say(f"    N_e = {P_max} * {cap:,} = {Ne:,} per owner identity (truncation, every transcript); one identity per "
        f"field: 64 N_e = {tot:,}; m = 2 identities per field (B_coll branch): 64 m N_e = {2 * tot:,}")
    # toy: 3 fields, 2 heights, cap 2 per height, 6 owner identities (bodies hold more commitments than the cap)
    heights, capt, fields, nid = 2, 2, 3, 6
    worst_one = 0
    worst_two = 0
    for ids in product(range(nid), repeat=fields):        # each field equal to one identity
        targets = set()
        for i in set(ids):
            for h in range(heights):
                targets.update((i, h, o) for o in range(capt))
        worst_one = max(worst_one, len(targets))
        # the same fields with field 0 also equal to a second identity (a collision of owner keys)
        targets2 = set(targets)
        j = (ids[0] + 3) % nid
        for h in range(heights):
            targets2.update((j, h, o) for o in range(capt))
        worst_two = max(worst_two, len(targets2))
    bound = fields * heights * capt
    say(f"    toy (3 fields, 2 heights, cap 2, 6 identities): one identity per field, largest target set {worst_one} "
        f"<= {bound}; with one field equal to two identities, largest {worst_two} > {bound}")
    check("H3 N_e = 943,632 and 64 N_e = 60,392,448; the total needs one identity per field (toy: within the bound "
          "with one, above it only with two)",
          Ne == 943632 and tot == 60392448 and worst_one <= bound < worst_two)


# ------------------------------------------------------------------------------------------------ H4
def h4():
    say("H4  common weights: the actual j in both normalization factors")
    ok = True
    fail_J = []
    for N in (4, 5, 6):
        for j in range(1, N + 1):
            tot = Fr(0)
            byw = Counter()
            for v in product(range(N), repeat=j):
                p = Fr(1, N ** j)
                if len(set(v)) == j:
                    tot += p
                    byw[v[-1]] += p
            ok &= tot <= Fr(N - j + 1, N)
            ok &= all(byw[w] <= Fr(1, N) for w in range(N))
            # conditional per point given Good' and the first j - 1 values: 1 / (N - j + 1); times Pr[Good'] bound
            ok &= Fr(1, N - j + 1) * Fr(N - j + 1, N) == Fr(1, N)
            for J in range(j + 1, N + 1):
                if tot > Fr(N - J + 1, N):
                    fail_J.append((N, j, J))
    say(f"    N in 4..6, every j: Pr[Good'] <= (N - j + 1) / N and Pr[Good' and last = w] <= 1 / N: {ok}")
    say(f"    (N - J + 1) / N fails as a bound on Pr[Good'] for {len(fail_J)} (N, j, J) with j < J; first "
        f"{fail_J[0] if fail_J else None}")
    check("H4 with j = j(sigma) both factors hold and their product is c / N; with J > j the second factor can fail",
          ok and len(fail_J) > 0)


# ------------------------------------------------------------------------------------------------ H5
NUM = re.compile(r"(?<![A-Za-z_])-?\d[\d,]*(?:\.\d+)?(?:e-?\d+)?")


DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")


def tokens(text):
    text = DATE.sub(" ", text)  # revision dates are not figures (2026-12-05 becomes 2026-12-06)
    out = []
    for m in NUM.finditer(text):
        t = m.group(0).rstrip(",")
        out.append(t)
    return Counter(out)


def h5():
    say("H5  numeric tokens of each note against its backup")
    pairs = (("PROOF-E2.md", "PROOF-E2-r15.md"), ("PROOF-E2-QROM.md", "PROOF-E2-QROM-r13b.md"),
             ("PROOF-E2-E2E.md", "PROOF-E2-E2E-r9.md"))
    old_all = Counter()
    for _, bk in pairs:
        old_all += tokens(read(bk))
    introduced = {"60,392,448": "H3", "984": "line of revision 15", "994": "line of revision 15",
                  "2267": "line of E2E revision 9", "2272": "line of E2E revision 9", "16": "revision",
                  "14.18": "section", "30": "section", "24": "section", "13b": "backup name"}
    ok = True
    for new, bk in pairs:
        tn, to = tokens(read(new)), tokens(read(bk))
        fewer = sorted(t for t in to if tn[t] < to[t])
        added = sorted(t for t in tn if t not in to)
        unexplained = [t for t in added if t not in old_all and t not in introduced]
        say(f"    {new}: tokens {sum(to.values()):,} -> {sum(tn.values()):,}; occurring fewer times: "
            f"{fewer or 'none'}; new to this note: {added or 'none'}; new to all three backups and not listed: "
            f"{unexplained or 'none'}")
        ok &= not fewer and not unexplained
    check("H5 no numeric token of a backup is lost, and every new value is a reference or recomputed here", ok)


# ------------------------------------------------------------------------------------------------ H6
HEAD = re.compile(r"^#{2,3} .*$", re.M)


def h6():
    say("H6  search for divisions by Pr[not Fork] and for statements that drop LP0")
    pats = [r"/\s+Pr\[not\s+Fork\]", r"Pr\[BAD\s+and\s+not\s+Fork\](?!\s+and)", r"not\s+Fork_alpha\](?!\s+and)"]
    marks = ("(B(Q) + Pr[not Fork and not LP0])", "(B_comb(Q) + Pr[not Fork and not LP0])", "without LP0",
             "Revisions 12 to 15 wrote", "revision 14's conditional statement", "Statement (revision 14",
             "Split not Fork on LP0", "only jointly with LP0", "revision 6 wrote", "Revision 6:",
             "the ledger statement says", "the ledger claim (6.1) is restated", "led with revision 6's")
    unmarked = []
    counts = Counter()
    for name in ("PROOF-E2.md", "PROOF-E2-QROM.md", "PROOF-E2-E2E.md"):
        raw = read(name)
        heads = [(m.start(), m.group(0)) for m in HEAD.finditer(raw)]
        for p in pats:
            for m in re.finditer(p, raw):
                head = ""
                for pos, h in heads:
                    if pos < m.start():
                        head = h
                ctx = flat(raw[max(0, m.start() - 400):m.end() + 200])
                if "Revision" in head or "revision" in head.split("(")[0]:
                    kind = "history section"
                elif any(k in ctx for k in marks):
                    kind = "marked"
                else:
                    kind = "UNMARKED"
                    unmarked.append((name, ctx))
                counts[(name, kind)] += 1
                say(f"    {name} [{kind}; {head[:60]}]: ...{flat(raw[max(0, m.start() - 60):m.end() + 20])}...")
    say(f"    counts: {sorted(counts.items())}; unmarked matches: {len(unmarked)}")
    check("H6 every division by Pr[not Fork] carries the LP0 term, and every 'Pr[BAD and not Fork]' without LP0 is in "
          "a revision record or says it is an earlier revision's wording or holds only with LP0", not unmarked)


# ------------------------------------------------------------------------------------------------ H7
def h7():
    say("H7  figures that round 15 reproduced")
    getcontext().prec = 100
    D = Decimal
    ok = True
    for bud, p128, pmx in (("I", "-23.972236621", "-151.972236621"), ("II", "-15.974472112", "-136.999999997")):
        B = E.BUD[bud]
        v128 = E.log2(E.COMP(B, E.pw(128), E.TBC))
        mx, at, cv = E.scan(E.COMP, B, E.TBC)
        say(f"    composed, budget {bud:2}: 2^{v128:.9f} at Q = 2^128; max log2(B/Q) {mx:.9f}; convex {cv}")
        ok &= f"{v128:.9f}" == p128 and f"{mx:.9f}" == pmx and cv
    bf = E.log2(E.BF(E.BUD["II"], E.pw(128) + E.VF))
    say(f"    Theorem F: B_F(2^128 + 1,237) = 2^{bf:.9f}")
    ok &= f"{bf:.9f}" == "-59.456893394"
    for bud, e, pc in (("I", 32, "-1243.252979590"), ("II", 40, "-1139.252979590")):
        logp = D(e) - 128 + E.log2(1 + E.pw(-63))
        c = 13 * logp + E.log2(D(15) / 2) / 2 + D(27) / 2 * E.log2(D(14)) - 13 * E.log2(D(13))
        say(f"    cap tail, budget {bud:2}: eps_TB <= 2^(c N_A), c = {c:.9f}")
        ok &= f"{c:.9f}" == pc
    lo, hi = 1, 2 ** 128
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if E.certified(mid, 2 ** 16):
            lo = mid
        else:
            hi = mid
    say(f"    content binding, binding term alone, 2^16 targets: last certified integer 2^109 - {2 ** 109 - lo}")
    ok &= lo == 2 ** 109 - 3
    bind = lambda Q: 8 * (Q + 1) ** 2 * E.pw(16) * E.pw(-256)  # noqa: E731
    for bud, pg in (("I", "66.03"), ("II", "74.03")):
        B = E.BUD[bud]
        meets = lambda Q: E.COMP(B, D(Q), E.TBC) + bind(D(Q)) <= D(Q) * E.pw(-128)  # noqa: E731
        a, b2 = 2 ** 100, 2 ** 109
        while b2 - a > 1:
            mid = (a + b2) // 2
            if meets(mid):
                a = mid
            else:
                b2 = mid
        lg = E.log2(D(2 ** 109 - a))
        say(f"    content binding with B_comb, budget {bud:2}: last integer 2^109 - 2^{lg:.6f}")
        ok &= f"{lg:.2f}" == pg
    Ne = 144 * 6553
    q = D(2) ** 128
    cl = E.log2(64 * q * Ne) - 320
    qr = E.log2(8 * (q + 1) ** 2 * 64 * Ne) - 320
    say(f"    record terms at 2^128: classical 2^{cl:.6f}, quantum 2^{qr:.6f}")
    ok &= round(cl, 2) == D("-166.15") and round(qr, 2) == D("-35.15")
    check("H7 composed -23.972236621 / -15.974472112, max -151.972236621 / -136.999999997, B_F -59.456893394, cap tails "
          "-1243.252979590 / -1139.252979590, binding 2^109 - 3 and 2^66.03 / 2^74.03 below 2^109, record terms "
          "-166.15 / -35.15", ok)


# ------------------------------------------------------------------------------------------------ H8
def h8():
    say("H8  text")
    main = flat(read("PROOF-E2.md"))
    qrom = flat(read("PROOF-E2-QROM.md"))
    e2e = flat(read("PROOF-E2-E2E.md"))
    need = [
        (main, "Status: revision 16 (2026-12-06)"),
        (qrom, "Status: revision 14 of this file (2026-12-06)"),
        (e2e, "Status: revision 10 (2026-12-06)"),
        # (1)
        (main, "Pr[BAD | not Fork] <= (B(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]."),
        (main, "even perfect agreement of the final chain with the signer's checked chain (not Fork) can coexist with "
               "a late verdict"),
        (e2e, "Pr[BAD | not Fork] <= (B_comb(Q) + Pr[not Fork and not LP0]) / Pr[not Fork]."),
        (e2e, "even perfect agreement of the final chain with the signer's checked chain (not Fork) can coexist with "
              "a late verdict"),
        # (2)
        (main, "**Pr[BAD at a coin of alpha and not Fork_P,alpha] <= eps_cl + Adv_fb**, with no ledger premise"),
        # (3)
        (main, "**Conclusion (deterministic inclusion).** On every execution that satisfies L1 to L5b"),
        (main, "Pr[an unauthorised consumption of an owner coin at a member address, and L1 to L5a (L4 included), "
               "and LP0]"),
        # (4)
        (qrom, "another input Y of D may already be open"),
        (qrom, "**the verdict is in the recorded classical history** before t(X)"),
        (qrom, "**the target is fixed before F(X) is used**"),
        # (5)
        (main, "the sharper total **64 N_e = 60,392,448** (at P_alpha = 144) also uses **one owner identity per "
               "field**"),
        (qrom, "the total 64 N_e = 60,392,448 also uses **one owner identity per field**"),
        # (6)
        (e2e, "**Pr[Good' | sigma] <= (N - j + 1) / N** with the same j"),
        (qrom, "Pr[Good' | sigma] <= (N - j + 1) / N, with the same j"),
        # (7)
        (e2e, "**the pair lies in the scan range** R_t, and **X passes RC4's uniqueness tests**"),
        # (8)
        (e2e, "those of a **fixed-target estimate**"),
        (main, "These crossovers (2^109 - 3, and the composed ones) are those of a **fixed-target estimate**"),
        (e2e, "through the BIP 141 witness commitment"),
        # (9)
        (main, "**Verdicts of external review round 15**"),
        (main, "\"E2's draft hash-security proofs meet the stated 128-bit per-query criterion under explicit model "
               "assumptions. End-to-end Bitcoin security remains unproved, and the drafts await independent human "
               "review.\""),
        (e2e, "\"E2's draft hash-security proofs meet the stated 128-bit per-query criterion under explicit model "
              "assumptions. End-to-end Bitcoin security remains unproved, and the drafts await independent human "
              "review.\""),
        (main, "### 14.18 Revision 16 (external review round 15)"),
        (qrom, "## 30. Revision 14: external review round 15, items that concern this file"),
        (e2e, "## 24. Revision 10 (external review round 15)"),
    ]
    gone = [
        (main, "Pr[BAD | not Fork] = Pr[BAD and not Fork] / Pr[not Fork], so it follows from the theorems only after "
               "division by Pr[not Fork]"),
        (e2e, "Pr[BAD | not Fork] = Pr[BAD and not Fork] / Pr[not Fork], so the theorem gives it only after division "
              "by Pr[not Fork]"),
        (main, "So for every owner address alpha, Pr[BAD at a coin of alpha and not Fork_alpha] is bounded by"),
        (main, "except on an event of probability at most eps_cl + Adv_fb **or outside LP0**"),
        (qrom, "are answered W(x, s), part of rho, so they are rho-measurable as well. The text below"),
        (qrom, "Pr[w in S_k | w, Ref's state, Good', sigma] <= c_D / (N - J + 1)"),
        (e2e, "**Pr[w in S_k | w, Ref's state, Good', sigma] <= c_D / (N - J + 1)**"),
        (e2e, "and bind X to the same pair whenever X is on chain at both."),
        (main, "- **Public status (one line; revision 15, external review round 14's wording):**"),
        (e2e, "**Suggested public status line (revision 9; external review round 14's wording"),
    ]
    miss = [s for t, s in need if s not in t]
    stale = [s for t, s in gone if s in t]
    say(f"    missing: {miss or 'none'}")
    say(f"    stale: {stale or 'none'}")
    for name, bk in (("PROOF-E2.md", "PROOF-E2-r15.md"), ("PROOF-E2-QROM.md", "PROOF-E2-QROM-r13b.md"),
                     ("PROOF-E2-E2E.md", "PROOF-E2-E2E-r9.md")):
        exists = os.path.exists(os.path.join(HERE, bk))
        differs = exists and read(bk) != read(name)
        say(f"    backup {bk}: present {exists}, differs from {name}: {differs}")
        if not differs:
            stale.append(bk)
    for name, t in (("PROOF-E2.md", main), ("PROOF-E2-QROM.md", qrom), ("PROOF-E2-E2E.md", e2e)):
        bad = [p for p in ("has been reviewed by a human", "reviewed by a human cryptographer and",
                           "human review is complete") if p in t]
        say(f"    {name}: claims of human review: {bad or 'none'}")
        stale += bad
    check("H8 the round-15 edits are in the notes, the replaced sentences are gone, the backups exist, and no note "
          "claims human review", not miss and not stale)


if __name__ == "__main__":
    h1()
    h2()
    h3()
    h4()
    h5()
    h6()
    h7()
    h8()
    say()
    say(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")
