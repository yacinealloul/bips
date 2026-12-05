"""Checks for PROOF-E2.md revision 15 and PROOF-E2-QROM.md revision 13 (external review round 14).

Run with `python3 -I -B proof_e2_r15.py` (standard library only); a second run prints the same bytes.

The toy ledger. One release rho_1 at time tau_1 = 2 whose view covers two heights h0 < h1 (headers H0, H1 fixed by
the signer's header view at tau_1); a second field of the same Hc input X opens at t(X) = 3 (its release rho_2 is at
time 3). Times are 0, 2 or "never before 3" (written N). At each height at most two candidate bodies (a, b) carry the
checked header; each has a publication time, a validity bit per prefix (at h0 the prefix is the checkpoint; at h1 one
bit per h0 candidate), and an honest verdict time per prefix (never earlier than the publication of the candidate or
of the prefix body). Honest verdicts are correct. Publication order: time, then name (the fixed tie rule). The final
chain C_inf takes at h0 a valid candidate or a block X0 with another header; at h1 a candidate valid on C_inf's h0
block, or a block with another header (forced if h0 has another header).

  body*(h)   the first valid candidate published strictly before tau_1 on the true prefix (placeholder if none, or
             if the prefix holds a placeholder): the semantic creation body of PROOF-E2.md 2.2.
  P_rho      the release-frozen procedure: at each height upward, the earliest candidate published strictly before
             tau_1 that carries a positive verdict, given strictly before tau_1, on the prefix P_rho established below.
  U          the same procedure evaluated at the later opening t(X) = 3 (publications and verdicts strictly before 3):
             what "before the opening" would read without freezing.
  Fork, Fork_P, Fork_U   C_inf differs, at h0 or h1, from (header, body*), (header, P_rho) or (header, U).
  LP0        at each height: the TD condition (on the true prefix) or (TV and local CB) there.
  LP         LP0 together with AV at both heights.

  F1  Freezing is needed: a run satisfying TD (the placeholder at h0 is established by the absence of candidates before
      tau_1) where a body published and judged between tau_1 and t(X) makes U differ from body*; with C_inf using that
      body, Fork holds and Fork_U does not, and the final block, created after the release, agrees with U (so step A2
      of the extraction fails for U). Counts over the whole toy, on LP0 and on LP.
  F2  On every run satisfying LP0 (hence on every run satisfying LP), P_rho = body* at both heights and, for every final
      chain, Fork_P = Fork. Hence BAD and not Fork and LP lies in BAD and not Fork_P, run by run.
  F3  Off LP0, Fork_P and Fork differ in both directions; round 13's A/B example (A published first and pending, B
      judged valid, both valid) is one of them.
  F4  The extraction without premises: on every run and final chain, a final block published at or after tau_1 (so
      possibly created after the release) gives Fork_P (A2); agreement of C_inf with the P_rho view at a height puts
      every commitment of C_inf's block at an ordinal below the cap into T_P (B1); disagreement is Fork_P (B2).
      Truncation: with bodies of 1 to 3 commitments and a cap of 2 per height, and verdicts that may be wrong (as in a
      masked game), |T_P| <= heights * cap on every transcript, while the untruncated set exceeds it on some.
  F5  BAD(iii) scope: over every combination of spending path (the committed fallback leaf under B, or a tree other
      than the owner's), signature before the first acceptance, and acceptance pattern (final chain, mempool only,
      a block later disconnected), the fallback-leaf disjunct lies in Forge^acc and strictly; the other-tree disjunct
      is not in Forge^acc and lies in the tree-opening event.
  F6  Figures: N_e, 64 N_e and the record terms that quote them.
  F7  Text: the revision-15 and revision-13 passages are in the notes, the replaced passages are gone, and no note
      claims human review.
"""
import itertools
import os
from decimal import Decimal, getcontext

getcontext().prec = 60
DEC = Decimal
RESULTS = []
HERE = os.path.dirname(os.path.abspath(__file__))
INF = 99
TAU1 = 2
TX = 3
TIMES = (INF, 0, 2)


def say(s=""):
    print(s)


def check(label, ok):
    RESULTS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + label)


LN2 = DEC(2).ln()


def log2(x):
    return DEC(x).ln() / LN2


def tname(t):
    return "N" if t == INF else str(t)


def h0_configs():
    # one candidate at h0: (pub, valid, verdict time)
    out = []
    for pub in TIMES:
        for valid in (0, 1):
            for vt in TIMES:
                if vt != INF and (pub == INF or vt < pub):
                    continue
                out.append((pub, valid, vt))
    return out


def h1_configs(pub_a0, pub_b0):
    # one candidate at h1: (pub, valid on a0, valid on b0, verdict time on a0, verdict time on b0)
    out = []
    for pub in TIMES:
        for va, vb in itertools.product((0, 1), repeat=2):
            for ta in TIMES:
                if ta != INF and (pub == INF or pub_a0 == INF or ta < max(pub, pub_a0)):
                    continue
                for tb in TIMES:
                    if tb != INF and (pub == INF or pub_b0 == INF or tb < max(pub, pub_b0)):
                        continue
                    out.append((pub, {"a0": va, "b0": vb}, {"a0": ta, "b0": tb}))
    return out


def order(cands, limit):
    # candidates published strictly before limit, in publication order (time, then name)
    return sorted((c for c in cands if cands[c]["pub"] < limit), key=lambda c: (cands[c]["pub"], c))


def valid(cands, c, prefix):
    v = cands[c]["valid"]
    return v if prefix is None else v[prefix]


def vtime(cands, c, prefix):
    t = cands[c]["vt"]
    return t if prefix is None else t[prefix]


def first_valid(cands, prefix, limit):
    for c in order(cands, limit):
        if valid(cands, c, prefix):
            return c
    return None


def proc(cands, prefix, limit):
    # earliest candidate published before limit with a positive verdict, given before limit, on prefix
    for c in order(cands, limit):
        if vtime(cands, c, prefix) < limit and valid(cands, c, prefix):
            return c
    return None


def td_cond(cands, prefix, limit):
    od = order(cands, limit)
    if all(vtime(cands, c, prefix) < limit and not valid(cands, c, prefix) for c in od):
        return True  # (b): every candidate judged invalid, or no candidate
    for i, c in enumerate(od):
        if vtime(cands, c, prefix) < limit and valid(cands, c, prefix):
            return all(vtime(cands, d, prefix) < limit and not valid(cands, d, prefix) for d in od[:i])
    return False


def tv(cands, prefix, limit):
    return any(vtime(cands, c, prefix) < limit and valid(cands, c, prefix) for c in order(cands, limit))


def lcb(cands, prefix, limit):
    return sum(1 for c in order(cands, limit) if valid(cands, c, prefix)) <= 1


def av(cands, prefix, limit):
    return any(valid(cands, c, prefix) for c in order(cands, limit))


def runs():
    for ca, cb in itertools.product(h0_configs(), repeat=2):
        C0 = {"a0": {"pub": ca[0], "valid": ca[1], "vt": ca[2]}, "b0": {"pub": cb[0], "valid": cb[1], "vt": cb[2]}}
        for da, db in itertools.product(h1_configs(ca[0], cb[0]), repeat=2):
            C1 = {"a1": {"pub": da[0], "valid": da[1], "vt": da[2]}, "b1": {"pub": db[0], "valid": db[1], "vt": db[2]}}
            yield C0, C1


def analyse(C0, C1):
    r = {}
    s0 = first_valid(C0, None, TAU1)
    s1 = None if s0 is None else first_valid(C1, s0, TAU1)
    r["star"] = (s0, s1)
    p0 = proc(C0, None, TAU1)
    p1 = None if p0 is None else proc(C1, p0, TAU1)
    r["P"] = (p0, p1)
    u0 = proc(C0, None, TX)
    u1 = None if u0 is None else proc(C1, u0, TX)
    r["U"] = (u0, u1)
    # premises at rho_1, height by height, on the true prefix
    l0_h0 = td_cond(C0, None, TAU1) or (tv(C0, None, TAU1) and lcb(C0, None, TAU1))
    if s0 is None:
        l0_h1 = True  # the TD condition holds: the prefix holds a placeholder
        td_h1 = True
        av_h1 = False
    else:
        l0_h1 = td_cond(C1, s0, TAU1) or (tv(C1, s0, TAU1) and lcb(C1, s0, TAU1))
        td_h1 = td_cond(C1, s0, TAU1)
        av_h1 = av(C1, s0, TAU1)
    r["L0"] = l0_h0 and l0_h1
    r["TD"] = td_cond(C0, None, TAU1) and td_h1
    r["AV"] = av(C0, None, TAU1) and av_h1
    r["L"] = r["L0"] and r["AV"]
    r["TV"] = tv(C0, None, TAU1) and (s0 is not None and tv(C1, s0, TAU1))
    r["CBfail"] = (not lcb(C0, None, TAU1)) or (s0 is not None and not lcb(C1, s0, TAU1))
    return r


def finals(C0, C1):
    for c0 in ("a0", "b0", "X0"):
        if c0 != "X0" and not C0[c0]["valid"]:
            continue
        opts = ("Y1",) if c0 == "X0" else ("a1", "b1", "Y1")
        for c1 in opts:
            if c1 != "Y1" and not C1[c1]["valid"][c0]:
                continue
            yield c0, c1


def differs(final, v):
    return [final[h] != v[h] or v[h] is None for h in (0, 1)]


def fork(final, v):
    return any(differs(final, v))


def pub_of(C0, C1, blk):
    if blk in C0:
        return C0[blk]["pub"]
    if blk in C1:
        return C1[blk]["pub"]
    return INF  # a block with another header: never published before t(X) in this toy


def describe(C0, C1):
    parts = []
    for C in (C0, C1):
        for c in sorted(C):
            d = C[c]
            if isinstance(d["valid"], dict):
                parts.append(f"{c}(pub {tname(d['pub'])}, valid a0/b0 {d['valid']['a0']}{d['valid']['b0']}, "
                             f"verdict a0/b0 {tname(d['vt']['a0'])}/{tname(d['vt']['b0'])})")
            else:
                parts.append(f"{c}(pub {tname(d['pub'])}, valid {d['valid']}, verdict {tname(d['vt'])})")
    return "; ".join(parts)


def main_toy():
    st = dict(runs=0, finals=0, L0=0, L=0, TD=0,
              U_wrong_L0=0, U_wrong_L=0, U_wrong_TD=0, forkU_ne_L0=0, forkU_ne_L=0, a2_fail_U=0,
              P_wrong_L0=0, forkP_ne_L0=0, forkP_ne_L=0,
              off_ne=0, off_P_not_F=0, off_F_not_P=0, off_ne_cb=0, off_ne_tv=0,
              a2_fail_P=0, b1_fail=0, b2_fail=0, incl_fail=0)
    example_F1 = None
    example_AB = None
    for C0, C1 in runs():
        st["runs"] += 1
        r = analyse(C0, C1)
        st["L0"] += r["L0"]
        st["L"] += r["L"]
        st["TD"] += r["TD"]
        if r["L0"] and r["U"] != r["star"]:
            st["U_wrong_L0"] += 1
            st["U_wrong_L"] += r["L"]
        if r["TD"] and r["U"] != r["star"]:
            st["U_wrong_TD"] += 1
        if r["L0"] and r["P"] != r["star"]:
            st["P_wrong_L0"] += 1
        for fin in finals(C0, C1):
            st["finals"] += 1
            F = fork(fin, r["star"])
            FP = fork(fin, r["P"])
            FU = fork(fin, r["U"])
            if r["L0"]:
                if FU != F:
                    st["forkU_ne_L0"] += 1
                    st["forkU_ne_L"] += r["L"]
                    if example_F1 is None and r["TD"] and F and not FU:
                        example_F1 = (describe(C0, C1), fin, r)
                if FP != F:
                    st["forkP_ne_L0"] += 1
                    st["forkP_ne_L"] += r["L"]
                # BAD and not Fork and LP inside BAD and not Fork_P: run by run, not Fork and LP give not Fork_P
                if r["L"] and not F and FP:
                    st["incl_fail"] += 1
            else:
                if FP != F:
                    st["off_ne"] += 1
                    st["off_P_not_F"] += FP and not F
                    st["off_F_not_P"] += F and not FP
                    st["off_ne_cb"] += r["CBfail"]
                    st["off_ne_tv"] += r["TV"]
            # A2: a final block published at or after tau_1 (possibly created after the release)
            late = [pub_of(C0, C1, fin[h]) >= TAU1 for h in (0, 1)]
            if any(late) and not FP:
                st["a2_fail_P"] += 1
            if any(late) and not FU:
                st["a2_fail_U"] += 1
            # B1 / B2 at each height
            dP = differs(fin, r["P"])
            for h in (0, 1):
                if not dP[h] and fin[h] != r["P"][h]:
                    st["b1_fail"] += 1
                if dP[h] and not FP:
                    st["b2_fail"] += 1
        # round 13's A/B example: a0 first and pending, b0 judged valid, both valid; one height decides
        if (example_AB is None and C0["a0"]["pub"] == 0 and C0["b0"]["pub"] == 0 and C0["a0"]["valid"]
                and C0["b0"]["valid"] and C0["a0"]["vt"] == INF and C0["b0"]["vt"] == 0
                and r["star"][1] is not None and r["P"][1] is not None):
            example_AB = (C0, C1, r)
    return st, example_F1, example_AB


def f1_f2_f3_f4():
    st, ex, ab = main_toy()
    say(f"    toy ledger: {st['runs']:,} runs, {st['finals']:,} (run, final chain) pairs; LP0 on {st['L0']:,} runs, "
        f"L on {st['L']:,}, TD on {st['TD']:,}")
    say("F1  freezing is needed")
    if ex:
        d, fin, r = ex
        say(f"    run: {d}")
        say(f"    body* = {r['star']}, P_rho = {r['P']}, U = {r['U']}; C_inf = {fin}; TD {r['TD']}, AV {r['AV']}")
    say(f"    runs in LP0 with U != body*: {st['U_wrong_L0']:,} (in TD: {st['U_wrong_TD']:,}; in LP: {st['U_wrong_L']:,})")
    say(f"    pairs in LP0 with Fork_U != Fork: {st['forkU_ne_L0']:,} (in LP: {st['forkU_ne_L']:,})")
    say(f"    pairs where a final block published at or after tau_1 agrees with U at every height (A2 fails for U): "
        f"{st['a2_fail_U']:,}")
    check("F1 without freezing, a TD run has U != body*, Fork != Fork_U, and A2 fails for U",
          ex is not None and ex[2]["TD"] and st["U_wrong_TD"] > 0 and st["a2_fail_U"] > 0)
    say("F2  Fork_P = Fork on LP0 and on LP")
    say(f"    runs in LP0 with P_rho != body*: {st['P_wrong_L0']}; pairs in LP0 with Fork_P != Fork: "
        f"{st['forkP_ne_L0']} (in LP: {st['forkP_ne_L']}); pairs with BAD-side inclusion failing: {st['incl_fail']}")
    check("F2 on every LP0 run P_rho = body*, and on every final chain Fork_P = Fork",
          st["P_wrong_L0"] == 0 and st["forkP_ne_L0"] == 0 and st["incl_fail"] == 0 and st["L"] > 0)
    say("F3  off L0")
    say(f"    pairs with Fork_P != Fork: {st['off_ne']:,} (Fork_P and not Fork: {st['off_P_not_F']:,}; "
        f"Fork and not Fork_P: {st['off_F_not_P']:,}); of them with a local CB failure {st['off_ne_cb']:,}, with TV "
        f"at both heights {st['off_ne_tv']:,}")
    ok_ab = False
    if ab:
        C0, C1, r = ab
        fa = [(fin, fork(fin, r["star"]), fork(fin, r["P"])) for fin in finals(C0, C1)
              if fin in (r["star"], r["P"])]
        say(f"    round 13's A/B example at h0 (a0 first and pending, b0 judged valid, both valid): body* = "
            f"{r['star']}, P_rho = {r['P']}, LP0 {r['L0']}")
        for fin, F, FP in fa:
            say(f"      C_inf = {fin}: Fork {F}, Fork_P {FP}")
        ok_ab = (r["star"][0] == "a0" and r["P"][0] == "b0" and not r["L0"]
                 and any(F and not FP for _, F, FP in fa) and any(FP and not F for _, F, FP in fa))
    check("F3 off LP0 the two events differ in both directions, round 13's example included",
          st["off_P_not_F"] > 0 and st["off_F_not_P"] > 0 and ok_ab)
    say("F4  extraction without premises")
    say(f"    A2 failures for P_rho: {st['a2_fail_P']}; B1 failures: {st['b1_fail']}; B2 failures: {st['b2_fail']}")
    trunc_ok, trunc_over, n = truncation_toy()
    say(f"    truncation toy: {n:,} transcripts; |T_P| <= heights * cap on all: {trunc_ok}; untruncated set above "
        f"heights * cap on {trunc_over:,}")
    check("F4 A2, B1 and B2 hold for Fork_P on every run, and truncation caps |T_P| on every transcript",
          st["a2_fail_P"] == 0 and st["b1_fail"] == 0 and st["b2_fail"] == 0 and trunc_ok and trunc_over > 0)


def truncation_toy():
    # one field, two heights, one candidate per height with a body of 1 to 3 commitments from {0, 1, 2, 3},
    # a verdict that may be positive or negative whatever the body (a masked game's verdict may be wrong),
    # cap = 2 ordinals per height; T_P = the first cap commitments of the P-selected bodies.
    cap, heights = 2, 2
    bodies = [b for k in (1, 2, 3) for b in itertools.product(range(6), repeat=k)]
    ok, over, n = True, 0, 0
    for b0, b1 in itertools.product(bodies, repeat=2):
        for v0, v1 in itertools.product((0, 1), repeat=2):
            n += 1
            sel = []
            if v0:
                sel.append(b0)
                if v1:
                    sel.append(b1)
            t_trunc = set()
            t_full = set()
            for (h, b) in enumerate(sel):
                t_trunc |= {(h, o, c) for o, c in enumerate(b) if o < cap}
                t_full |= {(h, o, c) for o, c in enumerate(b)}
            ok &= len(t_trunc) <= heights * cap
            over += len(t_full) > heights * cap
    return ok, over, n


def f5():
    say("F5  BAD(iii) scope")
    n = 0
    leaf_in = leaf_strict = other_in_forge = other_in_tree = 0
    leaf_total = other_total = 0
    for path in ("leafB", "other"):
        for signed_before_first in (0, 1):
            for pattern in ("final", "mempool", "disconnected", "final+mempool-first"):
                n += 1
                accepted_somewhere = True
                reaches_final = pattern in ("final", "final+mempool-first")
                bad3 = reaches_final and (path == "other" or (path == "leafB" and not signed_before_first))
                forge_acc = path == "leafB" and accepted_somewhere and not signed_before_first
                tree_open = path == "other"
                if bad3 and path == "leafB":
                    leaf_total += 1
                    leaf_in += forge_acc
                if bad3 and path == "other":
                    other_total += 1
                    other_in_forge += forge_acc
                    other_in_tree += tree_open
                if forge_acc and not bad3:
                    leaf_strict += 1
    say(f"    {n} combinations; fallback-leaf disjunct: {leaf_total} cases, {leaf_in} in Forge^acc; Forge^acc cases "
        f"outside BAD(iii): {leaf_strict}")
    say(f"    other-tree disjunct: {other_total} cases, {other_in_forge} in Forge^acc, {other_in_tree} in the "
        f"tree-opening event")
    check("F5 only the fallback-leaf disjunct lies in Forge^acc (strictly); the other-tree disjunct is a tree-opening event",
          leaf_in == leaf_total > 0 and leaf_strict > 0 and other_in_forge == 0 and other_in_tree == other_total > 0)


def f6():
    say("F6  figures")
    P_max, cap = 144, 6553
    Ne = P_max * cap
    T = 64 * Ne
    say(f"    N_e = {P_max} * {cap} = {Ne:,}; log2 N_e = {log2(Ne):.6f}; 64 N_e = {T:,}; log2 64 N_e = {log2(T):.6f}")
    q = DEC(2) ** 128
    cl = log2(64 * q * Ne) - 320
    qr = log2(8 * (q + 1) ** 2 * T) - 320
    say(f"    classical record term 64 q_c N_e 2^-320 at q_c = 2^128: 2^{cl:.6f}")
    say(f"    quantum record term 8 (Q + 1)^2 64 N_e 2^-320 at Q = 2^128: 2^{qr:.6f}")
    # content binding (PROOF-E2-E2E.md 6.4): 8 (Q + 1)^2 2^16 2^-256 <= Q 2^-128 iff (Q + 1)^2 <= Q 2^109
    x = 2 ** 109
    qmax = x - 2
    while (qmax + 1) ** 2 > qmax * x:
        qmax -= 1
    ok_next = all((q + 1) ** 2 > q * x for q in range(qmax + 1, qmax + 1000))
    say(f"    content binding, 2^16 targets: last integer Q meeting the criterion = 2^109 - {x - qmax}; "
        f"none of the next 999 integers meets it: {ok_next}")
    check("F6 N_e = 943,632 < 2^19.85, 64 N_e < 2^25.85, record terms 2^-166.15 (classical) and 2^-35.15 (quantum), "
          "content-binding certificate up to 2^109 - 3",
          Ne == 943632 and log2(Ne) < DEC("19.85") and log2(T) < DEC("25.85")
          and round(cl, 2) == DEC("-166.15") and round(qr, 2) == DEC("-35.15") and x - qmax == 3 and ok_next)


def f7():
    say("F7  text")
    rd = lambda f: " ".join(open(os.path.join(HERE, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md")
    qrom = rd("PROOF-E2-QROM.md")
    e2e = rd("PROOF-E2-E2E.md")
    need = [
        (main, "Status: revision 15 (2026-12-05)"), (main, "renamed here because L is the number of epochs per address"), (main, "### 14.16 Revision 15 (external review round 14)"),
        (main, "**The release-frozen procedure and the internal event Fork_P (revision 15"),
        (main, "**Lemma FP (revision 15). Status: proved in draft.**"),
        (main, "Pr[BAD and not Fork and LP] <= Pr[BAD and not Fork_P] <= B(Q)"), (qrom, "**Why Fork_P (revision 13, external review round 14).**"),
        (main, "that holds only under premise **TD**, or **TV with CB**, below"),
        (main, "strictly before tau_rho"), (main, "proof_e2_r15.py"),
        (main, "Only the first disjunct of BAD(iii), a spend through the committed fallback leaf"),
        (qrom, "Status: revision 13 of this file (2026-12-05)"), (qrom, "## 28. Revision 13: external review round 14"),
        (qrom, "E'' = BAD_rest and not Fork_P and not B_treeown"), (qrom, "Pr[BAD and not Fork_P] <="),
        (qrom, "T_P(X)"), (qrom, "Pr_{E_ideal^TB}[(BAD_rest or Spoof) and not Fork_P]"),
    ]
    gone = [
        (main, "carries an honest validator's public positive verdict on pi_h before the opening, else a placeholder"),
        (main, "that holds only under premise **TD** below (revision 14, external review round 13), because"),
        (main, "**A final-chain fallback violation, BAD(iii), is contained in Forge^acc** of"),
        (qrom, "E'' = BAD_rest and not Fork and not B_treeown,"),
        (qrom, "E'' = BAD_rest and not Fork. Lemma H"),
    ]
    miss = [s for t, s in need if s not in t]
    stale = [s for t, s in gone if s in t]
    say(f"    missing: {miss or 'none'}")
    say(f"    stale: {stale or 'none'}")
    for name, t in (("PROOF-E2.md", main), ("PROOF-E2-QROM.md", qrom), ("PROOF-E2-E2E.md", e2e)):
        bad = [p for p in ("has been reviewed by a human", "reviewed by a human cryptographer and",
                           "human review is complete") if p in t]
        say(f"    {name}: claims of human review: {bad or 'none'}")
        stale += bad
    check("F7 the round-14 answers are in the notes, the replaced passages are gone, and no note claims human review",
          not miss and not stale)


if __name__ == "__main__":
    f1_f2_f3_f4()
    f5()
    f6()
    f7()
    say(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
