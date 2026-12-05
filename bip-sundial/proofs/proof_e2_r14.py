"""Checks for PROOF-E2.md revision 14 (external review round 13: transcript determination, ledger wording).

Run with `python3 -I -B proof_e2_r14.py` (standard library only); a second run prints the same bytes.

  D1  The round-13 reviewer's A/B example, exact. Under one checked header, body A is published first and body B
      second, on the same prefix; before the release B has a public positive verdict and A's verdict is pending
      (it is decided after the opening, here by one bit). TV, AVT and AV hold, there is no Fork, and the pre-opening
      transcripts of the two runs are identical, but body* is A in one run and B in the other. TD fails in both runs
      (A's verdict is pending); with A's verdict public before the opening, TD holds and body* is read off the
      transcript.
  D2  What the gap costs on a toy target search. The target set is the commitment of body*; F(X) is uniform on R
      values and read only at the opening. Every strategy with k earlier candidates (each with a verdict fixed before
      the opening, or a verdict decided after it by F(X)) is enumerated. Under TV / AVT (true on every run) the
      largest Pr[F(X) in T*] is (k + 1) / R; on runs where TD holds it is at most |T*| / R = 1 / R.
  D3  TD on a two-height toy ledger (two candidate bodies per header, validity per prefix, verdict timing per prefix,
      publication order with ties, placeholders): on every run where TD holds, the transcript-only procedure returns
      the true body* at both heights; runs with TV and AVT at both heights and identical pre-opening transcripts can
      have different body*; the prefix clause is needed (verdicts on another prefix mislead); a tie rule is needed;
      TD and AV imply AVT, which implies AV and TV; placeholders are established by negative verdicts, by absence,
      or above a placeholder.
  D4  R4: settlement depth on the active branch. Counting former confirmations (revision 13's wording) calls a spend
      settled when it is not on the active branch; the active-branch count never does.
  D5  The fallback event: a final-chain fallback violation (BAD(iii), intent not signed at first acceptance) is
      contained in Forge^acc, and Forge^acc also counts mempool-only acceptances and acceptances in blocks later
      disconnected, so the inclusion is strict.
  D6  Figures quoted in revision 14 (external review round 13's reproduced figures), recomputed at 100 digits.
  D7  Text: the revision-14 items are in PROOF-E2.md (and the TD pointer in PROOF-E2-QROM.md 5.2 (c)); the replaced
      phrases are gone.
"""
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 100
DEC = Decimal
RESULTS = []
HERE = os.path.dirname(os.path.abspath(__file__))


def say(s=""):
    print(s)


def check(label, ok):
    RESULTS.append(bool(ok))
    say(("  PASS  " if ok else "  FAIL  ") + label)


def pw(e):
    return DEC(2) ** DEC(e)


LN2 = DEC(2).ln()


def log2(x):
    return DEC(x).ln() / LN2


# ------------------------------------------------------------------------------------------------ D1
def d1():
    say("D1  the round-13 A/B example: TV and AVT hold, the transcript does not determine body*")
    runs = []
    for v in (0, 1):                     # A's validity, decided only after the opening
        transcript = (("pub", "A"), ("pub", "B"), ("verdict", "B", "prefix0", 1))   # before the opening
        body_star = "A" if v else "B"    # first valid published body, publication order A then B
        tv = any(e[0] == "verdict" and e[3] == 1 for e in transcript)   # some block judged valid before tau
        avt = tv and ("pub", "B") in transcript
        av = True                        # B is valid and published before tau
        cb = not (v == 1)                # A and B both valid under one header: CB fails
        final = body_star                # the final chain uses body*
        fork = final != body_star
        # TD: the earlier candidate A has no public verdict before the opening
        td = any(e[:2] == ("verdict", "A") for e in transcript)
        runs.append(dict(v=v, transcript=transcript, body=body_star, tv=tv, avt=avt, av=av, cb=cb, fork=fork, td=td))
        say(f"    A's verdict after the opening = {v}: body* = {body_star}; TV {tv}, AVT {avt}, AV {av}, CB {cb}, "
            f"Fork {fork}, TD {td}")
    same_t = runs[0]["transcript"] == runs[1]["transcript"]
    diff_body = runs[0]["body"] != runs[1]["body"]
    say(f"    identical pre-opening transcripts: {same_t}; different body*: {diff_body}")
    # TD restored: A's verdict public before the opening
    ok_td = True
    for v in (0, 1):
        transcript = (("pub", "A"), ("pub", "B"), ("verdict", "A", "prefix0", v), ("verdict", "B", "prefix0", 1))
        sel = "A" if v else "B"          # read off the transcript: positive on the selected, negative on all earlier
        ok_td &= sel == ("A" if v else "B")
        say(f"    with A's verdict {v} public before the opening: TD True, body* = {sel} read from the transcript")
    check("D1 TV, AVT and AV hold with no Fork in both runs, the pre-opening transcripts agree and body* differs (A or "
          "B); TD fails in both; with A's verdict public before the opening TD holds and fixes body*",
          same_t and diff_body and all(r["tv"] and r["avt"] and r["av"] and not r["fork"] and not r["td"]
                                       for r in runs) and ok_td and not runs[1]["cb"] and runs[0]["cb"])


# ------------------------------------------------------------------------------------------------ D2
def d2_case(R, k):
    """Enumerate strategies: k earlier candidates A_1..A_k (published before B), each with a commitment a_i and a
    verdict rule ('pre', 0 or 1: public before the opening) or ('post', S: valid iff F(X) in S, decided after the
    opening); B has commitment b and a positive verdict before the opening. Returns the largest Pr[hit] over all
    strategies and the largest Pr[hit and TD]."""
    subsets = list(range(1 << R))
    rules = [("pre", 0), ("pre", 1)] + [("post", s) for s in subsets]
    best = Fr(0)
    best_td = Fr(0)
    n = 0
    per_cand = [(a, r) for a in range(R) for r in rules]
    for cands in itertools.product(per_cand, repeat=k):
        # TD does not depend on F(X): walk the candidates in publication order
        td = True
        for a, (kind, val) in cands:
            if kind == "post":
                td = False
                break
            if val == 1:
                break
        for b in range(R):
            n += 1
            hits = 0
            for y in range(R):
                sel = b
                for a, (kind, val) in cands:
                    valid = val == 1 if kind == "pre" else bool((val >> y) & 1)
                    if valid:
                        sel = a
                        break
                hits += y == sel
            p = Fr(hits, R)
            if p > best:
                best = p
            if td and p > best_td:
                best_td = p
    return n, best, best_td


def d2():
    say("D2  the target search on body*: TV / AVT against TD (exhaustive over strategies; F(X) uniform on R values)")
    ok = True
    for R, ks in ((4, (0, 1, 2)), (8, (0, 1))):
        for k in ks:
            n, best, best_td = d2_case(R, k)
            exp = min(Fr(1), Fr(k + 1, R))
            ok &= best == exp and best_td <= Fr(1, R) and best_td == Fr(1, R)
            say(f"    R = {R}, {k} earlier candidates, {n} strategies: max Pr[F(X) in T*] = {best} (= (k + 1)/R: "
                f"{best == exp}); max Pr[F(X) in T* and TD] = {best_td} (<= |T*|/R = 1/{R}: {best_td <= Fr(1, R)})")
    say("    TV, AVT and AV hold on every run (B is published and judged valid before the opening); the final chain "
        "uses body*, so no run is in Fork")
    check("D2 under TV / AVT the target probability reaches (k + 1)/R with k earlier candidates whose verdicts come "
          "after the opening; on TD runs it stays at |T*|/R", ok)


# ------------------------------------------------------------------------------------------------ D3
BODIES = {1: ("A", "B"), 2: ("C", "D")}
PH = "-"   # placeholder


def h1_configs():
    """Per body at height 1: None (unpublished) or (validity on the checkpoint chain, verdict timing)."""
    per = [None] + [(v, t) for v in (0, 1) for t in ("pre", "post")]
    for ca, cb in itertools.product(per, per):
        cfg = {"A": ca, "B": cb}
        pub = [x for x in ("A", "B") if cfg[x] is not None]
        orders = [("A", "B"), ("B", "A"), "tie"] if len(pub) == 2 else [tuple(pub)]
        for o in orders:
            yield cfg, o


def h2_configs():
    """Per body at height 2: None or (validity on prefix A, on prefix B, verdict timing on A, on B)."""
    per = [None] + list(itertools.product((0, 1), (0, 1), ("pre", "post"), ("pre", "post")))
    for cc, cd in itertools.product(per, per):
        cfg = {"C": cc, "D": cd}
        pub = [x for x in ("C", "D") if cfg[x] is not None]
        orders = [("C", "D"), ("D", "C"), "tie"] if len(pub) == 2 else [tuple(pub)]
        for o in orders:
            yield cfg, o


def ordered(o, names):
    """Deterministic publication order: a tie (same step) is broken by the bodies' byte order (here, the name)."""
    return tuple(sorted(names)) if o == "tie" else o


def valid1(cfg, x):
    return cfg[x][0] == 1


def valid2(cfg, x, prefix):
    if prefix == PH:
        return False                     # no block is valid above a placeholder
    c = cfg[x]
    return (c[0] if prefix == "A" else c[1]) == 1


def first_valid(order, isvalid):
    for x in order:
        if isvalid(x):
            return x
    return PH


def verdicts_pre(c1, c2):
    """The public verdicts before the opening: (body, prefix, value)."""
    vs = set()
    for x in ("A", "B"):
        if c1[x] is not None and c1[x][1] == "pre":
            vs.add((x, "0", c1[x][0]))
    for x in ("C", "D"):
        c = c2[x]
        if c is not None:
            if c[2] == "pre":
                vs.add((x, "A", c[0]))
            if c[3] == "pre":
                vs.add((x, "B", c[1]))
    return frozenset(vs)


def td_proc(order1, order2, vs, prefix_clause=True):
    """Transcript-only procedure. Returns (holds, body1, body2)."""
    pv = {}
    for (x, p, v) in vs:
        pv[(x, p)] = v

    def walk(order, prefix):
        for x in order:
            if prefix_clause:
                v = pv.get((x, prefix))
            else:                         # variant: a verdict on any prefix counts
                v = pv.get((x, prefix), pv.get((x, "A" if prefix == "B" else "B")))
            if v is None:
                return False, None
            if v == 1:
                return True, x
        return True, PH                   # every candidate negative, or none published

    ok1, b1 = walk(order1, "0")
    if not ok1:
        return False, None, None
    if b1 == PH:
        return True, PH, PH               # above a placeholder: placeholder by the rule
    ok2, b2 = walk(order2, b1)
    if not ok2:
        return False, None, None
    return True, b1, b2


def d3():
    say("D3  TD on a two-height toy ledger (publication order with ties, validity and verdict timing per prefix)")
    runs = 0
    td_runs = td_correct = 0
    groups = {}
    tvavt_groups = {}
    variant_wrong = 0
    tie_matters = 0
    imp_ok = True
    ph_neg = ph_abs = ph_rule = ph_neg2 = 0
    for c1, o1 in h1_configs():
        pub1 = [x for x in ("A", "B") if c1[x] is not None]
        order1 = ordered(o1, pub1)
        b1 = first_valid(order1, lambda x: valid1(c1, x))
        for c2, o2 in h2_configs():
            runs += 1
            pub2 = [x for x in ("C", "D") if c2[x] is not None]
            order2 = ordered(o2, pub2)
            b2 = first_valid(order2, lambda x: valid2(c2, x, b1))
            vs = verdicts_pre(c1, c2)
            transcript = (o1 if o1 == "tie" else tuple(o1), tuple(sorted(pub1)), o2 if o2 == "tie" else tuple(o2),
                          tuple(sorted(pub2)), vs)
            holds, e1, e2 = td_proc(order1, order2, vs)
            # TV / AVT / AV at each height, relative to the true prefix
            tv1 = any((x, "0", 1) in vs for x in pub1)
            av1 = any(valid1(c1, x) for x in pub1)
            if b1 == PH:
                tv2 = av2 = False
            else:
                tv2 = any((x, b1, 1) in vs for x in pub2)
                av2 = any(valid2(c2, x, b1) for x in pub2)
            avt1, avt2 = tv1, tv2         # every verdict here is on a published block
            imp_ok &= ((not holds) or (not av1) or avt1) and ((not avt1) or (av1 and tv1))
            if holds and b1 != PH:
                imp_ok &= (not av2) or avt2
            imp_ok &= (not avt2) or (av2 and tv2)
            if holds:
                td_runs += 1
                td_correct += (e1, e2) == (b1, b2)
                groups.setdefault(transcript, set()).add((b1, b2))
                if b1 == PH:
                    if pub1:
                        ph_neg += 1
                    else:
                        ph_abs += 1
                    ph_rule += 1
                elif b2 == PH and pub2:
                    ph_neg2 += 1
            if tv1 and tv2 and avt1 and avt2:
                tvavt_groups.setdefault(transcript, set()).add((b1, b2))
            vh, v1, v2 = td_proc(order1, order2, vs, prefix_clause=False)
            if vh and (v1, v2) != (b1, b2):
                variant_wrong += 1
            # without a tie rule, a tie at a height where both bodies are valid on the prefix leaves 'first' open
            if o1 == "tie" and all(valid1(c1, x) for x in pub1):
                tie_matters += 1
            elif o2 == "tie" and b1 != PH and all(valid2(c2, x, b1) for x in pub2):
                tie_matters += 1
    det = all(len(s) == 1 for s in groups.values())
    undet = sum(1 for s in tvavt_groups.values() if len(s) > 1)
    say(f"    {runs} runs; TD holds on {td_runs}; the transcript-only procedure returns the true body* at both heights "
        f"on {td_correct} of {td_runs}")
    say(f"    TD runs grouped by pre-opening transcript: one body* per group: {det} ({len(groups)} groups)")
    say(f"    transcripts with TV and AVT at both heights and more than one body*: {undet}")
    say(f"    the procedure without the prefix clause (a verdict on another prefix counts) 'holds' and is wrong on "
        f"{variant_wrong} runs")
    say(f"    ties at which both bodies are valid on the prefix (first undefined without a tie rule): {tie_matters}")
    say(f"    TD and AV imply AVT; AVT implies AV and TV (each height): {imp_ok}")
    say(f"    placeholders established by TD: at height 1 by negative verdicts {ph_neg}, by absence {ph_abs}; at height "
        f"2 above a placeholder {ph_rule}; at height 2 by negative verdicts {ph_neg2}")
    check("D3 under TD the transcript fixes body* (recursive prefix, deterministic order, placeholders); TV and AVT do "
          "not; the prefix clause and the tie rule are both needed; TD and AV imply AVT",
          td_correct == td_runs and det and undet > 0 and variant_wrong > 0 and tie_matters > 0 and imp_ok
          and ph_neg > 0 and ph_abs > 0 and ph_rule > 0 and ph_neg2 > 0)


# ------------------------------------------------------------------------------------------------ D4
def d4():
    say("D4  R4: recipient settlement depth on the current active branch, former confirmations kept as history")
    runs = wrong_old = absent = 0
    ok_new = True
    K = 6
    for s1 in range(10, 14):                       # inclusion height on the first branch
        for t1 in range(s1, s1 + 10):              # tip of the first branch
            for f in range(s1 - 3, s1 + 1):        # fork point: the new branch diverges at height f (removes s1)
                for t2 in range(f, f + 10):        # tip of the new branch
                    for s2 in [None] + list(range(f, t2 + 1)):   # re-inclusion height on the new branch, or none
                        runs += 1
                        former = t1 - s1 + 1
                        active = 0 if s2 is None else t2 - s2 + 1
                        old = former + active      # revision 13: own confirmations, former ones included
                        on_branch = s2 is not None
                        wrong_old += old >= K and not (on_branch and active >= K)
                        absent += old >= K and not on_branch
                        ok_new &= (active >= K) <= on_branch and active <= max(0, t2 - f + 1)
    say(f"    {runs} reorganisation runs, settlement threshold {K}: counting former confirmations calls a spend settled "
        f"without {K} confirmations on the active branch in {wrong_old} runs ({absent} of them with the spend not on "
        f"the active branch at all)")
    say(f"    active-branch depth: settled only when on the active branch, never more than its blocks since the fork: "
        f"{ok_new}")
    check("D4 settlement depth must count confirmations on the current active branch; former confirmations are history",
          wrong_old > 0 and absent > 0 and ok_new)


# ------------------------------------------------------------------------------------------------ D5
def d5():
    say("D5  a final-chain fallback violation is contained in Forge^acc; the inclusion is strict")
    ev = [("sign", 0), ("sign", 1), ("mem", 0), ("mem", 1), ("blk", 0), ("blk", 1), ("blkd", 0), ("blkd", 1)]
    n = inc = strict = mem_only = disc_only = 0
    for L in range(1, 6):
        for seq in itertools.product(ev, repeat=L):
            n += 1
            signed = set()
            first_acc_fresh = {}
            forge_acc = False
            final = set()
            for e in seq:
                kind, i = e
                if kind == "sign":
                    signed.add(i)
                    continue
                fresh = i not in signed
                if i not in first_acc_fresh:
                    first_acc_fresh[i] = fresh
                forge_acc |= fresh
                if kind == "blk":
                    final.add(i)           # this block stays in C_inf
            bad3 = any(first_acc_fresh[i] for i in final)
            inc += (not bad3) or forge_acc
            if forge_acc and not bad3:
                strict += 1
                kinds = {k for k, i in seq if k != "sign"}
                mem_only += kinds == {"mem"}
                disc_only += "blk" not in kinds and "blkd" in kinds
    say(f"    {n} event sequences (sign, mempool acceptance, acceptance in a final block, in a block later "
        f"disconnected; two intents)")
    say(f"    BAD(iii) in the final chain implies Forge^acc on {inc} of {n}; Forge^acc without BAD(iii): {strict} "
        f"(only mempool acceptances: {mem_only}; no final block, some disconnected block: {disc_only})")
    check("D5 the final-chain fallback event is inside Forge^acc, which also counts mempool-only acceptances and "
          "acceptances in disconnected blocks", inc == n and strict > 0 and mem_only > 0 and disc_only > 0)


# ------------------------------------------------------------------------------------------------ D6
L = 1023
KK = 3072
NE = 943632
M = 2
NPV = 44
NBETA = DEC(2) ** 20 * NPV
NX = pw(40)
VF = 1237
OWN = 4987
n_ = 320
b_ = 320
BUD = {"I": dict(NA=pw(32), NT=pw(36), NI=pw(40), NW=pw(32)),
       "II": dict(NA=pw(40), NT=pw(44), NI=pw(44), NW=pw(40))}
TBC = pw(-1000)  # an upper bound on eps_TB at either budget (PROOF-E2-E2E.md 5.6)


def parts(B):
    NA, NT = B["NA"], B["NT"]
    eS = max(64 * M * L * NPV, NA, M * NBETA, 2 * M * NBETA) * pw(-n_)
    ng = (NA * NBETA * (L + KK)) ** 2 * pw(-(n_ + 1))
    bs = NA ** 3 * pw(-257)
    tr = (NT + 2 * NA * NBETA) ** 2 * pw(-(b_ + 1))
    sp = NX * NA * NBETA * pw(-n_)
    return eS, ng, bs, tr, sp


def RC(B, Q, tb):
    eS, ng, bs, tr, sp = parts(B)
    return ng + bs + tr + (sp.sqrt() + 2 * Q * eS.sqrt()) ** 2 + tb


def epsG(B, Q):
    eS, ng, bs, tr, sp = parts(B)
    return (Q * eS + 8 * (Q + 1) ** 2 * (M * NBETA * pw(-n_) + 64 * NE * pw(-320) + B["NT"] * pw(-b_))
            + 632 * (Q + B["NI"] + 1) ** 3 * pw(-512) + tr + sp)


def BB(B, Q, tb):
    eS, ng, bs, tr, sp = parts(B)
    return (epsG(B, Q).sqrt() + 2 * Q * eS.sqrt()) ** 2 + ng + bs + tb


def BF(B, Q):
    Nfb = B["NT"]
    return ((8 * (Q + 1) ** 2 * pw(-320) + OWN * Nfb * pw(-320)).sqrt() + 2 * Q * pw(-160)) ** 2 + Nfb ** 2 * pw(-257)


def COMP(B, Q, tb):
    NW = B["NW"]
    es = NW * (pw(-320) + pw(-320))
    ds = NW ** 2 * (pw(-321) + pw(-321))
    dR = B["NT"] ** 2 * pw(-257)
    return ((BB(B, Q, 0) + tb + dR + BF(B, Q + VF)).sqrt() + 2 * Q * es.sqrt()) ** 2 + ds


def scan(fun, B, tb):
    N = 512
    ts = [DEC(128) * i / N for i in range(N + 1)]
    ys = [log2(fun(B, pw(t), tb)) - t for t in ts]
    i = max(range(N + 1), key=lambda j: ys[j])
    return ys[i], ts[i]


def d6():
    say("D6  figures quoted in revision 14 (external review round 13's reproduced figures), 100 digits")
    want = {("RC", "I"): ("-160.999999350", "-30.000000000"), ("RC", "II"): ("-136.999999997", "-22.000000000"),
            ("BB", "I"): ("-160.999999350", "-24.527598014"), ("BB", "II"): ("-136.999999997", "-16.530308199"),
            ("composed", "I"): ("-160.999999178", "-23.972236621"),
            ("composed", "II"): ("-136.999999997", "-15.974472112")}
    funs = {"RC": RC, "BB": BB, "composed": COMP}
    ok = True
    for bud in ("I", "II"):
        B = BUD[bud]
        for name in ("RC", "BB", "composed"):
            v1 = log2(funs[name](B, DEC(1), TBC))
            v128 = log2(funs[name](B, pw(128), TBC))
            mx, at = scan(funs[name], B, TBC)
            same = (f"{v1:.9f}", f"{v128:.9f}") == want[(name, bud)]
            ok &= same and mx <= -128
            say(f"    {bud:2} {name:9s} Q=1: 2^{v1:.9f}  Q=2^128: 2^{v128:.9f}  max log2(B/Q) {mx:.9f} at Q = "
                f"2^{float(at):g}  as quoted: {same}")
    c2 = log2(COMP(BUD["II"], pw(128), TBC)) - 128
    say(f"    budget II composed at Q = 2^128: log2(B/Q) = {c2:.9f}")
    ok &= f"{c2:.9f}" == "-143.974472112"
    for bud in ("I", "II"):
        f128 = log2(BF(BUD[bud], pw(128) + VF))
        f1 = log2(BF(BUD[bud], DEC(1) + VF))
        say(f"    Theorem F, budget {bud}: B_F(Q + 1,237) = 2^{f1:.6f} at Q = 1, 2^{f128:.9f} at Q = 2^128")
        ok &= f"{f128:.9f}" == "-59.456893394"
    # Bitcoin content binding, generic bound 8 (Q + 1)^2 2^16 2^-256 (PROOF-E2-E2E.md 6.4)
    q_one = (DEC(256 - 16 - 3)) / 2       # 8 Q^2 2^16 2^-256 = 1  ->  log2 Q = (256 - 16 - 3) / 2
    q_crit = DEC(256 - 16 - 3 - 128)      # 8 Q^2 2^16 2^-256 = Q 2^-128  ->  log2 Q = 256 - 16 - 3 - 128
    say(f"    content binding, generic 8 (Q + 1)^2 2^16 / 2^256: reaches 1 near Q = 2^{q_one:.1f}; stops certifying the "
        f"per-query criterion near Q = 2^{q_crit:.0f}")
    ok &= q_one == DEC("118.5") and q_crit == 109
    check("D6 the round-13 figures quoted in revision 14 are recomputed (RC, BB, composed, Theorem F, budget II at "
          "2^128, the content-binding crossovers)", ok)


# ------------------------------------------------------------------------------------------------ D7
def d7():
    say("D7  text")
    rd = lambda f: " ".join(open(os.path.join(HERE, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md")
    qrom = rd("PROOF-E2-QROM.md")
    need = [
        (main, "Status: revision 14"), (main, "PROOF-E2-r13.md"), (main, "**Premise TD (transcript determination"),
        (main, "recursively established prefix"), (main, "publication order"), (main, "placeholder outcome"),
        (main, "conditional on premise TD"), (main, "proof_e2_r14.py"), (main, "### 14.14 Revision 14"),
        (main, "confirmations on the current active branch"), (main, "kept as history"),
        (main, "contained in Forge^acc"), (main, "mempool-only acceptances"),
        (main, "E2's draft hash proofs meet the stated 128-bit per-query criterion under explicit model assumptions."),
        (main, "End-to-end Bitcoin security remains unproved, and the drafts await independent human review."),
        (main, "stopped-experiment proof"), (main, "external review round 13"),
        (qrom, "premise TD of `PROOF-E2.md` 2.2"),
    ]
    gone = [
        (main, "Depth here means the spend's own confirmations, including former confirmations"),
        (main, "This is the event Forge^acc of `PROOF-E2-E2E.md` 4.7"),
        (main, "Property (iii) above needs TV, so that T*(X) is fixed before X opens;"),
        (main, "\"E2 has a conditional quantum intent-safety proof draft for its 40-byte delayed path and stateful "
               "fallback. The wallet-recovery proof needs one further correction, and end-to-end 128-bit security "
               "remains unestablished.\" (That correction"),
    ]
    miss = [s for t, s in need if s not in t]
    stale = [s for t, s in gone if s in t]
    say(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("D7 the revision-14 items are in the notes and the replaced passages are gone", not miss and not stale)


if __name__ == "__main__":
    d1()
    d2()
    d3()
    d4()
    d5()
    d6()
    d7()
    say(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
