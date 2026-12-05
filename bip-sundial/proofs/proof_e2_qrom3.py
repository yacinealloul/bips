"""proof_e2_qrom3.py: checks for PROOF-E2-QROM.md revision 3 (answer to the round-7 review, REVIEW-R7.md).

Run: python3 -I proof_e2_qrom3.py      (standard library only; output kept in proof_e2_qrom3.out)

Toys are exact and exhaustive over every assignment of owner values in a small value domain (no sampling).
A "view" is the list of oracle answers at every point in every phase, written as symbols: a literal exposed
value ("val", v) or a table entry ("R", x), ("W", x, s), ("H", x), ("T", x). Table entries are independent and
uniform, so two assignments give the same law of the whole oracle sequence (hence the same state for every
quantum adversary, whatever its calls) exactly when their canonical patterns are equal. A group is a set of
assignments with the same exposed values; it "leaks" if its members do not all give the same pattern.

  X1  Review item 1 (SP): two addresses with one salt, one chain position, f^A exposed, f^B hidden. Over all
      assignments the view depends on the hidden value (z = x branch), and an answer != F_A implies z = x.
      On Good (injective table) no group leaks.
  X2  Review item 2 (AC): the reviewer's counterexample (single chain, Lambda = 1, chosen key a = U(e', L-2),
      unchosen candidate b = U(e', L-1)). Revision 2's unconditional claim fails: G_c(X_a) != c implies b = a.
      On Good (all candidate outputs in the injective table) no group leaks. Also: revision 2's toy R4 used
      injective assignments only; rerun over all assignments it leaks.
  X3  Conditional exchangeability under SP with m = 2: two addresses sharing a salt, keys in one (sigma, e)
      slot, a two-key owner commitment, three exposure phases, chain, key and record points. All assignments:
      leaks; Good: none. Good-projected per-point mass <= (hidden coordinates x can match) / N, exactly.
  X4  Counter range (item 3): largest r(x) over all branches and on Good.
  X5  Lemma D (collision-aware): two addresses created one after the other. On Good the chosen leaf slot is
      unread before creation; off Good (equal prefixes) the first owner's root computation reads the second
      address's candidate slot.
  X6  Arithmetic of the Good projection: p_Good = (N)_Z / N^Z <= (N - Z + 1) / N, two-coordinate form, exact
      on small N; J and Pr[not Good] for SP and AC at both budgets and both value profiles.
  X7  Bounds. (a) The reviewer's round-7 table reproduced to 4 decimals (revision 2 formula). (b) Revision 3
      bounds (AC constant J^2 2^-(n+1)). (c) The per-query criterion: max over 1 <= Q <= 2^128 of
      log2(B(Q) / Q). (d) The optional variant (whole-B salt + explicit index), figures "if proved".
  X8  The constant 216: pi^2 (2q)^3 / 3 < 27 q^3, and robustness of every verdict to the constant.
  X9  The optional variant on the X2 and X3 toys: with an explicit index in key and member tweaks and one
      address per salt, no group leaks over ALL assignments (no Good event needed on these toys).
"""
import itertools
import math
from fractions import Fraction

RESULTS = []


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


def lg(x):
    return math.log2(x) if x > 0 else float("-inf")


def canon(entries):
    """Canonical pattern: literal values kept, table entries renamed by first appearance."""
    seen, out = {}, []
    for e in entries:
        if e[0] == "val":
            out.append(e)
            continue
        if e not in seen:
            seen[e] = len(seen)
        out.append(("t", seen[e]))
    return tuple(out)


def injective(vals):
    return len(set(vals)) == len(vals)


def leak_count(assignments, view_of, exposed_of):
    """Groups by exposed values; returns (leaking groups, groups) for all and for injective assignments."""
    out = {}
    for name, filt in (("all", lambda v: True), ("Good", injective)):
        groups = {}
        for v in assignments:
            if not filt(v):
                continue
            groups.setdefault(exposed_of(v), set()).add(canon(view_of(v)))
        out[name] = (sum(1 for g in groups.values() if len(g) > 1), len(groups))
    return out


# ---------------------------------------------------------------- X1
def x1():
    print("X1  review item 1 (SP): shared salt and chain position, f^A = x exposed, f^B = z hidden")
    N = 5
    # coordinates: x = f^A_{L-1} (exposed), FA = f^A_L (exposed), z = f^B_{L-1} (hidden), FB = f^B_L (public)

    def answer(y, v):
        x, FA, z, FB = v
        if y == z:                       # an owner point unexposed now (B's): the masked oracle answers R
            return ("R", y)
        if y == x:                       # A's exposed owner point: the owner's value
            return ("val", FA)
        return ("H", y)

    def view(v):
        return [answer(y, v) for y in range(N)]

    asg = list(itertools.product(range(N), repeat=4))
    res = leak_count(asg, view, lambda v: (v[0], v[1], v[3]))
    print(f"    all assignments: {res['all'][0]} of {res['all'][1]} groups leak; Good: {res['Good'][0]} of {res['Good'][1]}")
    # the reviewer's statistic: answer at x differs from F_A  =>  z = x
    num = den = Fraction(0)
    for v in asg:
        x, FA, z, FB = v
        a = answer(x, v)
        p_ne = Fraction(N - 1, N) if a[0] == "R" else Fraction(0)    # R(x) uniform on N outputs
        den += p_ne
        if z == x:
            num += p_ne
    post = num / den
    print(f"    Pr[z = x | answer at (x, sigma, L-1) != F_A] = {post}")
    check("item 1: over all assignments the masked view depends on the hidden z (unconditional claim false)",
          res["all"][0] > 0 and post == 1)
    check("item 1: on Good (injective table) the view depends on exposed values only", res["Good"][0] == 0)


# ---------------------------------------------------------------- X2
def ac_toy(explicit_index=False):
    """The reviewer's AC counterexample. Single chain, Lambda = 1, L = 2, e_0 = 1. Identities (e', i) with
    i <= e': (0,0), (1,0), (1,1). Chosen key a = U(1,0) (e' = e_0 + 0 = 1 = e_0 + L - 2); unchosen b = U(1,1).
    Coordinates: g0 (public at creation), g1, g2, U00, U10, U11. Key point of (e', i): (e', g_{i+1}).
    Phase 0: created, owner commitment c = H(X_a) published, nothing released. Phase 1: release index 0 at
    level 0 exposes g1, hence identities with i = 0. With explicit_index, key points and member fields carry i."""
    N = 6
    ids = [(0, 0), (1, 0), (1, 1)]
    phases = [dict(g={0}, ids=set()), dict(g={0, 1}, ids={(0, 0), (1, 0)})]

    def unpack(v):
        g = {0: v[0], 1: v[1], 2: v[2]}
        U = {(0, 0): v[3], (1, 0): v[4], (1, 1): v[5]}
        return g, U

    if explicit_index:
        key_pts = [(e, i, y) for e in (0, 1) for i in (0, 1) if i <= e for y in range(N)]
        rec_pts = [(k, e, i) for k in range(N) for e in (0, 1) for i in (0, 1) if i <= e]
    else:
        key_pts = [(e, y) for e in (0, 1) for y in range(N)]
        rec_pts = [(k, e) for k in range(N) for e in (0, 1)]
    chain_pts = [(y, q) for y in range(N) for q in (1, 2)]

    def chain_ans(p, g, ph):
        y, q = p
        if y == g[q] and q not in ph["g"]:
            return ("R", ("c",) + p)
        if y == g[q]:
            return ("val", g[q - 1])
        return ("H", ("c",) + p)

    def key_ans(p, g, U, ph):
        if explicit_index:
            e, i, y = p
            match = [(e, i)] if y == g[i + 1] else []
        else:
            e, y = p
            match = [(e, i) for i in (0, 1) if i <= e and y == g[i + 1]]
        if any(m not in ph["ids"] for m in match):
            return ("R", ("k",) + p)
        if match:
            return ("val", U[match[0]])
        return ("H", ("k",) + p)

    def contained(p, U):
        if explicit_index:
            k, e, i = p
            return [(e, i)] if U[(e, i)] == k else []
        k, e = p
        return [(e, i) for i in (0, 1) if i <= e and U[(e, i)] == k]

    def rec_ans(p, U, ph):
        ins = contained(p, U)
        s = sum(1 for m in ins if m in ph["ids"])
        return ("H", ("r",) + p) if s == len(ins) else ("W", ("r",) + p, s)

    def Xa(U):
        return (U[(1, 0)], 1, 0) if explicit_index else (U[(1, 0)], 1)

    def view(v, upto):
        g, U = unpack(v)
        out = [("H", ("r",) + Xa(U))]             # owner commitment c = H(X_a), published in phase 0
        for p in range(upto + 1):
            ph = phases[p]
            out += [chain_ans(x, g, ph) for x in chain_pts]
            out += [key_ans(x, g, U, ph) for x in key_pts]
            out += [rec_ans(x, U, ph) for x in rec_pts]
        return out

    def exposed(v, p):
        g, U = unpack(v)
        return tuple(g[q] for q in sorted(phases[p]["g"])) + tuple(U[i] for i in sorted(phases[p]["ids"]))

    asg = list(itertools.product(range(N), repeat=6))
    res = {}
    for p in (0, 1):
        res[p] = leak_count(asg, lambda v: view(v, p), lambda v: exposed(v, p))
    # reviewer's statistic in phase 1: the answer at X_a differs from c  =>  b = a
    num = den = Fraction(0)
    maxr_all = maxr_good = 0
    for v in asg:
        g, U = unpack(v)
        a_ans = rec_ans(Xa(U), U, phases[1])
        p_ne = Fraction(N - 1, N) if a_ans[0] == "W" else Fraction(0)
        den += p_ne
        if U[(1, 1)] == U[(1, 0)]:
            num += p_ne
        r = max(len(contained(x, U)) for x in rec_pts)
        maxr_all = max(maxr_all, r)
        if injective(v):
            maxr_good = max(maxr_good, r)
    post = num / den if den else None
    return res, post, maxr_all, maxr_good, N


def r4_rerun():
    """Revision 2's toy R4 (proof_e2_r4.py), rerun over all assignments instead of permutations."""
    V = 4
    idents = [(0, 0), (1, 0), (1, 1)]
    pts = [(k, e) for k in range(V) for e in (0, 1)] + \
          [((k1, e1), (k2, e2)) for k1 in range(V) for k2 in range(V) for e1 in (0, 1) for e2 in (0, 1)]
    phases = [("pre-creation", set(), False), ("created", set(), True),
              ("release i=1", {(1, 1)}, True), ("release i=0", {(0, 0), (1, 0), (1, 1)}, True)]

    def fields(x):
        return [x] if isinstance(x[0], int) else list(x)

    def rule(x, U, exposed):
        ins = {idn for f in fields(x) for idn in idents if f == (U[idn], idn[0])}
        s = len(ins & exposed)
        return ("H", x) if s == len(ins) else ("W", x, s)

    out = {}
    for name, it in (("permutations (rev 2)", itertools.permutations(range(V), 3)),
                     ("all assignments", itertools.product(range(V), repeat=3))):
        vals_list = list(it)
        nbad = 0
        for p in range(len(phases)):
            groups = {}
            for vals in vals_list:
                U = dict(zip(idents, vals))
                Xo = (U[(1, 1)], 1)
                reads = []
                for q in range(p + 1):
                    _, exposed, created = phases[q]
                    if created and q == 1:
                        reads.append(("H", Xo))
                    reads += [rule(x, U, exposed) for x in pts]
                key = tuple(sorted((idn, U[idn]) for idn in phases[p][1]))
                groups.setdefault(key, set()).add(canon(reads))
            nbad += sum(1 for v in groups.values() if len(v) > 1)
        out[name] = nbad
    return out


def x2():
    print("X2  review item 2 (AC): chosen a = U(e', L-2), unchosen candidate b = U(e', L-1), single chain")
    res, post, maxr_all, maxr_good, N = ac_toy(False)
    for p in (0, 1):
        print(f"    phase {p}: all assignments {res[p]['all'][0]} of {res[p]['all'][1]} groups leak; "
              f"Good {res[p]['Good'][0]} of {res[p]['Good'][1]}")
    print(f"    Pr[b = a | G_c(X_a) != c after the release] = {post}")
    check("item 2: revision 2's unconditional Lemma L' fails on the reviewer's counterexample "
          "(phase 1 leaks; a mismatch implies b = a)", res[1]["all"][0] > 0 and post == 1)
    check("item 2: with every candidate output in the injective table, no group leaks on Good (both phases)",
          res[0]["Good"][0] == 0 and res[1]["Good"][0] == 0)
    rr = r4_rerun()
    print(f"    revision 2's R4 toy: {rr['permutations (rev 2)']} leaking groups over permutations, "
          f"{rr['all assignments']} over all assignments")
    check("revision 2's toy R4 tested injective assignments only; over all assignments it leaks",
          rr["permutations (rev 2)"] == 0 and rr["all assignments"] > 0)
    return maxr_all, maxr_good


# ---------------------------------------------------------------- X3
def x3():
    print("X3  conditional exchangeability, SP, m = 2: addresses A, B share a salt; keys in one (sigma, e) slot")
    # single chain, L = 1 per address: g1 (hidden until release), g0 = G (public), key k = H(sigma, e, g1).
    # coordinates v = (gA1, GA, kA, gB1, GB, kB). Owner commitment H(kA, kB) (two-member record) in phase 0.
    # phases: 0 nothing released; 1 A released (gA1, kA exposed); 2 B released too.
    N = 6
    phases = [set(), {"A"}, {"A", "B"}]

    def unpack(v):
        return {"A": dict(g1=v[0], G=v[1], k=v[2]), "B": dict(g1=v[3], G=v[4], k=v[5])}

    chain_pts = list(range(N))                  # (y, sigma, 1)
    key_pts = list(range(N))                    # (sigma, e, y)
    rec_pts = [(k,) for k in range(N)] + [(k1, k2) for k1 in range(N) for k2 in range(N)]

    def chain_ans(y, c, ex):
        hid = [a for a in "AB" if c[a]["g1"] == y and a not in ex]
        if hid:
            return ("R", ("c", y))
        exp = [a for a in "AB" if c[a]["g1"] == y]
        return ("val", c[exp[0]]["G"]) if exp else ("H", ("c", y))

    def key_ans(y, c, ex):
        hid = [a for a in "AB" if c[a]["g1"] == y and a not in ex]
        if hid:
            return ("R", ("k", y))
        exp = [a for a in "AB" if c[a]["g1"] == y]
        return ("val", c[exp[0]]["k"]) if exp else ("H", ("k", y))

    def keys_in(x, c):
        return {a for f in x for a in "AB" if c[a]["k"] == f}

    def rec_ans(x, c, ex):
        ins = keys_in(x, c)
        s = len(ins & ex)
        return ("H", ("r",) + x) if s == len(ins) else ("W", ("r",) + x, s)

    def view(v, p):
        c = unpack(v)
        out = [("H", ("r", c["A"]["k"], c["B"]["k"]))]
        for q in range(p + 1):
            ex = phases[q]
            out += [chain_ans(y, c, ex) for y in chain_pts]
            out += [key_ans(y, c, ex) for y in key_pts]
            out += [rec_ans(x, c, ex) for x in rec_pts]
        return out

    def exposed(v, p):
        c = unpack(v)
        e = [c["A"]["G"], c["B"]["G"]]
        for a in sorted(phases[p]):
            e += [c[a]["g1"], c[a]["k"]]
        return tuple(e)

    asg = list(itertools.product(range(N), repeat=6))
    tot_all = tot_good = 0
    for p in range(3):
        r = leak_count(asg, lambda v: view(v, p), lambda v: exposed(v, p))
        tot_all += r["all"][0]
        tot_good += r["Good"][0]
        print(f"    phase {p}: all assignments {r['all'][0]} of {r['all'][1]} groups leak; "
              f"Good {r['Good'][0]} of {r['Good'][1]}")
    check("X3: over all assignments some group leaks (the item-1 and key-alias branches)", tot_all > 0)
    check("X3: on Good no group leaks in any phase (conditional exchangeability, instance)", tot_good == 0)
    # Good-projected mass: Pr_prior[Good and x in S] <= (hidden coordinates x can match) / N, every x, phase
    ok = True
    worst = Fraction(0)
    for p in range(3):
        ex = phases[p]
        hidden_addrs = [a for a in "AB" if a not in ex]
        for kind, pts in (("chain", chain_pts), ("key", key_pts), ("rec", rec_pts)):
            for x in pts:
                cnt = 0
                for v in asg:
                    if not injective(v):
                        continue
                    c = unpack(v)
                    if kind in ("chain", "key"):
                        ins = any(c[a]["g1"] == x for a in hidden_addrs)
                    else:
                        ins = bool(keys_in(x, c) - ex)
                    cnt += ins
                mass = Fraction(cnt, N ** 6)
                slots = len(hidden_addrs) * (1 if kind != "rec" else len(x))
                bound = Fraction(slots, N)
                ok &= mass <= bound
                if bound:
                    worst = max(worst, mass / bound)
    print(f"    largest ratio (Good-projected mass) / (matchable hidden coordinates / N) = {worst} "
          f"({float(worst):.4f})")
    check("X3: Good-projected mass of every point <= (hidden coordinates it can match) / N", ok)


# ---------------------------------------------------------------- X4
def x4(maxr_all, maxr_good):
    print("X4  counter range (item 3)")
    print(f"    X2 toy (one field per input, m = 1, L = 2): max r(x) over all branches {maxr_all}, on Good {maxr_good}")
    check("off Good a field can contain up to m L identities (here 2), on Good at most one",
          maxr_all == 2 and maxr_good == 1)
    print(f"    deployment, well-formed input: r <= 64 m = 128 (SP) and 64 m L = {64 * 2 * 1023} (AC) on every branch "
          f"outside B_salt; r <= 64 on Good")


# ---------------------------------------------------------------- X5
def x5():
    print("X5  Lemma D, collision-aware: two addresses, beta created before alpha, single chain")
    # prefixes G_beta, G_alpha hidden before creation; candidate leaf inputs (p, s), p in Z_N, s in {0, 1}.
    # masked: a candidate input of an uncreated address answers R; else the tree table T. The owner computes its
    # leaf value T(c*) at creation (published through the root; conservatively revealed). beta chooses s = 0.
    # Question: is T at alpha's candidate slots unread before alpha's creation?
    N = 4
    unread_good = unread_bad = True
    for Gb, Ga in itertools.product(range(N), repeat=2):
        reads = set()
        # phase 0: nothing created, adversary reads every candidate input
        for p in range(N):
            for s in (0, 1):
                if p not in (Gb, Ga):
                    reads.add((p, s))
        # beta's creation: owner reads T(Gb, 0)
        reads.add((Gb, 0))
        # phase 1: beta created, alpha not: adversary reads every candidate input
        for p in range(N):
            for s in (0, 1):
                if p != Ga:
                    reads.add((p, s))
        touched = any((Ga, s) in reads for s in (0, 1))
        if Ga != Gb:
            unread_good &= not touched
        else:
            unread_bad &= not touched
    check("Lemma D on Good (distinct prefixes): alpha's candidate slots unread before its creation", unread_good)
    check("Lemma D off Good (equal prefixes): beta's own root computation reads alpha's candidate slot",
          not unread_bad)


# ---------------------------------------------------------------- X6
L_MAX = 1023
K_ADDR = 3072
BUDGETS = {"I": (2.0 ** 32, 2.0 ** 36, 2.0 ** 40), "II": (2.0 ** 40, 2.0 ** 44, 2.0 ** 44)}


def J_ac(NA):
    return NA * 2.0 ** 24 * L_MAX + NA * K_ADDR


def x6():
    print("X6  Good projection: p_Good = (N)_Z / N^Z <= (N - Z + 1) / N; two coordinates: <= (N-Z+1)(N-Z+2) / N^2")
    ok = True
    for N in range(2, 13):
        for Z in range(1, N + 1):
            p = Fraction(math.perm(N, Z), N ** Z)
            ok &= p / (N - Z + 1) <= Fraction(1, N)
            if Z >= 2:
                ok &= p / ((N - Z + 1) * (N - Z + 2)) <= Fraction(1, N * N)
    check("exact for every 2 <= N <= 12, 1 <= Z <= N: p_Good/(N-Z+1) <= 1/N and p_Good/((N-Z+1)(N-Z+2)) <= 1/N^2", ok)
    print("    table sizes and Pr[not Good] < Z^2 2^-(n+1):")
    vals = {}
    for bud, (NA, NT, NI) in BUDGETS.items():
        for n in (256, 320):
            Zsp = NA * K_ADDR
            Jac = J_ac(NA)
            vals[(bud, n)] = (lg(Zsp ** 2 * 2.0 ** -(n + 1)), lg(Jac ** 2 * 2.0 ** -(n + 1)))
            print(f"    budget {bud:2s} n_v = {n // 8}: SP Z = N_A K = 2^{lg(Zsp):.2f}, Pr <= 2^{vals[(bud, n)][0]:.1f}; "
                  f"AC J = N_A 2^24 L + N_A K = 2^{lg(Jac):.2f}, Pr <= 2^{vals[(bud, n)][1]:.1f}")
    check("AC, n_v = 40: Pr[not Good] < 2^-173 (budget II) and < 2^-189 (budget I), as the reviewer computed",
          vals[("II", 320)][1] < -173 and vals[("I", 320)][1] < -189 + 0.01)
    check("AC, n_v = 32: Pr[not Good] above 2^-128 at both budgets (2^-109.0, 2^-125.0): a further reason n_v = 32 fails",
          vals[("II", 256)][1] > -128 and vals[("I", 256)][1] > -128)


# ---------------------------------------------------------------- X7 bounds
N_E = 144 * 6553


def eps_S(model, n, m, NA, chains, variant=False):
    if variant:                                       # whole-B salt + explicit index: m = 1, no factor L
        rec = 64 * 2.0 ** -n
        tree = 0.0 if model == "SP" else (NA * 2.0 ** -(2 * n) if chains == 2 else NA * 2.0 ** -n)
        return max(rec, tree)
    if model == "SP":
        return 64 * m * 2.0 ** -n
    top = m * 2.0 ** -n
    if chains == 2:
        key = m * (2.0 ** -n + L_MAX * 2.0 ** -(2 * n))
        tree = NA * 2.0 ** -(2 * n)
    else:
        key = m * L_MAX * 2.0 ** -n
        tree = NA * 2.0 ** -n
    rec = 64 * m * L_MAX * 2.0 ** -n
    return max(top, key, tree, rec)


def eps_G(Q, n, m, NI, eS, NT, b, inner, C=216.0):
    return (inner + Q * eS + 8 * (Q + 1) ** 2 * m * 2.0 ** -n + 8 * (Q + 1) ** 2 * 64 * N_E * 2.0 ** -320
            + 8 * (Q + 1) ** 2 * NT * 2.0 ** -b + C * (Q + NI + 2) ** 3 * 2.0 ** -512)


def bound_parts(model, chains, n, bud, b, rev, variant=False, tree=True, C=216.0):
    NA, NT, NI = BUDGETS[bud]
    m = 1 if variant else 2
    eS = eps_S(model, n, m, NA, chains, variant)
    NTx = NT if tree else 0.0
    inner = NT ** 2 * 2.0 ** -(b + 1) if (model == "AC" and tree) else 0.0
    consts = {}
    if not variant:
        consts["B_salt"] = NA ** 3 * 2.0 ** -257
        if model == "AC" and rev == 3:
            consts["notGood"] = J_ac(NA) ** 2 * 2.0 ** -(n + 1)
        else:
            consts["notGood"] = (NA * K_ADDR) ** 2 * 2.0 ** -(n + 1)
    if model == "SP" and tree:
        consts["B_treeown"] = NT ** 2 * 2.0 ** -(b + 1)
    if variant and model == "SP" and not tree:
        consts["B_treeown"] = 0.0
    csum = sum(consts.values())

    def B(Q):
        return (math.sqrt(eps_G(Q, n, m, NI, eS, NTx, b, inner, C)) + 2 * Q * math.sqrt(eS)) ** 2 + csum
    return B, consts


def cross(fn, lo=0.0, hi=300.0):
    for _ in range(200):
        mid = (lo + hi) / 2
        if fn(2.0 ** mid) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def per_query(B):
    """max over 1 <= Q <= 2^128 of log2(B(Q) / Q), on a grid of step 1/64 in log2 Q, and where it is reached."""
    best, arg = -1e9, 0.0
    for i in range(0, 128 * 64 + 1):
        k = i / 64
        v = lg(B(2.0 ** k)) - k
        if v > best:
            best, arg = v, k
    return best, arg


def x7():
    print("X7  bounds, D40 (b = 320), n_v = 40 unless stated; every figure is a crossover of the displayed upper bound")
    print("    (a) reviewer's round-7 table (revision 2 formula): log2 Q where the bound reaches 1 / log2 bound at Q = 2^128")
    want = {("SP", 2, "I"): (140.4993, -24.9986), ("SP", 2, "II"): (136.5000, -17.0000),
            ("AC", 2, "I"): (140.4980, -24.9959), ("AC", 2, "II"): (136.4999, -16.9998),
            ("AC", 1, "I"): (140.2646, -24.5292), ("AC", 1, "II"): (136.2652, -16.5303)}
    ok = True
    for (model, ch, bud), (c0, v0) in want.items():
        B, _ = bound_parts(model, ch, 320, bud, 320, rev=2)
        c, v = cross(B), lg(B(2.0 ** 128))
        ok &= abs(c - c0) < 5e-5 and abs(v - v0) < 5e-5
        print(f"    {model} {'two chains' if ch == 2 else 'one chain '} budget {bud:2s}: {c:.4f} / {v:.4f}   (reviewer {c0} / {v0})")
    check("reviewer's round-7 crossover table reproduced to 4 decimals", ok)

    print("    (b, c) revision 3 bounds (AC constant J^2 2^-(n+1)); per-query criterion max_{1<=Q<=2^128} log2(B(Q)/Q)")
    rows = {}
    for model, ch in (("SP", 2), ("AC", 2), ("AC", 1)):
        for n in (256, 320):
            for bud in ("I", "II"):
                for b, tree in ((320, True), (256, True), (320, False)):
                    if not tree and b == 256:
                        continue
                    B, consts = bound_parts(model, ch, n, bud, b, rev=3, tree=tree)
                    c = cross(B)
                    pq, arg = per_query(B)
                    cmax = max(consts.values()) if consts else 0.0
                    met = pq <= -128 and cmax <= 2.0 ** -128
                    rows[(model, ch, n, bud, b, tree)] = (c, lg(B(2.0 ** 128)), pq, arg, cmax, met)
    for (model, ch, n, bud, b, tree), (c, at, pq, arg, cmax, met) in rows.items():
        lab = f"b = {b}" if tree else "own terms"
        print(f"    {model} {'2ch' if ch == 2 else '1ch'} n_v = {n // 8} budget {bud:2s} {lab:9s}: crossover 2^{c:.4f}; "
              f"bound(2^128) 2^{at:8.4f}; max log2(B/Q) {pq:8.3f} at Q = 2^{arg:.2f}; max constant 2^{lg(cmax):.1f} "
              f"-> {'met' if met else 'NOT met'}")
    r = rows
    check("revision 3, D40 n_v = 40: crossovers unchanged to 4 decimals from the reviewer's table "
          "(SP 140.4993/136.5000, AC two chains 140.4980/136.4999, AC one chain 140.2646/136.2652)",
          abs(r[("SP", 2, 320, "I", 320, True)][0] - 140.4993) < 5e-5
          and abs(r[("SP", 2, 320, "II", 320, True)][0] - 136.5000) < 5e-5
          and abs(r[("AC", 2, 320, "I", 320, True)][0] - 140.4980) < 5e-5
          and abs(r[("AC", 2, 320, "II", 320, True)][0] - 136.4999) < 5e-5
          and abs(r[("AC", 1, 320, "I", 320, True)][0] - 140.2646) < 5e-5
          and abs(r[("AC", 1, 320, "II", 320, True)][0] - 136.2652) < 5e-5)
    check("per-query criterion met for D40 n_v = 40 in every model and budget",
          all(v[5] for k, v in r.items() if k[2] == 320 and k[4] == 320))
    check("per-query criterion: on every row the maximum of log2(B(Q)/Q) over the grid is at an endpoint, Q = 1 "
          "(constants dominate) or Q = 2^128, so the criterion reads B(1) <= 2^-128 and B(2^128) <= 1 on these rows",
          all(v[3] < 1e-9 or abs(v[3] - 128) < 1e-9 for v in r.values()))
    check("not met: b = 256 (every row) and n_v = 32 (every row)",
          all(not v[5] for k, v in r.items() if k[4] == 256 or k[2] == 256))

    print("    (d) optional variant (whole-B salt, explicit index i): figures IF its proof is completed (section 7.2)")
    vrows = {}
    for model, ch in (("SP", 2), ("AC", 2), ("AC", 1)):
        for n in (256, 320):
            for bud in ("I", "II"):
                for tree in (False, True):
                    B, consts = bound_parts(model, ch, n, bud, 320, rev=3, variant=True, tree=tree)
                    c = cross(B)
                    pq, _ = per_query(B)
                    vrows[(model, ch, n, bud, tree)] = (c, lg(B(2.0 ** 128)), pq)
                    print(f"    variant {model} {'2ch' if ch == 2 else '1ch'} n_v = {n // 8} budget {bud:2s} "
                          f"{'b = 320  ' if tree else 'own terms'}: crossover 2^{c:.2f}; bound(2^128) 2^{lg(B(2.0 ** 128)):.2f}")
    check("variant: n_v = 32 own terms still below 2^128 (hiding and chain second-preimage terms, 2^123.77 with two chains)",
          all(v[0] < 128 for k, v in vrows.items() if k[2] == 256))
    check("variant, D40 n_v = 40, budget II: one chain no better than 2^136.3 (the candidate leaf mass N_A 2^-n stays)",
          vrows[("AC", 1, 320, "II", True)][0] < 136.6)
    return rows


# ---------------------------------------------------------------- X8
def x8():
    print("X8  the intent-collision constant")
    c = math.pi ** 2 * 8 / 3
    print(f"    pi^2 (2q)^3 / 3 = {c:.4f} q^3 < 27 q^3")
    check("pi^2 (2q)^3 / 3 < 27 q^3 for every q >= 1", c < 27)
    worst = 1e9
    for bud, (NA, NT, NI) in BUDGETS.items():
        for C in (216.0, 2.0 ** 60):
            x = cross(lambda Q: C * (Q + NI + 2) ** 3 * 2.0 ** -512)
            worst = min(worst, x)
            print(f"    budget {bud}: C = 2^{lg(C):.2f}: the intent term alone reaches 1 at 2^{x:.2f}")
    check("with any C <= 2^60 the intent term alone stays below 1 up to 2^150", worst > 150)
    moved = True
    for model, ch in (("SP", 2), ("AC", 2), ("AC", 1)):
        for bud in ("I", "II"):
            B1, _ = bound_parts(model, ch, 320, bud, 320, rev=3)
            B2, _ = bound_parts(model, ch, 320, bud, 320, rev=3, C=2.0 ** 60)
            moved &= abs(cross(B1) - cross(B2)) < 0.01
    check("D40 n_v = 40 crossovers move by < 0.01 when 216 is replaced by 2^60", moved)


# ---------------------------------------------------------------- X9
def x9():
    print("X9  optional variant on the toys: explicit index i in key points and member fields; one address per salt")
    res, post, maxr_all, _, _ = ac_toy(True)
    print(f"    AC counterexample toy: phase 1 all assignments {res[1]['all'][0]} of {res[1]['all'][1]} groups leak; "
          f"max r over all branches {maxr_all}")
    check("variant: the reviewer's AC toy leaks in no group over ALL assignments, r <= 1 per field",
          res[0]["all"][0] == 0 and res[1]["all"][0] == 0 and maxr_all == 1 and post is None)
    # SP toy with distinct salts: A and B tweaks differ, so equal values never alias
    N = 6
    phases = [set(), {"A"}, {"A", "B"}]

    def view(v, p):
        c = {"A": dict(g1=v[0], G=v[1], k=v[2]), "B": dict(g1=v[3], G=v[4], k=v[5])}
        out = [("H", ("r", (c["A"]["k"], "A"), (c["B"]["k"], "B")))]
        for q in range(p + 1):
            ex = phases[q]
            for a in "AB":
                for y in range(N):
                    for kind, val in (("c", c[a]["G"]), ("k", c[a]["k"])):
                        if y == c[a]["g1"] and a not in ex:
                            out.append(("R", (kind, a, y)))
                        elif y == c[a]["g1"]:
                            out.append(("val", val))
                        else:
                            out.append(("H", (kind, a, y)))
            for k1 in range(N):
                for k2 in range(N):
                    x = ((k1, "A"), (k2, "B"))
                    ins = {a for (kk, a) in x if c[a]["k"] == kk}
                    s = len(ins & ex)
                    out.append(("H", ("r",) + x) if s == len(ins) else ("W", ("r",) + x, s))
        return out

    def exposed(v, p):
        e = [v[1], v[4]]
        if "A" in phases[p]:
            e += [v[0], v[2]]
        if "B" in phases[p]:
            e += [v[3], v[5]]
        return tuple(e)

    asg = list(itertools.product(range(N), repeat=6))
    tot = 0
    for p in range(3):
        r = leak_count(asg, lambda v: view(v, p), lambda v: exposed(v, p))
        tot += r["all"][0]
    print(f"    SP toy with one address per salt: {tot} leaking groups over all assignments")
    check("variant: SP toy with one address per tweak leaks in no group over ALL assignments", tot == 0)


if __name__ == "__main__":
    x1()
    mr = x2()
    x3()
    x4(*mr)
    x5()
    x6()
    x7()
    x8()
    x9()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
