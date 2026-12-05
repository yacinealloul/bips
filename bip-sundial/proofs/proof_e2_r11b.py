"""Checks for the final pass of PROOF-E2.md revision 11, PROOF-E2-QROM.md revision 9 and PROOF-E2-E2E.md revision 5,
which answers the seventh AI check (PROOF-E2-CHECK7B.md, findings 2 to 12).

Run with `python3 -I proof_e2_r11b.py` (standard library only). Output saved as proof_e2_r11b.out.

  C1  The restore scan's tree values (check 7B, finding 2). Counting every potential (label, birth) leaf and root as a
      tree target breaks the criterion at budget II; argument (a) (Lemma D per label over the birth-indexed candidate
      set) keeps the target set at N_T' and only adds the scan's values to the owner-collision event B_treeown; the
      adopted composed figures do not move. Argument (b) (the scan's evaluations counted as honest calls) as a
      cross-check.
  C2  Argument (a) on an exact toy: one label, three births, one leaf slot per birth, a public query answer y before
      creation, every choice policy that reads only y. The chosen birth's leaf value equals y with probability exactly
      1/N (the law of one value drawn at setup); a policy that reads the slots (forbidden by W10 / D3) reaches
      1 - (1 - 1/N)^3; the union over every potential leaf (3/N) is valid but looser.
  C3  Recovery liveness (finding 4): the delayed-path window L P per (Lambda, P), the last restore height that still
      leaves an epoch (e_R <= e_0 + L - 1, checked by brute force), and the sweep rule's restore deadline.
  C4  Theorem F nits (finding 8): V_F = 1,237 once the verifier's intent hash is counted; B_F(Q + V_F) and the composed
      bound print the same digits; with checksum digits taken least significant first, chain 80 can have a zero-length
      walk, so the most-significant-first order (RFC 8391) is needed by step 5.4.
  C5  Restore inputs (findings 5 and 6): the protocol birth window per pcode fits the 24-bit e_0 field; W9's duplicate
      check in creation order is not reproducible by a restore, in fixed index order it is (exact toy); the real-size
      mismatch probability.
  C6  The text of the three notes: the final-pass items present, the corrected passages gone.
"""
import hashlib
import itertools
import os
from decimal import Decimal, getcontext
from fractions import Fraction as Fr

getcontext().prec = 60
RESULTS = []
D = Decimal
TWO = D(2)
LN2 = TWO.ln()


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    RESULTS.append(bool(ok))
    return ok


def p2(x):
    return TWO ** D(x)


def lg(x):
    x = D(x)
    return float(x.ln() / LN2) if x > 0 else float("-inf")


# ---------------------------------------------------------------- bounds (as in proof_e2_e2e5.py, written out again)
L_MAX = 1023
K_ADDR = 3072
N_E = 144 * 6553
M_SALT = 2
BUDGETS = {"I": (p2(32), p2(36), p2(40)), "II": (p2(40), p2(44), p2(44))}
N_W_OF = {"I": p2(32), "II": p2(40)}
OWNER_POINTS_PER_LEAF = 4 * 83 * 15 + 4 + 3
N_PV = 44
N_BETA = p2(20) * N_PV
N_X = p2(40)


def b_bb(bud, mode="recount", n=320, b=320):
    """Lemma BB's pre-sampled re-count of Theorem 1-Q' (AC, one chain, D40), Spoof inside eps_G'.
    mode: recount (as printed in revision 5) | final (argument (a): the scan's 2 N_A N_beta tree values join the
    owner-collision event B_treeown, not the targets) | alltrees (every potential leaf and root a tree target) |
    scanQ (argument (b): the scan's tree evaluations counted as honest calls in the search terms)."""
    NA, NT, NI = BUDGETS[bud]
    m = M_SALT
    eS = max(64 * m * L_MAX * N_PV * p2(-n), NA * p2(-n), m * N_BETA * p2(-n), N_BETA * p2(-n))
    J = NA * N_BETA * (L_MAX + K_ADDR)
    chain_t = m * N_BETA
    spoof = N_X * NA * N_BETA * p2(-n)
    scan = 2 * NA * N_BETA
    tree_t = NT + scan if mode == "alltrees" else NT
    owner_tree = NT + scan if mode == "final" else NT
    extra = scan if mode == "scanQ" else D(0)
    consts = NA ** 3 * p2(-257) + J ** 2 * p2(-(n + 1))

    def B(Q):
        Q = D(Q)
        Qs = Q + extra
        eG = (Q * eS + 8 * (Qs + 1) ** 2 * (chain_t * p2(-n) + 64 * N_E * p2(-320) + tree_t * p2(-b))
              + 632 * (Qs + NI + 1) ** 3 * p2(-512) + owner_tree ** 2 * p2(-(b + 1)) + spoof)
        return (eG.sqrt() + 2 * Q * eS.sqrt()) ** 2 + consts
    return B


def adv_fb(bud, shift):
    NT = BUDGETS[bud][1]
    bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

    def A(Q):
        Q = D(Q) + shift
        return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
    return A


def lemma_w(Bin, bud, fb, s=320, k_in=320):
    NW = N_W_OF[bud]
    NT = BUDGETS[bud][1]
    es = NW * (p2(-s) + p2(-k_in))
    de = NW ** 2 * (p2(-(s + 1)) + p2(-(k_in + 1)))
    dR = NT ** 2 * p2(-257)

    def B(Q):
        return ((Bin(Q) + dR + fb(Q)).sqrt() + 2 * D(Q) * es.sqrt()) ** 2 + de
    return B


def crossover(B, lo=0.0, hi=400.0):
    for _ in range(80):
        mid = (lo + hi) / 2
        if B(p2(mid)) >= 1:
            hi = mid
        else:
            lo = mid
    return lo


def per_query(B):
    ts = [i / 2 for i in range(0, 257)]
    ys = [lg(B(p2(t))) - t for t in ts]
    convex = all(ys[i - 1] - 2 * ys[i] + ys[i + 1] >= -1e-9 for i in range(1, len(ys) - 1))
    return max(ys), convex


def worst_steps(msb_first=True):
    """Worst number of chain steps of one verification and the smallest walk of chain 80 (the first checksum chain)."""
    worst, min80 = 0, 15
    for s in range(0, 80 * 15 + 1):
        ck = 80 * 15 - s
        cks = [(ck >> (4 * (2 - i))) & 15 for i in range(3)]
        if not msb_first:
            cks = cks[::-1]
        worst = max(worst, ck + sum(15 - c for c in cks))
        min80 = min(min80, 15 - cks[0])
    return worst, min80


# ---------------------------------------------------------------- C1
def c1():
    print("C1  the restore scan's tree values: targets, owner collisions, or honest calls")
    steps, _ = worst_steps()
    V_F = steps + 1 + 1 + 1 + 2 + 2     # chain steps, intent hash I, digest, key commitment, two nodes, leaf, branch
    out = {}
    for bud in ("I", "II"):
        NA, NT, _ = BUDGETS[bud]
        rows = {}
        for mode, tag, shift in (("recount", "revision 5 as printed (V_F 1,236)", V_F - 1),
                                 ("final", "final pass: argument (a), V_F 1,237", V_F),
                                 ("alltrees", "every potential leaf and root a target", V_F),
                                 ("scanQ", "argument (b): scan as honest calls", V_F)):
            Bc = lemma_w(b_bb(bud, mode), bud, adv_fb(bud, shift))
            mx, cv = per_query(Bc)
            rows[mode] = (lg(Bc(p2(128))), lg(Bc(1)), mx, cv, crossover(Bc))
            print(f"    budget {bud:2} {tag:40s}: 2^{rows[mode][0]:.6f} at 2^128; 2^{rows[mode][1]:.3f} at Q = 1; "
                  f"crossover 2^{rows[mode][4]:.4f}; max log2(B/Q) {mx:.3f}")
        tro = lg((NT + 2 * NA * N_BETA) ** 2 * p2(-321))
        print(f"    budget {bud:2} B_treeown over N_T' + 2 N_A N_beta = 2^{lg(NT + 2 * NA * N_BETA):.2f} owner tree "
              f"values: 2^{tro:.1f} (over N_T' alone 2^{lg(NT ** 2 * p2(-321)):.1f})")
        out[bud] = (rows, tro)
    ok = abs(out["I"][0]["final"][0] + 23.972237) < 5e-7 and abs(out["II"][0]["final"][0] + 15.974472) < 5e-7
    ok &= all(abs(v[0]["final"][0] - v[0]["recount"][0]) < 5e-7 and abs(v[0]["final"][1] - v[0]["recount"][1]) < 5e-4
              for v in out.values())
    ok &= all(v[0]["final"][2] <= -128 and v[0]["final"][3] for v in out.values())
    check("C1 argument (a): the adopted figures -23.972237 / -15.974472 do not move (B_treeown with the scan's values "
          "and V_F = 1,237 included); criterion met", ok)
    ok2 = out["II"][0]["alltrees"][2] > -128 and out["I"][0]["alltrees"][2] <= -128
    ok2 &= all(v[0]["scanQ"][2] <= -128 for v in out.values())
    ok2 &= abs(out["II"][0]["scanQ"][2] + 136.839) < 1e-3 and abs(out["I"][0]["scanQ"][1] + 160.839) < 1e-3
    check("C1 every potential tree as a target fails at budget II (as check 7B found); argument (b) meets the criterion "
          "at both budgets (-151.97 / -136.84)", ok2)
    return out


# ---------------------------------------------------------------- C2
def c2():
    print("C2  argument (a) on an exact toy (one label, three births, leaf values in a space of N = 4)")
    N, NB = 4, 3
    pol_ok, worst = True, Fr(0)
    for f in itertools.product(range(NB), repeat=N):       # every policy y -> birth (reads only the public answer y)
        hit = Fr(0)
        for y in range(N):
            for slots in itertools.product(range(N), repeat=NB):
                hit += Fr(1, N ** (NB + 1)) * (slots[f[y]] == y)
        pol_ok &= hit == Fr(1, N)
        worst = max(worst, hit)
    grind = Fr(0)
    for y in range(N):
        for slots in itertools.product(range(N), repeat=NB):
            pick = next((i for i in range(NB) if slots[i] == y), 0)
            grind += Fr(1, N ** (NB + 1)) * (slots[pick] == y)
    print(f"    81 policies that read only y: Pr[chosen leaf value = y] = {worst} for every one (one value drawn at "
          f"setup: 1/{N}); a policy that reads the slots: {grind} = 1 - (3/4)^3; union over all potential leaves: "
          f"{Fr(NB, N)}")
    check("C2 with choices that read no hidden value the chosen slot has the law of one setup value (1/N exactly); the "
          "union over every potential leaf is looser, and reading the slots breaks it", pol_ok and grind == 1 - Fr(3, 4) ** 3)


# ---------------------------------------------------------------- C3
def c3():
    print("C3  recovery liveness: the delayed-path window and the last useful restore")
    ok = True
    # brute force: the last restore view tip h_R (margin W) with e_R = floor((h_R + W) / P) + 2 <= e_0 + L - 1
    for P in (6, 12, 36, 144):
        for Lw in (5, 9, 17):
            for W in (0, 1, P - 1, P + 2):
                for e0 in (0, 1, 7):
                    last = max(h for h in range(0, (e0 + Lw + 3) * P) if (h + W) // P + 2 <= e0 + Lw - 1)
                    ok &= last - e0 * P == (Lw - 2) * P - 1 - W
    print(f"    brute force (P 6 to 144, small L, W, e_0): last useful h_R = e_0 P + (L - 2) P - 1 - W: {ok}")
    rows = []
    for lam, Lv in ((1, 1023), (4, 255)):
        cells = []
        for P in (6, 12, 36, 144):
            days = Lv * P * 10 / 60 / 24
            last = ((Lv - 2) * P - 1) * 10 / 60 / 24
            cells.append((P, days, last))
        rows.append((lam, Lv, cells))
        print(f"    Lambda {lam} (L {Lv:,}): " + "; ".join(
            f"P {P}: window {d:.1f} days, last restore {la:.1f} days after birth (W = 0)" for P, d, la in cells))
    sweep = [(lam, Lv, P, (Lv * P // 2 - 2 * P - 1) * 10 / 60 / 24) for lam, Lv in ((1, 1023), (4, 255))
             for P in (6, 144)]
    print("    sweep at age L P / 2 (RC8): a restore within " + "; ".join(
        f"{d:.1f} days (Lambda {lam}, P {P})" for lam, Lv, P, d in sweep) + " of the loss still finds an epoch "
        "for every swept address (W = 0)")
    ok &= abs(rows[0][2][0][1] - 42.625) < 1e-9 and abs(rows[1][2][0][1] - 10.625) < 1e-9
    check("C3 the window table (42.6 days at Lambda 1, P 6; 10.6 days at Lambda 4, P 6) and the restore deadline "
          "(L - 2) P - 1 - W blocks after birth", ok)


# ---------------------------------------------------------------- C4
def c4():
    print("C4  Theorem F nits: V_F with the intent hash, and the order of the checksum digits")
    steps, min80 = worst_steps(True)
    steps_l, min80_l = worst_steps(False)
    V_F = steps + 1 + 1 + 1 + 2 + 2
    print(f"    most significant first: worst chain steps {steps}, chain 80 walks >= {min80}; V_F = {steps} + intent "
          f"hash + digest + key commitment + 2 nodes + leaf + branch = {V_F}")
    print(f"    least significant first: worst chain steps {steps_l}, chain 80 walks >= {min80_l} (a zero-length walk "
          f"exists)")
    ok = steps == 1230 and min80 == 11 and V_F == 1237 and min80_l == 0
    for bud, w1 in (("I", -185.0), ("II", -169.0)):
        a, bb = adv_fb(bud, 1236), adv_fb(bud, 1237)
        print(f"    budget {bud:2}: B_F(Q + 1,236) 2^{lg(a(p2(128))):.9f} / 2^{lg(a(1)):.3f}; B_F(Q + 1,237) "
              f"2^{lg(bb(p2(128))):.9f} / 2^{lg(bb(1)):.3f} (Q = 2^128 / Q = 1)")
        ok &= abs(lg(bb(p2(128))) + 59.456893394) < 1e-9 and abs(lg(bb(1)) - w1) < 1e-3
        ok &= f"{lg(a(p2(128))):.9f}" == f"{lg(bb(p2(128))):.9f}"
    check("C4 V_F = 1,237 moves no printed digit of B_F; the leading checksum digit bound needs most-significant-first "
          "order", ok)


# ---------------------------------------------------------------- C5
def c5():
    print("C5  restore inputs: the protocol birth window and W9's duplicate check in index order")
    H0_MAX = min((2 ** 24 - 2 ** 20) * P for P in (6, 12, 36, 144))
    years = (2 ** 20) * 6 * 10 / 60 / 24 / 365.25
    print(f"    birth window per pcode [floor(H_0 / P), floor(H_0 / P) + 2^20) fits le24(e_0) for every P when "
          f"H_0 < {H0_MAX:,}; at P = 6 it spans {years:.1f} years")
    ok = H0_MAX > 10 ** 7 and years > 100

    # exact toy: 3 labels, 2 candidates each, salts in {0, 1}; W9 rejects a candidate whose salt equals an earlier
    # accepted salt, falling back to the next candidate (here: the last candidate is always kept)
    def accept(order, salts):
        acc, seen = {}, set()
        for lab in order:
            c = 0 if salts[lab][0] not in seen else 1
            acc[lab] = c
            seen.add(salts[lab][c])
        return acc
    mism_creation, mism_index, total = 0, 0, 0
    for salts in itertools.product(itertools.product(range(2), repeat=2), repeat=3):
        for order in itertools.permutations(range(3)):
            total += 1
            dev_creation = accept(order, salts)
            dev_index = accept(range(3), salts)
            restore = accept(range(3), salts)
            mism_creation += dev_creation != restore
            mism_index += dev_index != restore
    print(f"    toy (3 labels, 2 candidates, 1-bit salts, every creation order): restore in index order differs from a "
          f"device that ran W9 in creation order in {mism_creation} of {total} cases; from a device that ran it in "
          f"index order in {mism_index}")
    for C in (2 ** 10, 2 ** 20):
        print(f"    real size, {C:,} labels below the cap: a creation-order device and an index-order restore can differ "
              f"only on a repeated 128-bit salt, probability <= C^2 2^-129 = 2^{lg(D(C) ** 2 * p2(-129)):.0f}")
    ok &= mism_creation > 0 and mism_index == 0
    check("C5 the birth window fits the 24-bit field for any activation height below 94 million blocks; W9 in fixed "
          "index order is reproducible by a restore, in creation order it is not", ok)


# ---------------------------------------------------------------- C6
def c6():
    print("C6  the text of the three notes (final pass of revision 11 / 9 / 5)")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md").split("## 13. Revision 2")[0]
    qrom = rd("PROOF-E2-QROM.md").split("## 13. Revision 2")[0]
    e2e = rd("PROOF-E2-E2E.md").split("## 9. Revision 2")[0]
    need = {
        "e2e": (e2e, ["PROOF-E2-CHECK7B.md", "Lemma D per label", "C_lambda", "honest calls", "-136.84",
                      "not created by time t", "every chain view", "E_act", "C_lab", "in fixed index order",
                      "label at or above C_lab", "RC8", "42.6 days", "10.6 days", "(L - 2) P_alpha - 1 - W",
                      "V_F = 1,237", "most significant first", "conditionally independent of (e, R) given (u, Z)",
                      "valid published body", "Fact F2", "proof_e2_r11b.py", "Term (b) and term (d)"]),
        "qrom": (qrom, ["PROOF-E2-CHECK7B.md", "Lemma D per label", "honest calls", "not created by time t",
                        "`PROOF-E2-E2E.md` (revision 5)"]),
        "main": (main, ["PROOF-E2-CHECK7B.md", "Theorem RC", "42.6 days", "proof_e2_r11b.py"]),
    }
    gone = {
        "e2e": (e2e, ["their outputs are in no program on chain outside Spoof, so they are not tree targets",
                      "for every index that is never created, its chain-top",
                      "below the address cap fixed at setup, in the creation order",
                      "has not been rewritten for birth-indexed tables by this note",
                      "Given (e, R, u, Z), the triple (G, D', rho) is independent of (e, R)",
                      "**V_F <= 1,236**", "e_0 in [E_w, E_w + 2^20)"]),
        "qrom": (qrom, ["their outputs are in no program on chain outside Spoof, so they are not tree targets",
                        "(revision 4, being rewritten by its author after round 10)"]),
        "main": (main, ["this note neither checks nor uses it"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("C6 every check-7B fix is in the note it concerns, and none of the corrected passages remains",
          not miss and not stale)


if __name__ == "__main__":
    c1()
    c2()
    c3()
    c4()
    c5()
    c6()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
