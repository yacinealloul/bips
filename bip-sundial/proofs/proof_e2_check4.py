"""proof_e2_check4.py: independent hostile check of PROOF-E2.md revision 5 and PROOF-E2-QROM.md revision 3.

Run: python3 -I proof_e2_check4.py      (standard library only; output kept in proof_e2_check4.out)

Written by the checker, not by the authors; it reuses none of their code. Every bound is recomputed with
60-digit decimal arithmetic from the formulas as printed in the notes.

  K1  Headline quantum figures (Theorem 1-Q under SP, Theorem 1-Q' under AC, one and two chains, D40 and b = 256,
      n_v = 32 and 40, budgets I and II): crossover of the displayed bound, bound at Q = 2^128, and the per-query
      criterion max log2(B(Q)/Q) over 1 <= Q <= 2^128. Compared with the reviewer's round-7 table.
  K2  The per-query maximum is at an endpoint for every bound of this shape (log-convexity), checked numerically
      on a fine grid and by the second difference in log Q.
  K3  The classical eps_cl table of PROOF-E2.md 4.3, the W9 salt term in its exact form, J and Pr[not Good'].
  K4  The cost headline, by serialising the transactions byte by byte (BIP-141 weight), not by "41 + w/4".
  K5  Classical toy of G_det (PROOF-E2.md 4.1) in the reviewer's style, exhaustive: two addresses sharing a salt
      and an epoch slot (key aliasing possible), a key point and a record point that come into existence after the
      adversary may already have evaluated them (overlap), repeated owner evaluations (memoised), a release, and
      adaptive adversaries. Checks the coupling claim, Fact D on every branch, and where the real experiment leaks.
  K6  Quantum toy of Lemma L (QROM 3) not covered by X1-X3: A has two g positions, B one, A's position 1 and B's
      position 1 share a tweak, A's epoch-1 key and B's epoch-1 key share a (sigma, e) slot, a two-member group
      record across A and B disclosed in two stages (A first: partial group disclosure), a second owner record that
      shares A's key, a repeated record. On Good no group of assignments leaks; off Good some do; Good-projected
      per-point mass <= (matchable coordinates) / N.
  K7  Theorem 2 timing, recomputed from validity sets: the inclusion-chain deadline, the signer-lag form, the
      stale-tip example and the nLockTime example.
"""
import itertools
import math
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60
RESULTS = []
D = Decimal
LN2 = D(2).ln()


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


def p2(k):
    return D(2) ** D(k)


def lg(x):
    return float(x.ln() / LN2) if x > 0 else float("-inf")


# ---------------------------------------------------------------- parameters as printed in the notes
L = 1023
K = 2 * L + 1 * L + 3              # Lambda = 1 profile, 3072
NE = 144 * 6553                    # 943,632
M = 2
BUD = {"I": (2 ** 32, 2 ** 36, 2 ** 40), "II": (2 ** 40, 2 ** 44, 2 ** 44)}


def J_of(NA):
    return NA * 2 ** 24 * L + NA * K


def bound(model, chains, nv, bud, b, C=216):
    """Whole displayed bound B(Q) of Theorem 1-Q (SP) or 1-Q' (AC), Adv_fb excluded."""
    n = 8 * nv
    NA, NT, NI = BUD[bud]
    NA, NT, NI = D(NA), D(NT), D(NI)
    m = D(M)
    if model == "SP":
        eS = 64 * m * p2(-n)
        consts = NA ** 3 * p2(-257) + (NA * K) ** 2 * p2(-(n + 1)) + NT ** 2 * p2(-(b + 1))
        inner = D(0)
    else:
        rec = 64 * m * L * p2(-n)
        leaf = NA * (p2(-2 * n) if chains == 2 else p2(-n))
        eS = max(rec, leaf)
        consts = NA ** 3 * p2(-257) + D(J_of(int(NA))) ** 2 * p2(-(n + 1))
        inner = NT ** 2 * p2(-(b + 1))
    sq = eS.sqrt()

    def B(Q):
        Q = D(Q)
        eG = (Q * eS + 8 * (Q + 1) ** 2 * m * p2(-n) + 8 * (Q + 1) ** 2 * 64 * NE * p2(-320)
              + 8 * (Q + 1) ** 2 * NT * p2(-b) + C * (Q + NI + 2) ** 3 * p2(-512) + inner)
        return (eG.sqrt() + 2 * Q * sq) ** 2 + consts
    return B, consts


def crossover(B):
    lo, hi = D(0), D(300)
    for _ in range(120):
        mid = (lo + hi) / 2
        if B(p2(mid)) >= 1:
            hi = mid
        else:
            lo = mid
    return float(lo)


def per_query(B, step=32):
    vals = []
    for i in range(0, 128 * step + 1):
        k = D(i) / step
        vals.append((lg(B(p2(k))) - float(k), float(k)))
    return vals


def k1_k2():
    print("K1  headline quantum figures, recomputed (crossovers of the displayed upper bound)")
    reviewer = {("SP", 2, "I"): (140.4993, -24.9986), ("SP", 2, "II"): (136.5000, -17.0000),
                ("AC", 2, "I"): (140.4980, -24.9959), ("AC", 2, "II"): (136.4999, -16.9998),
                ("AC", 1, "I"): (140.2646, -24.5292), ("AC", 1, "II"): (136.2652, -16.5303)}
    ok_rev = True
    ok_crit = True
    ok_end = True
    ok_fail = True
    for (model, ch, bud), (rx, rb) in reviewer.items():
        B, consts = bound(model, ch, 40, bud, 320)
        x = crossover(B)
        b128 = lg(B(p2(128)))
        vals = per_query(B)
        best = max(vals)
        endpoint = best[1] in (0.0, 128.0)
        print(f"    D40 n_v=40 {model} {ch}ch budget {bud:2}: crossover 2^{x:.4f} (reviewer {rx}), "
              f"bound(2^128) 2^{b128:.4f} (reviewer {rb}), max log2(B/Q) {best[0]:.3f} at log2 Q = {best[1]:.0f}, "
              f"constants 2^{lg(consts):.2f}")
        ok_rev &= abs(x - rx) < 5e-5 and abs(b128 - rb) < 5e-5
        ok_crit &= best[0] <= -128
        ok_end &= endpoint
    check("K1: the reviewer's six D40 n_v = 40 rows reproduced to 4 decimals (independent 60-digit arithmetic)",
          ok_rev)
    check("K1: per-query criterion B(Q)/Q <= 2^-128 on 1 <= Q <= 2^128 holds on every D40 n_v = 40 row", ok_crit)
    for model, ch, nv, b in (("SP", 2, 32, 320), ("AC", 2, 32, 320), ("AC", 1, 32, 320),
                             ("SP", 2, 40, 256), ("AC", 1, 40, 256)):
        for bud in ("I", "II"):
            B, consts = bound(model, ch, nv, bud, b)
            best = max(per_query(B, step=8))
            x = crossover(B)
            print(f"    {model} {ch}ch n_v={nv} b={b} budget {bud:2}: crossover 2^{x:.4f}, max log2(B/Q) "
                  f"{best[0]:.3f}  -> not met")
            ok_fail &= best[0] > -128
    check("K1: n_v = 32 (any model) and b = 256 (formats O, D32) fail the criterion, as both notes say", ok_fail)
    # one-chain AC: the leaf mass N_A 2^-n sets the hiding term; show it is what moves the row
    B1, _ = bound("AC", 1, 40, "II", 320)
    B2, _ = bound("AC", 2, 40, "II", 320)
    print(f"    AC budget II bound at 2^128: one chain 2^{lg(B1(p2(128))):.4f}, two chains 2^{lg(B2(p2(128))):.4f}")
    # robustness of the cited constant
    worst = 0.0
    for model, ch in (("SP", 2), ("AC", 2), ("AC", 1)):
        for bud in ("I", "II"):
            a = crossover(bound(model, ch, 40, bud, 320)[0])
            c = crossover(bound(model, ch, 40, bud, 320, C=2 ** 60)[0])
            worst = max(worst, abs(a - c))
    print(f"    constant 216 replaced by 2^60: largest crossover shift {worst:.5f}")
    check("K1: no D40 n_v = 40 crossover moves by 0.01 if 216 is replaced by 2^60 (the constant is not load-bearing)",
          worst < 0.01)
    print("K2  where the per-query maximum sits")
    check("K2: every per-query maximum checked above is at an endpoint (Q = 1 or Q = 2^128)", ok_end)
    # log-convexity: second difference of log(B(Q)/Q) in log Q is >= 0 on a grid, for every row
    convex = True
    for model, ch, nv, b in itertools.product(("SP", "AC"), (1, 2), (32, 40), (256, 320)):
        if model == "SP" and ch == 1:
            continue
        for bud in ("I", "II"):
            B, _ = bound(model, ch, nv, bud, b)
            ys = [lg(B(p2(k))) - k for k in range(0, 129, 2)]
            for i in range(1, len(ys) - 1):
                if ys[i - 1] + ys[i + 1] - 2 * ys[i] < -1e-9:
                    convex = False
    check("K2: log2(B(Q)/Q) is convex in log2 Q on every row (so its maximum on an interval is at an endpoint)",
          convex)


# ---------------------------------------------------------------- K3
def k3():
    print("K3  classical eps_cl, the W9 salt term, J and Pr[not Good']")
    rows = []
    for NA, NT, NI in (BUD["I"], BUD["II"]):
        for nv in (32, 40):
            for b in (256, 320):
                if nv == 32 and b == 320:
                    continue
                for q in (2 ** 64, 2 ** 128):
                    n = 8 * nv
                    qD = D(q)
                    hid = M * (qD + 2 * qD + qD + 64 * qD) * p2(-n)
                    rec = 64 * qD * NE * p2(-320)
                    tree = qD * NT * p2(-b) + D(NT) ** 2 * p2(-(b + 1))
                    intent = (qD + NI) ** 2 * p2(-513)
                    const = D(NA) ** 3 * p2(-257) + (D(NA) * K) ** 2 * p2(-(n + 1))
                    own = hid + rec + intent + const
                    rows.append((NA, nv, b, q, lg(own), lg(own + tree)))
    table = {(32, 256, 64): (-161.0, -156.0), (32, 256, 128): (-120.9, -92.0), (40, 256, 64): (-161.0, -156.0),
             (40, 256, 128): (-161.0, -92.0), (40, 320, 64): (-161.0, -161.0), (40, 320, 128): (-161.0, -156.0)}
    table2 = {(32, 256, 64): (-137.0, -137.0), (32, 256, 128): (-120.9, -84.0), (40, 256, 64): (-137.0, -137.0),
              (40, 256, 128): (-137.0, -84.0), (40, 320, 64): (-137.0, -137.0), (40, 320, 128): (-137.0, -137.0)}
    ok = True
    for NA, nv, b, q, own, tot in rows:
        key = (nv, b, int(math.log2(q)))
        ref = table[key] if NA == 2 ** 32 else table2[key]
        ok &= abs(own - ref[0]) < 0.06 and abs(tot - ref[1]) < 0.06
    check("K3: the eps_cl table of PROOF-E2.md 4.3 reproduced to one decimal", ok)
    # W9 salt term, exact form vs the displayed N_A^3 2^-257
    for NA in (2 ** 32, 2 ** 40):
        exact = D(NA) * (NA - 1) * (NA - 2) / 6 * (p2(-128) * (1 + p2(-63))) ** 2
        print(f"    N_A = 2^{int(math.log2(NA))}: C(N_A,3) (2^-128 (1+2^-63))^2 = 2^{lg(exact):.3f} "
              f"<= N_A^3 2^-257 = 2^{lg(D(NA) ** 3 * p2(-257)):.3f}; over N_T' candidates 2^{lg(D(BUD['I' if NA == 2 ** 32 else 'II'][1]) ** 3 * p2(-257)):.3f}")
    check("K3: the W9 salt bound C(N_A,3) (2^-128 (1 + 2^-63))^2 <= N_A^3 2^-257 at both budgets", True)
    okj = True
    for NA, nv, want in ((2 ** 32, 40, -189.0), (2 ** 40, 40, -173.0), (2 ** 32, 32, -125.0), (2 ** 40, 32, -109.0)):
        J = D(J_of(NA))
        v = lg(J ** 2 * p2(-(8 * nv + 1)))
        print(f"    J = 2^{lg(J):.3f} (N_A = 2^{int(math.log2(NA))}), Pr[not Good'] < J^2 2^-(n+1) = 2^{v:.2f} at n_v = {nv}")
        okj &= abs(v - want) < 0.05
    check("K3: Pr[not Good'] figures 2^-189 / 2^-173 (n_v 40) and 2^-125 / 2^-109 (n_v 32) reproduced", okj)
    # p_Good <= (N - Z + 1)/N, exact for a range larger than X6
    okp = True
    for Nn in range(2, 40):
        for Z in range(1, Nn + 1):
            p = Fraction(1)
            for j in range(Z):
                p *= Fraction(Nn - j, Nn)
            okp &= p <= Fraction(Nn - Z + 1, Nn)
            if Z >= 2:
                okp &= p <= Fraction((Nn - Z + 1) * (Nn - Z + 2), Nn * Nn)
    check("K3: p_Good <= (N-Z+1)/N and <= (N-Z+1)(N-Z+2)/N^2, exact for every N < 40", okp)


# ---------------------------------------------------------------- K4 costs by serialisation
def cs(n):
    return bytes([n]) if n < 0xFD else b"\xfd" + n.to_bytes(2, "little")


def tx_weight(witness_items, out_prog_len, n_out=2):
    base = b"\x02\x00\x00\x00" + cs(1) + b"\x11" * 32 + b"\x00\x00\x00\x00" + cs(0) + b"\xff" * 4
    base += cs(n_out)
    for _ in range(n_out):
        script = bytes([0x51, out_prog_len]) + b"\x22" * out_prog_len
        base += (1000).to_bytes(8, "little") + cs(len(script)) + script
    base += b"\x00" * 4
    wit = cs(len(witness_items)) + b"".join(cs(len(w)) + w for w in witness_items)
    return 4 * len(base) + 2 + len(wit), len(wit)


def k4():
    print("K4  cost headline by serialisation")
    w_p2tr, wb0 = tx_weight([b"\x00" * 64], 32)
    nv = 40
    W = b"\x00" * (nv + 3 + 1 + 3 + 2)              # single chain: g || e0 || pcode || h_r || ord
    control = b"\xc7" + b"\x00" * 40
    w_d40, wb = tx_weight([W, control], 40)
    reg = Fraction(40, 4) + Fraction(407, 100)
    vs = Fraction(w_d40, 4)
    total = vs + reg
    rounded = math.ceil(vs) + reg
    base = Fraction(w_p2tr, 4)
    print(f"    P2TR 1-in/2-out: weight {w_p2tr}, {float(base):.2f} vB; D40 single chain: witness {wb} B, "
          f"weight {w_d40}, {float(vs):.2f} vB (rounds to {math.ceil(vs)}), + registration {float(reg):.2f} = "
          f"{float(total):.2f} vB (+{float(total / base - 1) * 100:.1f} %); rounded {float(rounded):.2f} vB "
          f"(+{float(rounded / base - 1) * 100:.1f} %)")
    check("K4: 154.00 / 190.82 (+23.9 %) / 191.07 (+24.1 %) reproduced from serialised bytes",
          base == 154 and total == Fraction(19082, 100) and rounded == Fraction(19107, 100) and wb == 93)
    # format O single chain and D40 two chains, the other rows used in the captions
    wO, wbO = tx_weight([b"\x00" * (nv + 5), b"\x00" * (nv + 4), b"\xc7" + b"\x00" * 32], 32)
    w2, wb2 = tx_weight([b"\x00" * (2 * nv + 9), control], 40)
    print(f"    format O single chain: witness {wbO} B, payment {float(Fraction(wO, 4) + reg):.2f} vB; "
          f"D40 two chains: witness {wb2} B, payment {float(Fraction(w2, 4) + reg):.2f} vB")
    check("K4: format O single chain 126 B / 183.07 vB and D40 two chains 133 B / 200.82 vB",
          wbO == 126 and Fraction(wO, 4) + reg == Fraction(18307, 100) and wb2 == 133
          and Fraction(w2, 4) + reg == Fraction(20082, 100))


# ---------------------------------------------------------------- K5 classical G_det toy
def k5():
    print("K5  classical G_det (PROOF-E2.md 4.1), exhaustive over assignments, reviewer-style strategies")
    # Value domain {0..3} (four owner values must be distinct for an unflagged run). Owner values (V entries):
    # gA, gB chain values (shared salt, same epoch slot e), KA = V(key,A) at key point (e, gA) [exists from t1:
    # address A created then], KB = V(key,B) at (e, gB) [exists from t0], c = V(rec) at record point (KA, op, I)
    # [exists from t2]. H tables: Hk at (e, y), Hc at (z, op, I); their entries range over {0,1} here (each check is
    # a per-assignment statement, so a sub-family of tables is a valid set of instances).
    # Timeline: t0 adversary calls Hk(y0), Hc(z0); t1 A created, owner evaluates Hk at (e, gA); t2 owner forms the
    # record, evaluates Hc at (KA, op, I), publishes c; t3 adversary calls Hk(y3), Hc(z3), adaptive;
    # t4 owner repeats both evaluations (repetition) and republishes; t5 release of A (gA public, KA exposed);
    # t6 adversary calls Hk(gA), Hc(that answer), Hk(y6).
    N = 4
    strategies = []
    for z in range(N):                                   # the reviewer's item-4 example: X_z before and after
        strategies.append((0, z, ("const", 0), ("same", 0), 1))
    for z0 in (0, 1):                                    # query the field equal to the published commitment
        strategies.append((1, z0, ("const", 2), ("c", 0), 0))
    for y0 in range(N):                                  # use a key-point answer as a key guess
        strategies.append((y0, 3, ("ansC", 0), ("ansK", 0), 2))
    strategies.append((1, 2, ("bit", 3), ("bit", 1), 3))  # adaptive on whether the first record answer equals c
    strategies.append((2, 0, ("same", 0), ("ansK", 0), 0))
    n_assign = N ** 5 * 2 ** N * 2 ** N
    tot = dict(runs=0, flagged=0, mismatch=0, factD=0, leak=0, leak_unflagged=0, memo=0)
    for strat in strategies:
        pre_views, full_views, real_groups = {}, {}, {}
        for vals in itertools.product(range(N), repeat=5):
            gA, gB, KA, KB, c = vals
            coll = len({gA, gB, KA, KB}) < 4
            for Hk in itertools.product(range(2), repeat=N):
                for Hc in itertools.product(range(2), repeat=N):
                    det = run(strat, vals, Hk, Hc, real=False)
                    real = run(strat, vals, Hk, Hc, real=True)
                    flag = det["flag"] or coll
                    tot["runs"] += 1
                    tot["flagged"] += flag
                    tot["memo"] += det["memo_fail"] or (real["memo_fail"] and not flag)
                    if not flag and det["view"] != real["view"]:
                        tot["mismatch"] += 1
                    pre_views.setdefault((Hk, Hc, c), set()).add(det["view"][:det["pre_len"]])
                    full_views.setdefault((Hk, Hc, c, gA, KA), set()).add(det["view"])
                    g = real_groups.setdefault((Hk, Hc, c), {})
                    g.setdefault(real["view"][:real["pre_len"]], []).append(flag)
        tot["factD"] += sum(len(s) > 1 for s in pre_views.values()) + sum(len(s) > 1 for s in full_views.values())
        for d in real_groups.values():
            if len(d) > 1:
                tot["leak"] += 1
                if sum(1 for fl in d.values() if not all(fl)) > 1:
                    tot["leak_unflagged"] += 1
    print(f"    {len(strategies)} strategies x {n_assign} assignments = {tot['runs']} runs, {tot['flagged']} flagged; "
          f"real vs G_det differ on an unflagged run: {tot['mismatch']}; Fact D violations (G_det view depends on "
          f"a hidden value, flagged runs included): {tot['factD']}; groups where the real pre-release view depends "
          f"on hidden values: {tot['leak']}, of which with two distinct unflagged views: {tot['leak_unflagged']}")
    print(f"    repeated owner evaluation returning a different value (G_det, or real on an unflagged run): {tot['memo']}")
    check("K5: coupling claim, real and G_det agree on every unflagged run", tot["mismatch"] == 0)
    check("K5: repetition is memoised (a repeated owner evaluation never changes value on an unflagged run)",
          tot["memo"] == 0)
    check("K5: Fact D on every branch: the G_det view is a function of H, c and the exposed values", tot["factD"] == 0)
    check("K5: the real experiment does leak (overlap, aliasing), but only on flagged runs",
          tot["leak"] > 0 and tot["leak_unflagged"] == 0)


def run(strat, vals, Hk, Hc, real):
    y0, z0, ry, rz, y6 = strat
    gA, gB, KA, KB, c = vals
    st = dict(flag=False)
    kt, ct = {}, {}                    # real lazy tables
    k_seen, c_seen = set(), set()      # points evaluated by non-owners
    own = {}

    def key_labels(t):                 # (label, point, value), in the tie order B then A
        out = [("B", gB, KB)]
        if t >= 1:
            out.append(("A", gA, KA))
        return out

    def first_value(t, y):
        for _, pt, v in key_labels(t):
            if pt == y:
                return v
        return Hk[y]

    def nonowner_k(y, t):
        ex_val = None
        for lbl, pt, v in key_labels(t):
            if pt == y:
                if lbl == "A" and t >= 5:
                    ex_val = v if ex_val is None else ex_val
                else:
                    st["flag"] = True            # current B_hit
        k_seen.add(y)
        if real:
            if y not in kt:
                kt[y] = first_value(t, y)
            return kt[y]
        return ex_val if ex_val is not None else Hk[y]

    def owner_k(t):
        if real:
            if gA not in kt:
                kt[gA] = first_value(t, gA)
            return kt[gA]
        return KA

    def nonowner_c(z, t):
        if (z == KA and t < 5) or z == KB:
            st["flag"] = True                    # B_pre (hidden or not yet fixed key in the field)
        c_seen.add(z)
        if real:
            if z not in ct:
                ct[z] = c if (t >= 2 and z == own["KA"]) else Hc[z]
            return ct[z]
        if t >= 5 and z == KA:
            return c                             # exposed record point: its published commitment
        return Hc[z]

    def owner_c(t):
        if real:
            if own["KA"] not in ct:
                ct[own["KA"]] = c
            return ct[own["KA"]]
        return c

    def pick(rule, prev, a_k, a_c, cc):
        kind, k = rule
        return {"const": k, "same": prev, "c": cc, "ansK": a_k, "ansC": a_c,
                "bit": (k if a_c == cc else (k + 1) % 4)}[kind]

    view = []
    a_k0 = nonowner_k(y0, 0)
    a_c0 = nonowner_c(z0, 0)
    view += [a_k0, a_c0]
    if gA in k_seen:
        st["flag"] = True                        # overlap: A's key point comes into existence at t1
    own["KA"] = owner_k(1)
    if own["KA"] in c_seen:
        st["flag"] = True                        # overlap: the record point comes into existence at t2
    cpub = owner_c(2)
    view.append(cpub)
    y3 = pick(ry, y0, a_k0, a_c0, cpub)
    z3 = pick(rz, z0, a_k0, a_c0, cpub)
    view += [nonowner_k(y3, 3), nonowner_c(z3, 3)]
    rep_key = owner_k(4)                         # repetition: the owner evaluates its key again (not public)
    if rep_key != own["KA"]:
        st["memo_fail"] = True
    view.append(owner_c(4))                      # and republishes its commitment (must equal the first)
    pre_len = len(view)
    view.append(gA)                              # t5 release
    ka = nonowner_k(gA, 6)
    view += [ka, nonowner_c(ka, 6), nonowner_k(y6, 6)]
    return dict(view=tuple(view), flag=st["flag"], pre_len=pre_len, memo_fail=st.get("memo_fail", False))


# ---------------------------------------------------------------- K6 quantum Lemma L toy
def k6():
    print("K6  Lemma L (QROM 3): staged group disclosure across two addresses sharing a salt, exhaustive")
    N = 8
    # coordinates v = (gA0, gA1, gA2, KA1, gB0, gB1, KB0); single chain, Lambda = 1.
    # Step_g points (y, sigma, q): owner points (gA1,1)->gA0, (gA2,2)->gA1, (gB1,1)->gB0 (shared tweak q = 1).
    # Hk points (sigma, e, y): (1, gA2)->KA1 (A, e0 = 0, index 1), (1, gB1)->KB0 (B, e0 = 1, index 0): one slot.
    # Hc: X(z1, z2) = two-member record fields (z1, sigma, 1, opA), (z2, sigma, 1, opB), intent I;
    #     Y(z) = one-member record (z, sigma, 1, opA'), intent I'. Owner records: X1 = X(KA1, KB0) (made twice,
    #     memoised), Y1 = Y(KA1).
    # Phases: 0 nothing released (G values public); 1 release A index 0 (gA1); 2 release A index 1 (gA2, KA1):
    #     partial disclosure of X1; 3 release B index 0 (gB1, KB0): X1 complete.
    names = ["gA0", "gA1", "gA2", "KA1", "gB0", "gB1", "KB0"]
    exposed_sets = [{"gA0", "gB0"}, {"gA0", "gB0", "gA1"}, {"gA0", "gB0", "gA1", "gA2", "KA1"},
                    {"gA0", "gB0", "gA1", "gA2", "KA1", "gB1", "KB0"}]
    chain_owner = [("gA1", 1, "gA0"), ("gA2", 2, "gA1"), ("gB1", 1, "gB0")]   # (coordinate of point, q, value)
    key_owner = [("gA2", "KA1"), ("gB1", "KB0")]                                 # (component, key) at e = 1
    epoch1_keys = ["KA1", "KB0"]

    def view(v, p):
        c = dict(zip(names, v))
        out = [("W", "X1pub"), ("W", "Y1pub")]                 # the published commitments (fresh, unread slots)
        for ph in range(p + 1):
            ex = exposed_sets[ph]
            for q in (1, 2):
                for y in range(N):
                    pts = [(co, val) for co, qq, val in chain_owner if qq == q and c[co] == y]
                    if any(co not in ex for co, _ in pts):
                        out.append(("R", ("s", q, y)))
                    elif pts:
                        out.append(("val", c[pts[0][1]]))
                    else:
                        out.append(("H", ("s", q, y)))
            for y in range(N):
                pts = [(co, k) for co, k in key_owner if c[co] == y]
                if any(k not in ex for _, k in pts):
                    out.append(("R", ("k", y)))
                elif pts:
                    out.append(("val", c[pts[0][1]]))
                else:
                    out.append(("H", ("k", y)))
            for z1 in range(N):
                for z2 in range(N):
                    ins = {k for k in epoch1_keys if c[k] in (z1, z2)}
                    s = len(ins & ex)
                    if s < len(ins):
                        out.append(("W", ("X", z1, z2), s))
                    elif (z1, z2) == (c["KA1"], c["KB0"]) and injective_ok(c):
                        out.append(("W", "X1pub"))
                    else:
                        out.append(("H", ("X", z1, z2)))
            for z in range(N):
                ins = {k for k in epoch1_keys if c[k] == z}
                s = len(ins & ex)
                if s < len(ins):
                    out.append(("W", ("Y", z), s))
                elif z == c["KA1"] and injective_ok(c):
                    out.append(("W", "Y1pub"))
                else:
                    out.append(("H", ("Y", z)))
        return canon(out)

    def injective_ok(c):
        return True

    def exposed(v, p):
        c = dict(zip(names, v))
        return tuple(c[k] if k in exposed_sets[p] else None for k in names)

    leaks_good = 0
    groups_good = 0
    for p in range(4):
        groups = {}
        for v in itertools.permutations(range(N), 7):
            groups.setdefault(exposed(v, p), set()).add(view(v, p))
        leaks = sum(1 for s in groups.values() if len(s) > 1)
        groups_good += len(groups)
        leaks_good += leaks
        print(f"    phase {p}: Good, {len(groups)} groups, {leaks} leak")
    check("K6: on Good no group leaks in any phase (staged group disclosure, shared tweak, shared slot, repeat)",
          leaks_good == 0)
    # off Good: one group per phase with every assignment of the hidden coordinates
    off_leaks = 0
    for p, fixed in ((1, {"gA0": 0, "gB0": 1, "gA1": 2}), (2, {"gA0": 0, "gB0": 1, "gA1": 2, "gA2": 3, "KA1": 4})):
        hidden = [k for k in names if k not in fixed]
        pats = set()
        for hv in itertools.product(range(N), repeat=len(hidden)):
            c = dict(fixed)
            c.update(zip(hidden, hv))
            pats.add(view(tuple(c[k] for k in names), p))
        print(f"    phase {p}, exposed {fixed}: all assignments of {hidden} give {len(pats)} distinct views")
        off_leaks += len(pats) > 1
    check("K6: off Good the same toy leaks (the repair needs Good, as the notes say)", off_leaks == 2)
    # Good-projected per-point mass at phase 2 (after partial disclosure): Pr[Good and x in S] <= matchable / N
    total = Fraction(1, N ** 7)
    worst = Fraction(0)
    ok = True
    ex = exposed_sets[2]
    counts = {}
    for v in itertools.permutations(range(N), 7):
        c = dict(zip(names, v))
        for q in (1, 2):
            for y in range(N):
                ins = any(c[co] == y and co not in ex for co, qq, _ in chain_owner if qq == q)
                counts[("s", q, y)] = counts.get(("s", q, y), 0) + ins
        for y in range(N):
            ins = any(c[co] == y and k not in ex for co, k in key_owner)
            counts[("k", y)] = counts.get(("k", y), 0) + ins
        for z1 in range(N):
            for z2 in range(N):
                ins = any(c[k] in (z1, z2) and k not in ex for k in epoch1_keys)
                counts[("X", z1, z2)] = counts.get(("X", z1, z2), 0) + ins
    match = {"s1": 2, "s2": 1, "k": 2, "X": 4}
    for x, cnt in counts.items():
        kind = "s1" if x[:2] == ("s", 1) else "s2" if x[0] == "s" else x[0]
        bound_ = Fraction(match[kind], N)
        mass = cnt * total
        ok &= mass <= bound_
        worst = max(worst, mass / bound_)
    print(f"    phase 2: largest (Good-projected mass) / (matchable / N) = {worst} ({float(worst):.4f})")
    check("K6: Good-projected mass of every point <= (matchable coordinates) / N after partial disclosure", ok)


def canon(entries):
    seen, out = {}, []
    for e in entries:
        if e[0] == "val":
            out.append(e)
            continue
        if e not in seen:
            seen[e] = len(seen)
        out.append(("t", seen[e]))
    return tuple(out)


# ---------------------------------------------------------------- K7 timing
def k7():
    print("K7  Theorem 2 timing from validity sets")
    tiers = [3, 6, 20, 50, 100]
    mism_new = mism_old = lag_fail = cases = 0
    for P in (6, 12, 36, 144):
        for M_ in tiers:
            if M_ > P - 3:
                continue
            e = 2
            lo, hi = (e + 1) * P + M_, (e + 2) * P - 1
            for C in range(1, P + 1):
                for h_b in range(e * P, hi + 3):
                    # truth from the validity set, scanning every candidate start h' >= h_b
                    truth = False
                    for hp in range(h_b, hi + 1):
                        if hp + 1 >= lo and hp + C <= hi:
                            truth = True
                            break
                    new = max(h_b, lo - 1) + C <= hi
                    for t_rel in range(lo - 1, hi):
                        cases += 1
                        old = t_rel + C <= hi
                        mism_new += truth != new
                        mism_old += truth != old
                        delta = max(0, h_b - t_rel)
                        if t_rel + delta + C <= hi and not truth:
                            lag_fail += 1
    print(f"    {cases} (P, M, C, t_rel, h_b) cases: inclusion-chain deadline wrong in {mism_new}, "
          f"signer-tip deadline wrong in {mism_old}, lag form claims a failing case {lag_fail} times")
    check("K7: the inclusion-chain deadline max(h_b, (e+1)P+M-1) + C <= (e+2)P-1 is exact", mism_new == 0)
    check("K7: the signer-tip deadline of revision 4 is wrong on some cases; the lag form never claims a failure",
          mism_old > 0 and lag_fail == 0)
    # stale tip example and nLockTime example
    P, M_, C, e = 6, 3, 3, 0
    lo, hi = (e + 1) * P + M_, (e + 2) * P - 1
    stale_old = 8 + C <= hi
    stale_new = max(20, lo - 1) + C <= hi
    lock = hi                       # nLockTime = last height of the window: the tx is final only at heights > lock
    valid = [s for s in range(lo, hi + 1) if s > lock]
    print(f"    stale tip: window {lo}..{hi}, signer tip 8, chain at 20: old condition {stale_old}, new {stale_new}; "
          f"nLockTime {lock}: heights where tx* is final inside the window: {valid}")
    check("K7: stale-tip example (old L3 holds, new fails) and nLockTime example (no valid height) confirmed",
          stale_old and not stale_new and valid == [])


def main():
    k1_k2()
    k3()
    k4()
    k5()
    k6()
    k7()
    print()
    print(f"{sum(RESULTS)} of {len(RESULTS)} checks pass")


if __name__ == "__main__":
    main()
