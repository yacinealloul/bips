"""Checks for PROOF-E2.md revision 13, which answers the items of external review round 12 that concern that note
(the reorganisation rule R3, the ledger wording, the definition behind BAD(iii), the statement of Theorem F's
freshness games, and the recovery scope), with the matching edits in PROOF-E2-E2E.md (4.7, 5.4, 5.8, 6.1, 7).

Run with `python3 -I proof_e2_r13.py` (standard library only). Output saved as proof_e2_r13.out; a second run must
print the same bytes.

  R1  Rule R3 on a toy ledger with two successive reorganisations: after a disconnect the spend is re-evaluated on the
      active branch (inputs, registration pointer, full window for the next height). An eviction on one branch is not
      final: a later branch can bring back the record, the funding output, or a next height inside the window
      (revision 12's "an evicted spend is dead" is false). Every inclusion stays inside [(e+1)P + M_T, (e+2)P - 1]
      (Lemma T(ii)); the re-evaluation equals the per-branch verdict of R1; and when the attempt expired, the wallet
      registered and released a later epoch e', and the old spend is then included in a block created after that
      release, the final chain differs from the released view at a height <= (e'+1)P - 1 (Fork for that release).
  R2  Ledger wording on an exhaustive toy: Fork is contained in (CPF or not AV or not CB), the direction a union bound
      needs; the reverse direction fails (CB failure without Fork, a common-prefix failure above the released epoch
      without Fork); TV is not implied by not Fork, AV and CB; AVT implies AV and TV; the union bounds hold under an
      exact product law; a uniform CP(min M_T) implies every per-tier CP(M_T) and is strictly stronger on some runs.
  R3  BAD(iii) as intent authorization at acceptance equals Forge^acc on every short event sequence; a spend with an
      already signed intent and new signature bytes is in neither and moves the coin exactly as the owner signed.
  R4  Theorem F's statement: Signed(leaf, t) is monotone; the first fresh acceptance is decided by the prefix of the
      classical transcript (a stopping time); the figures with Q a deterministic cap plus V_F = 1,237 terminal calls.
  R5  Recovery scope: the window and RC8 margins recomputed; on a brute-force toy, coins that meet RC8's age invariant
      at the loss keep the half-window margin, and late deposits or reorganised sweeps produce coins that violate it.
  R6  The text of the notes: the corrected passages are gone and the new ones are present.
"""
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


ALLOWED = [(P, M) for P in (6, 12, 36, 144) for M in (3, 6, 20, 50, 100) if M <= P - 3]


# ---------------------------------------------------------------- R1
class Spend:
    """One address of period P and tier M_T; record of epoch e at h_r; funding output at h_f (< h_r); one spend."""

    def __init__(self, P, M, e=10, rec_off=0):
        self.P, self.M, self.e = P, M, e
        self.h_r = e * P + rec_off
        self.h_f = e * P - 1
        self.lo, self.hi = (e + 1) * P + M, (e + 2) * P - 1

    def block_valid(self, br, s):
        """R1: verdict on a block at height s carrying the spend, on branch br (dict height -> block id)."""
        rec = br.get(self.h_r, ("x",))[0] == "rec"
        fund = br.get(self.h_f, ("x",))[0] == "fund"
        return rec and fund and self.h_r < s and s - self.h_r <= 288 and self.lo <= s <= self.hi

    def reevaluate(self, br, tip):
        """R3 (revision 13): inputs, registration pointer and full window for next-block inclusion on the active
        branch. Returns 'eligible', 'wait' (next height below the window), 'expired' (above it) or 'missing'."""
        nxt = tip + 1
        if br.get(self.h_r, ("x",))[0] != "rec" or br.get(self.h_f, ("x",))[0] != "fund":
            return "missing"
        if nxt < self.lo:
            return "wait"
        if nxt > self.hi:
            return "expired"
        return "eligible"


def branch(base, f, tip, tag, drop=()):
    """Blocks of `base` below f, then new blocks f..tip with fresh identities; `drop` lists contents not re-mined."""
    br = {h: base[h] for h in base if h < f}
    for h in range(f, tip + 1):
        old = base.get(h)
        if old is not None and old[0] in ("rec", "fund") and old[0] not in drop:
            br[h] = (old[0], tag)                     # the record or funding transaction re-mined on the new branch
        else:
            br[h] = ("x", tag)
    return br


def r1():
    print("R1  rule R3 after a disconnect: re-evaluation on the active branch, two successive reorganisations")
    n = n_evicted = n_back = 0
    back_by = {"missing": 0, "expired": 0}
    viol_T = mismatch = 0
    n_later = n_later_fork = 0
    for P, M in ALLOWED:
        for rec_off in (0, P - 1):
            S = Spend(P, M, rec_off=rec_off)
            A = {h: ("x", "A") for h in range(0, S.hi + 1)}
            A[S.h_r] = ("rec", "A")
            A[S.h_f] = ("fund", "A")
            for s_a in (S.lo, S.hi):
                if not S.block_valid(A, s_a):
                    continue
                A2 = dict(A)
                A2[s_a] = ("spend", "A")
                fs1 = sorted({S.h_f, S.h_r, S.lo - 1, s_a})
                for f1, tip1, drop1 in itertools.product(fs1, sorted({s_a - 1, s_a, S.hi, S.hi + 2}),
                                                         [(), ("rec",), ("fund",)]):
                    if tip1 < f1 - 1 or f1 > s_a:
                        continue
                    B = branch(A2, f1, tip1, "B", drop1)
                    st1 = S.reevaluate(B, tip1)
                    # the re-evaluation equals the per-branch verdict of a block at the next height (R1)
                    mismatch += (st1 == "eligible") != S.block_valid(B, tip1 + 1)
                    n += 1
                    if st1 in ("eligible", "wait"):
                        continue
                    n_evicted += 1
                    # a second reorganisation from B (or back towards A's contents) to C
                    for f2, tip2, restore in itertools.product(sorted({S.h_f, S.h_r, S.lo - 1, S.lo, S.hi}),
                                                               sorted({S.lo - 1, S.lo, S.hi - 1, S.hi + 1}),
                                                               (False, True)):
                        if tip2 < f2 - 1 or f2 > tip1 + 1:
                            continue
                        src = A if restore else B            # C re-mines A's record and funding, or B's contents
                        C = {h: B[h] for h in B if h < f2}
                        for h in range(f2, tip2 + 1):
                            c = src.get(h, ("x",))[0]
                            C[h] = (c, "C") if c in ("rec", "fund") else ("x", "C")
                        st2 = S.reevaluate(C, tip2)
                        mismatch += (st2 == "eligible") != S.block_valid(C, tip2 + 1)
                        if st2 == "eligible":
                            n_back += 1
                            back_by[st1] += 1
                            s_c = tip2 + 1
                            C[s_c] = ("spend", "C")
                            if not (S.lo <= s_c <= S.hi):
                                viol_T += 1
                    # the wallet registers a later epoch after an expiry on B, then the old spend comes back
                    if st1 != "expired":
                        continue
                    for e2 in (S.e + 1, S.e + 2):
                        rec2 = max(e2 * P, tip1 + 1)
                        if rec2 > (e2 + 1) * P - 1:
                            continue
                        t_rel = (e2 + 1) * P + M - 1                 # earliest release tip (W2)
                        V = dict(B)
                        for h in range(tip1 + 1, t_rel + 1):
                            V[h] = ("rec2", "B") if h == rec2 else ("x", "B")
                        # every reorganisation of V that includes the old spend at s <= hi in a new block
                        for s_c in sorted({S.lo, S.lo + 1, S.hi - 1, S.hi}):
                            for f3 in sorted({S.h_f + 1, S.h_r, S.h_r + 1, S.lo - 1, s_c} & set(range(S.h_f + 1,
                                                                                                     s_c + 1))):
                                C = {h: V[h] for h in V if h < f3}
                                for h in range(f3, s_c):
                                    c = V[h][0] if V[h][0] in ("rec", "fund") else "x"
                                    C[h] = (c, "C")
                                if not S.block_valid(C, s_c):
                                    continue
                                C[s_c] = ("spend", "C")
                                n_later += 1
                                bound = (e2 + 1) * P - 1
                                diff = [h for h in sorted(C) if C[h] != V[h]]
                                n_later_fork += bool(diff) and min(diff) <= bound and s_c <= bound
    print(f"    {n} first reorganisations over {len(ALLOWED)} (P, M_T) pairs, records at both ends of the epoch, spends "
          f"at both window edges, the record or the funding output dropped or kept")
    print(f"    re-evaluations that differ from the per-branch verdict of a block at the next height: {mismatch}")
    print(f"    attempts not eligible on the first new branch (expired or missing input or record): {n_evicted}")
    print(f"    second reorganisations that make the spend eligible again: {n_back} "
          f"(after a missing record or funding output: {back_by['missing']}; after an expiry: {back_by['expired']})")
    print(f"    re-inclusions outside [(e+1)P + M_T, (e+2)P - 1]: {viol_T}")
    print(f"    after an expiry, a later epoch registered and released at the earliest W2 tip, then the old spend "
          f"included in a new block: {n_later} runs, in Fork for the later release (difference at a height <= "
          f"(e'+1)P - 1): {n_later_fork}")
    check("R1 an eviction is not final: later branches restore eligibility (record, funding or window), so revision 12's "
          "'an evicted spend is dead' is false; re-evaluation equals the per-branch verdict; no inclusion leaves the "
          "window", mismatch == 0 and n_back > 0 and back_by["missing"] > 0 and back_by["expired"] > 0
          and viol_T == 0)
    check("R1 after an expiry and a later epoch's release, every inclusion of the old spend in a new block is Fork for "
          "that release", n_later > 0 and n_later_fork == n_later)


# ---------------------------------------------------------------- R2
BODY = ("judged", "late_verdict", "late_body", "none")   # V's body state at a height up to (e+1)P - 1
SECOND = ("no", "unused", "used")                         # a second valid body under V's header, used by C_inf or not


def r2():
    print("R2  ledger wording: the direction of the inclusion, TV, AVT and the uniform common prefix (exhaustive toy)")
    P, M, e = 4, 1, 1
    top = (e + 1) * P - 1                                  # last height of the released epoch
    tips = range((e + 1) * P + M - 1, (e + 2) * P - 1)    # W2's tips
    runs = 0
    inc_ok = True
    rev_cb = rev_cp = tv_alone = 0
    avt_ok = notav_in_fork = True
    # exact product law: weights per slot attribute (deterministic rationals)
    w_hdr = {0: Fr(7, 8), 1: Fr(1, 8)}
    w_body = {"judged": Fr(5, 8), "late_verdict": Fr(1, 8), "late_body": Fr(1, 8), "none": Fr(1, 8)}
    w_sec = {"no": Fr(3, 4), "unused": Fr(1, 8), "used": Fr(1, 8)}
    w_mid = {0: Fr(3, 4), 1: Fr(1, 4)}
    union_ok = True
    for t in tips:
        has_mid = t - M > top                              # a height above the epoch at depth more than M_T
        pr = {k: Fr(0) for k in ("fork", "cpf", "nav", "ncb", "ntv", "navt", "fork_or_ntv")}
        for hdr, body, sec, mid in itertools.product((0, 1), BODY, SECOND, (0, 1) if has_mid else (0,)):
            w = w_hdr[hdr] * w_body[body] * w_sec[sec] * (w_mid[mid] if has_mid else 1)
            runs += 1
            placeholder = body in ("late_body", "none")
            fork = bool(hdr) or placeholder or sec == "used"
            cpf = bool(hdr) or bool(mid)                    # header divergence at a height <= t - M_T
            av = not placeholder
            tv = body == "judged"
            avt = body == "judged"
            cb = sec == "no"
            inc_ok &= (not fork) or cpf or (not av) or (not cb)
            rev_cb += (not cb) and not fork
            rev_cp += cpf and not fork
            tv_alone += (not tv) and av and cb and not fork and not cpf
            avt_ok &= (not avt) or (av and tv)
            notav_in_fork &= av or fork
            for k, v in (("fork", fork), ("cpf", cpf), ("nav", not av), ("ncb", not cb), ("ntv", not tv),
                         ("navt", not avt), ("fork_or_ntv", fork or not tv)):
                pr[k] += w * v
        union_ok &= pr["fork"] <= pr["cpf"] + pr["nav"] + pr["ncb"]
        union_ok &= pr["fork_or_ntv"] <= pr["cpf"] + pr["navt"] + pr["ncb"]
        union_ok &= pr["fork_or_ntv"] <= pr["cpf"] + pr["nav"] + pr["ncb"] + pr["ntv"]
        if t == tips[-1]:
            print(f"    tip {t} (P {P}, M_T {M}, e {e}): Pr[Fork] = {pr['fork']}, Pr[CPF] + Pr[not AV] + Pr[not CB] = "
                  f"{pr['cpf'] + pr['nav'] + pr['ncb']}; Pr[Fork or not TV] = {pr['fork_or_ntv']} <= "
                  f"Pr[CPF] + Pr[not AVT] + Pr[not CB] = {pr['cpf'] + pr['navt'] + pr['ncb']}")
    print(f"    {runs} runs over W2's tips: Fork inside (CPF or not AV or not CB) on every run: {inc_ok}")
    print(f"    reverse direction: CB failure without Fork in {rev_cb} runs; CPF without Fork in {rev_cp} runs")
    print(f"    TV false with AV, CB, no CPF and no Fork in {tv_alone} runs (a valid body published before the release, "
          f"judged after it)")
    print(f"    AVT implies AV and TV: {avt_ok}; not AV implies Fork: {notav_in_fork}; the three union bounds hold: "
          f"{union_ok}")
    check("R2 Fork is contained in the listed failures (the direction the union bound needs), the reverse fails, TV is "
          "a separate premise, and both the separate and the combined (AVT) charges bound Fork or not TV",
          inc_ok and rev_cb > 0 and rev_cp > 0 and tv_alone > 0 and avt_ok and notav_in_fork and union_ok)
    # uniform CP(min M_T) against per-tier CP(M_T): two releases, tiers M1 < M2, one divergence height h
    stronger = implied = 0
    total = 0
    for t1, t2, M1, M2, h in itertools.product(range(8, 13), range(8, 13), (1, 2, 3), (2, 3, 6), range(0, 13)):
        if M1 >= M2:
            continue
        total += 1
        per_tier = h > t1 - M1 and h > t2 - M2           # each release's view agrees at heights <= tip - its tier
        k = min(M1, M2)
        uniform = h > t1 - k and h > t2 - k
        implied += (not uniform) or per_tier
        stronger += per_tier and not uniform
    print(f"    common prefix over {total} two-release cases: uniform CP(min M_T) implies per-tier CP(M_T) in "
          f"{implied} of {total}; per-tier holds and uniform fails in {stronger}")
    check("R2 a uniform CP(min M_T) suffices (it implies every per-tier premise) and is strictly stronger on some runs, "
          "so 'or equivalently' was wrong", implied == total and stronger > 0)


# ---------------------------------------------------------------- R3 and R4
def sequences(max_len=5):
    """Event sequences: ('sign', i) the owner signs intent i; ('acc', i, v) a spend with intent i and signature bytes
    v (0 = the owner's bytes, 1 = other bytes) is accepted."""
    events = [("sign", 0), ("sign", 1), ("acc", 0, 0), ("acc", 0, 1), ("acc", 1, 0), ("acc", 1, 1)]
    for n in range(1, max_len + 1):
        for seq in itertools.product(events, repeat=n):
            signed = set()
            ok = True
            for ev in seq:
                if ev[0] == "acc" and ev[2] == 0 and ev[1] not in signed:
                    ok = False                              # the owner's own bytes exist only after the owner signed
                    break
                if ev[0] == "sign":
                    signed.add(ev[1])
            if ok:
                yield seq


def r3_r4():
    print("R3  BAD(iii) as intent authorization at acceptance; R4  Theorem F's freshness games as stated")
    n = eq = second_sig = second_ok = 0
    mono = stop_prefix = True
    tx = {0: "tx(T0)", 1: "tx(T1)"}                         # the transaction outside the witness, a function of I
    for seq in sequences():
        n += 1
        signed = set()
        owner_tx = {}
        history = []
        bad3 = False
        t_star = None
        for k, ev in enumerate(seq):
            if ev[0] == "sign":
                signed.add(ev[1])
                owner_tx[ev[1]] = tx[ev[1]]               # the owner's transaction, from its stored template
            else:
                fresh = ev[1] not in signed
                bad3 |= fresh
                if fresh and t_star is None:
                    t_star = k
                if not fresh and ev[2] == 1:
                    second_sig += 1
                    second_ok += tx[ev[1]] == owner_tx[ev[1]]
            history.append(frozenset(signed))
        forge_acc = t_star is not None
        eq += bad3 == forge_acc
        mono &= all(history[i] <= history[i + 1] for i in range(len(history) - 1))
        # the stopping time: {t* <= k} is decided by the prefix seq[:k+1]
        for k in range(len(seq)):
            pre = seq[:k + 1]
            s2 = set()
            hit = False
            for ev in pre:
                if ev[0] == "sign":
                    s2.add(ev[1])
                elif ev[1] not in s2:
                    hit = True
            stop_prefix &= hit == (t_star is not None and t_star <= k)
    print(f"    {n} event sequences (up to 5 events, two intents, owner's or other signature bytes)")
    print(f"    BAD(iii) at acceptance equals Forge^acc on {eq} of {n}; accepted spends with an already signed intent "
          f"and other signature bytes: {second_sig}, each outside both events and with the owner's transaction "
          f"outside the witness: {second_ok == second_sig}")
    print(f"    Signed(leaf, t) monotone on every sequence: {mono}; {{t* <= t}} decided by the prefix up to t: "
          f"{stop_prefix}")
    check("R3 BAD(iii) (intent authorization at acceptance) is exactly Forge^acc; a second signature over a signed "
          "intent is neither and moves the coin as signed", eq == n and second_sig > 0 and second_ok == second_sig)
    # Theorem F's figures with Q a deterministic cap and V_F terminal calls (as proof_e2_r12.py H1)
    V_F = 1237
    OWNER_POINTS_PER_LEAF = 4 * 83 * 15 + 4 + 3
    NTs = {"I": p2(36), "II": p2(44)}
    ok = True
    for bud in ("I", "II"):
        NT = NTs[bud]
        bmask = NT * OWNER_POINTS_PER_LEAF * p2(-320)

        def B(Q):
            Q = D(Q) + V_F
            return ((8 * (Q + 1) ** 2 * p2(-320) + bmask).sqrt() + 2 * Q * p2(-160)) ** 2 + NT ** 2 * p2(-257)
        lo, hi = lg(B(1)), lg(B(p2(128)))
        ys = [lg(B(p2(t / 2))) - t / 2 for t in range(0, 257)]
        print(f"    budget {bud:2}: B_F(Q + 1,237) = 2^{lo:.6f} at Q = 1, 2^{hi:.9f} at Q = 2^128, max log2(B/Q) "
              f"{max(ys):.6f}")
        ok &= f"{hi:.9f}" == "-59.456893394" and f"{lo:.6f}" == ("-185.000000" if bud == "I" else "-169.000000")
        ok &= max(ys) < -128
    check("R4 Signed(leaf, t) is monotone, the first fresh acceptance is a stopping time of the classical transcript, "
          "and with Q a deterministic cap plus 1,237 terminal calls the figures are 2^-185 / 2^-169 and 2^-59.456893394",
          mono and stop_prefix and ok)


# ---------------------------------------------------------------- R5
def r5():
    print("R5  recovery scope: necessary age condition, RC8's half window only under its age invariant")
    days = lambda blocks: Fr(blocks * 10, 1440)
    rows = []
    for lam, L in ((1, 1023), (4, 255)):
        for P in (6, 144):
            win = L * P
            margin = L * P // 2 - 2 * P - 1
            rows.append((lam, P, float(days(win)), float(days(margin))))
    print("    window L P and RC8 restore margin L P / 2 - 2 P - 1 - W at W = 0 (days): "
          + "; ".join(f"Lambda {a}, P {b}: {c:.1f} / {d:.1f}" for a, b, c, d in rows))
    ok_fig = [f"{r[2]:.1f}/{r[3]:.1f}" for r in rows] == ["42.6/21.2", "1023.0/509.5", "10.6/5.2", "255.0/125.5"]
    # toy: L epochs of period P from birth e_0 = 0; necessary condition for a restore at height h_R:
    # h_R <= (L - 2) P - 1 - W. A coin meets RC8's invariant at the loss if its address is younger than L P / 2.
    meet_ok = True
    late = reorg = 0
    for L, P, W in itertools.product((8, 10, 12), (2, 3, 4), (0, 1)):
        half = L * P // 2
        deadline = (L - 2) * P - 1 - W
        for loss in range(0, L * P):
            for d in range(0, half - 2 * P - W):          # restore within the RC8 margin of the loss
                h_R = loss + d
                if loss < half:                            # the address meets the invariant at the loss
                    meet_ok &= h_R <= deadline
        # late deposit: the sweep happened before L P / 2, a payment arrives at age a > L P / 2 and the loss follows
        for a in range(half + 1, L * P):
            loss = a
            h_R = loss + max(0, half - 2 * P - 1 - W)
            late += h_R > deadline
        # reorganised sweep: the sweep at age half - 1 is removed by a reorganisation; the coin stays; loss later
        for loss in range(half, L * P):
            h_R = loss + max(0, half - 2 * P - 1 - W)
            reorg += h_R > deadline
    print(f"    toy (L in 8..12, P in 2..4, W in 0..1): every coin meeting the invariant keeps an epoch for a restore "
          f"within the margin: {meet_ok}; late deposits with no epoch left within the margin: {late}; reorganised "
          f"sweeps with no epoch left within the margin: {reorg}")
    check("R5 margins 42.6 / 21.2 days (Lambda 1, P 6) and 10.6 / 5.2 days (Lambda 4, P 6) recomputed; RC8's half "
          "window holds under its age invariant and fails for late deposits and reorganised sweeps",
          ok_fig and meet_ok and late > 0 and reorg > 0)


# ---------------------------------------------------------------- R6
def r6():
    print("R6  the text of the notes")
    here = os.path.dirname(os.path.abspath(__file__))
    rd = lambda f: " ".join(open(os.path.join(here, f), encoding="utf-8").read().split())
    main = rd("PROOF-E2.md")
    e2e = rd("PROOF-E2-E2E.md")
    need = {
        "main": (main, ["Status: revision 13", "external review round 12", "proof_e2_r13.py", "14.12",
                        "re-evaluates the inputs, the registration pointer and the full epoch window for next-block "
                        "inclusion on the active branch", "may register for a later eligible epoch under W5",
                        "The wait tier **M_T** is a different quantity", "Fork contained in the listed ledger failures",
                        "Fork is contained in CPF or not AV or not CB", "**TV.**", "AVT", "CP(min M_T)",
                        "**intent authorization at acceptance**", "not about signature bytes",
                        "a necessary age condition", "age invariant at the loss", "PROOF-E2-r12.md"]),
        "e2e": (e2e, ["Q is a deterministic cap", "Signed(leaf, t) is monotone in t",
                      "The first fresh acceptance is a classical stopping time", "**V_F = 1,237** calls",
                      "**Fork in the listed failures**", "Pr[not AVT]", "that meets RC8's age invariant at the loss",
                      "## 18. Revision 7, second part"]),
    }
    gone = {
        "main": (main, ["An evicted spend is dead", "or equivalently CP(min M_T) over them",
                        "first four failures are inside the excluded event",
                        "If the window passes without confirmation, the attempt is dead; register again"]),
        "e2e": (e2e, ["(the other four failures are inside the excluded event Fork)",
                      "With RC8, every funded address is younger than about L P_alpha / 2 at the loss",
                      "Under RC8 every funded address has at least half its window left at a loss"]),
    }
    miss = [(k, s) for k, (t, ps) in need.items() for s in ps if s not in t]
    stale = [(k, s) for k, (t, ps) in gone.items() for s in ps if s in t]
    print(f"    missing: {miss or 'none'}; stale: {stale or 'none'}")
    check("R6 every round-12 item handled here is in the note it concerns, and none of the corrected passages remains",
          not miss and not stale)


if __name__ == "__main__":
    r1()
    r2()
    r3_r4()
    r5()
    r6()
    print(f"\n{sum(RESULTS)} of {len(RESULTS)} checks pass")
