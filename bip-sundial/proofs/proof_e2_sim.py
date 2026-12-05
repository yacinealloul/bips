"""proof_e2_sim.py: toy-ledger check of the E2 sealed-epoch design exactly as specified in PROOF-E2.md.

Run: python3 -I proof_e2_sim.py

Real hashes at the specified sizes, small heights and epoch lengths. Both value profiles of section 1.2:
n_v = 32 (tagged SHA-256 chain steps) and n_v = 40 (SHAKE256 chain steps, 40-byte values and keys). Keys,
records and intents are SHAKE256. The key input is tweaked by the salt and the epoch (revision, finding 2).
The validator implements rules V1 to V8 of PROOF-E2.md section 1.5 (without the Merkle path: the leaf
(F, G, e0, pcode) is compared directly, which is what the depth-1 path check reduces to), including the
same-P group rule of V7.

The adversary knows every released chain value the moment it is released, knows every owner intent in
the clear (worst case: the payee of an abandoned intent), and derives every chain value it can reach by
hashing from released values. It controls every block at heights >= F (fork point F = t + 1 - R after
the last release at tip t); heights < F are the honest chain. It tries every key it can compute, every
epoch, every record height and spend height it controls, its own records, the owner's records, copies,
and every ladder level. A theft is a valid spend whose (intent, epoch, level) the owner did not release.

Each scenario compares the exhaustive search with the closed form of Theorem 1: theft is possible
if and only if the fork reaches back into the latest released epoch, F <= (e_rel + 1) P - 1.
Necessity scenarios show which rule each failure needs.

Revision 5 adds S11 (nLockTime beyond the window) and S12 (stale signer tip), negative tests for the round-7
review items 6 and 7. Revision 7 adds S13 (a shallow fork above the released epoch removes the funding transaction),
the negative test for revision 6's L5a (round-8 item 7). Output kept in proof_e2_sim.out (revision 6's output, without
S13, in proof_e2_sim_r6.out).
"""
import hashlib

HORIZON = 64


def th(tag, msg):
    t = hashlib.sha256(tag).digest()
    return hashlib.sha256(t + t + msg).digest()


def sh(dom, msg, n):
    h = hashlib.shake_256()
    h.update(bytes([len(dom)]) + dom + msg)
    return h.digest(n)


def be(x, n):
    return x.to_bytes(n, "big")


def intent_digest(name):
    return sh(b"SE2/intent", name, 64)


def le24(x):
    return x.to_bytes(3, "little")


PROFILE = {"nv": 32}       # set by main(): 32 = SHA-256 steps, 40 = SHAKE256 steps


def step(tag, x, salt, pos):
    """One chain step at tweak (salt, pos), in the active value profile."""
    if PROFILE["nv"] == 32:
        return th(tag, x + salt + be(pos, 4))
    return sh(tag, x + salt + be(pos, 4), 40)


def key_of(salt, e, fpart, gkey):
    """kappa = SH("SE2/key", sigma || le24(e) || f_i || g_key, n_v); fpart is empty for the single chain."""
    return sh(b"SE2/key", salt + le24(e) + fpart + gkey, PROFILE["nv"])


class Addr:
    """One address. two=True: forward chain f and backward chain g (the specified design).
    two=False: the single backward chain variant (E2-1c)."""

    def __init__(self, name, P, M, Lam=1, L=8, e0=1, two=True):
        self.P, self.M, self.Lam, self.L, self.e0, self.two = P, M, Lam, L, e0, two
        nv = PROFILE["nv"]
        sec = sh(b"SE2/addr", name, nv)
        self.salt = sh(b"toy-sibling", name, 32)[:16]
        self.f = [sh(b"SE2/ftop", sec + self.salt, nv)]
        for i in range(L):
            self.f.append(step(b"SE2/f", self.f[i], self.salt, i))
        N = Lam * L
        self.g = [None] * (N + 1)
        self.g[N] = sh(b"SE2/gtop", sec + self.salt, nv)
        for q in range(N, 0, -1):
            self.g[q - 1] = step(b"SE2/g", self.g[q], self.salt, q)
        self.F = self.f[L] if two else b""
        self.G = self.g[0]

    def release(self, i, j):
        """What the owner hands out for epoch index i at ladder level j."""
        return ("rel", i, j, self.f[i] if self.two else None, self.g[self.Lam * i + j + 1])

    def kappa(self, i):
        return key_of(self.salt, self.e0 + i, self.f[i] if self.two else b"", self.g[self.Lam * i + 1])


def record(members, I):
    """members: list of (kappa, salt, epoch, op) in input order."""
    body = bytes([len(members)])
    for k, salt, e, op in members:
        body += k + salt + e.to_bytes(3, "little") + op
    return sh(b"SE2/rec", body + I, 40)


def member_key(a, wit, s, h_r, D=1, M_override=None):
    """Rules V4 and V5 for one input; returns (kappa, epoch) or None."""
    M = a.M if M_override is None else M_override
    e = h_r // a.P
    i = e - a.e0
    if not (0 <= i < a.L):
        return None
    if not (e + 1 <= s // a.P <= e + D and s - (e + 1) * a.P >= M):
        return None
    if s - h_r > 288 or h_r >= s:
        return None
    j = wit["j"]
    if not (0 <= j < a.Lam):
        return None
    q = a.Lam * i + j + 1
    x = wit["g"]
    if x is None:
        return None
    gkey = None
    for st in range(q):
        if st == j:
            gkey = x
        x = step(b"SE2/g", x, a.salt, q - st)
    if q == j:
        gkey = x
    if x != a.G:
        return None
    fpart = b""
    if a.two:
        y = wit["f"]
        if y is None:
            return None
        fpart = y
        for k in range(i, a.L):
            y = step(b"SE2/f", y, a.salt, k)
        if y != a.F:
            return None
    return key_of(a.salt, e, fpart, gkey), e


def spend_valid(chain, s, inputs, I, D=1, M_override=None):
    """inputs: list of (addr, op, wit) sharing one pointer wit['ptr'] = (h_r, ord). Rule V7."""
    h_r, ordn = inputs[0][2]["ptr"]
    if len({a.P for a, _, _ in inputs}) != 1:
        return False                      # V7: every member of a group has the same P
    recs = chain.get(h_r, [])
    if ordn >= len(recs):
        return False
    mem = []
    for a, op, wit in inputs:
        r = member_key(a, wit, s, h_r, D, None if M_override is None else M_override.get(op))
        if r is None:
            return False
        mem.append((r[0], a.salt, r[1], op))
    return recs[ordn] == record(mem, I)


# ---------------------------------------------------------------- adversary knowledge
def derive(a, releases):
    """Every chain value reachable by hashing from released values (f forward, g backward)."""
    kf, kg = {}, {}
    for _, i, j, fv, gv in releases:
        if a.two:
            y = fv
            for k in range(i, a.L + 1):
                kf.setdefault(k, y)
                if k < a.L:
                    y = step(b"SE2/f", y, a.salt, k)
        q = a.Lam * i + j + 1
        x = gv
        for pos in range(q, -1, -1):
            kg.setdefault(pos, x)
            if pos > 0:
                x = step(b"SE2/g", x, a.salt, pos)
    return kf, kg


def computable(a, kf, kg):
    out = []
    for i in range(a.L):
        for j in range(a.Lam):
            if (not a.two or i in kf) and (a.Lam * i + j + 1) in kg:
                out.append((i, j, kf.get(i), kg[a.Lam * i + j + 1]))
    return out


def window(a, e, D=1, M=None):
    M = a.M if M is None else M
    return [s for s in range((e + 1) * a.P, min((e + 1 + D) * a.P, HORIZON)) if s - (e + 1) * a.P >= M]


def search_theft(a, op, honest, F, releases, owner_recs, authorized, D=1, M_override=None, one=True):
    """Exhaustive attack search on one coin. honest: dict height -> list of records (honest chain).
    owner_recs: list of (h, ord, epoch_index, intent_name). authorized: set of (intent, epoch_index, level).
    The adversary keeps the honest chain below F, keeps every owner record (it may), and adds one own
    record per attempt at any height >= F."""
    kf, kg = derive(a, releases)
    intents = {b"T_ADV"} | {r[3] for r in owner_recs}
    found = []
    for i, j, fv, gv in computable(a, kf, kg):
        e = a.e0 + i
        Mx = None if M_override is None else M_override.get(op)
        for s in window(a, e, D, Mx):
            if s < F:
                continue
            # The adversary's fork keeps every honest record (keeping records never hurts it) and may
            # add its own at heights >= F.
            # (1) existing records (owner records, copies) at their places, every intent
            for h in range(e * a.P, (e + 1) * a.P):
                recs = honest.get(h, [])
                for o in range(len(recs)):
                    for nm in intents:
                        if (nm, i, j) in authorized:
                            continue
                        wit = {"f": fv, "g": gv, "j": j, "ptr": (h, o)}
                        if spend_valid(honest, s, [(a, op, wit)], intent_digest(nm), D, M_override):
                            found.append(("existing", nm, i, j, h, s))
                            if one:
                                return found
            # (2) own record at any controlled height of epoch e
            k = key_of(a.salt, e, fv if a.two else b"", kg[a.Lam * i + 1])
            for h in range(max(F, e * a.P), min((e + 1) * a.P, s)):
                c = record([(k, a.salt, e, op)], intent_digest(b"T_ADV"))
                ch = {hh: list(v) for hh, v in honest.items()}
                ch[h] = ch.get(h, []) + [c]
                wit = {"f": fv, "g": gv, "j": j, "ptr": (h, len(ch[h]) - 1)}
                if spend_valid(ch, s, [(a, op, wit)], intent_digest(b"T_ADV"), D, M_override):
                    found.append(("own", b"T_ADV", i, j, h, s))
                    if one:
                        return found
    return found


def check(label, ok):
    print(("  PASS  " if ok else "  FAIL  ") + label)
    return ok


# ---------------------------------------------------------------- scenarios
def s1_single_release(two):
    """One release. Abandoned owner records in the epochs before and after. Every P, M, Lam, level,
    record height, release tip and fork depth."""
    cases = mism = thefts = 0
    for P in (3, 4, 5):
        for M in range(1, P):
            for Lam in (1, 2):
                for jrel in range(Lam):
                    a = Addr(b"S1-%d-%d-%d-%d" % (P, M, Lam, two), P, M, Lam, L=8, e0=1, two=two)
                    op = b"coinA".ljust(36, b"\0")
                    for e in (3,):
                        i = e - a.e0
                        hon = {}
                        recs = []
                        # abandoned unreleased owner records in epochs e-1 and e+1, owner record in e
                        for (ee, nm) in ((e - 1, b"T_AB_prev"), (e, b"T_OWN"), (e + 1, b"T_AB_next")):
                            h = ee * P + (P - 1 if ee == e else 0)
                            c = record([(a.kappa(ee - a.e0), a.salt, ee, op)], intent_digest(nm))
                            hon.setdefault(h, []).append(c)
                            recs.append((h, len(hon[h]) - 1, ee - a.e0, nm))
                        rel = [a.release(i, jrel)]
                        auth = {(b"T_OWN", i, jj) for jj in range(jrel + 1)}
                        for t in range((e + 1) * P + M - 1, (e + 2) * P - 1):
                            for R in range(0, t - e * P + 2):
                                F = t + 1 - R
                                got = bool(search_theft(a, op, hon, F, rel, recs, auth))
                                pred = F <= (e + 1) * P - 1
                                cases += 1
                                thefts += got
                                mism += got != pred
    return cases, thefts, mism


def s2_two_releases(two):
    """Withheld first attempt in e1, re-registration in e2 > e1, abandoned owner record in between.
    The fork comes after the second release."""
    cases = mism = thefts = 0
    for P in (3, 4):
        for M in range(1, P):
            for gap in (1, 2):
                a = Addr(b"S2-%d-%d-%d-%d" % (P, M, gap, two), P, M, 1, L=8, e0=1, two=two)
                op = b"coinA".ljust(36, b"\0")
                e1, e2 = 2, 2 + gap
                hon, recs = {}, []
                plan = [(e1, b"T1"), (e2, b"T2")] + ([(e1 + 1, b"T_AB_mid")] if gap == 2 else [])
                for ee, nm in plan:
                    h = ee * P
                    c = record([(a.kappa(ee - a.e0), a.salt, ee, op)], intent_digest(nm))
                    hon.setdefault(h, []).append(c)
                    recs.append((h, len(hon[h]) - 1, ee - a.e0, nm))
                rel = [a.release(e1 - a.e0, 0), a.release(e2 - a.e0, 0)]
                auth = {(b"T1", e1 - a.e0, 0), (b"T2", e2 - a.e0, 0)}
                for t in range((e2 + 1) * P + M - 1, (e2 + 2) * P - 1):
                    for R in range(0, t - e1 * P + 2):
                        F = t + 1 - R
                        got = bool(search_theft(a, op, hon, F, rel, recs, auth))
                        pred = F <= (e2 + 1) * P - 1
                        cases += 1
                        thefts += got
                        mism += got != pred
    return cases, thefts, mism


def s3_d2_necessity():
    """Spend window of D = 2 epochs instead of 1: does a later release revive an abandoned record
    without any reorg (R = 0)?"""
    P, M = 4, 1
    out = {}
    for two, extra in ((False, False), (True, False), (True, True)):
        a = Addr(b"S3-%d-%d" % (two, extra), P, M, 1, L=8, e0=1, two=two)
        op = b"coinA".ljust(36, b"\0")
        e_ab, e2 = 3, 4
        hon, recs = {}, []
        for ee, nm in ((e_ab, b"T_AB"), (e2, b"T2")):
            c = record([(a.kappa(ee - a.e0), a.salt, ee, op)], intent_digest(nm))
            hon.setdefault(ee * P, []).append(c)
            recs.append((ee * P, 0, ee - a.e0, nm))
        rel = ([a.release(2 - a.e0, 0)] if extra else []) + [a.release(e2 - a.e0, 0)]
        auth = {(b"T2", e2 - a.e0, 0)} | ({(b"none", 1, 0)} if extra else set())
        t = (e2 + 1) * P + M - 1            # release of e2 at its earliest; e_ab's D = 2 window is still open
        got = search_theft(a, op, hon, t + 1, rel, recs, auth, D=2, one=False)
        out[(two, extra)] = any(g[1] == b"T_AB" for g in got)
    return out


def s4_no_sealing():
    """Release allowed while epoch e is still open (no sealing): a withholding host steals with R = 0."""
    P, M = 4, 1
    res = {}
    for two in (True, False):
        a = Addr(b"S4-%d" % two, P, M, 1, L=8, e0=1, two=two)
        op = b"coinA".ljust(36, b"\0")
        e = 3
        c = record([(a.kappa(e - a.e0), a.salt, e, op)], intent_digest(b"T_OWN"))
        hon = {e * P: [c]}
        recs = [(e * P, 0, e - a.e0, b"T_OWN")]
        t = e * P + 1                        # released inside epoch e, tip still in e
        got = search_theft(a, op, hon, t + 1, [a.release(e - a.e0, 0)], recs, {(b"T_OWN", e - a.e0, 0)},
                           D=2, M_override={op: 0})
        res[two] = bool(got)
    return res


def s5_reuse_tiers():
    """Two coins at one address, records for both in epoch e, the low-value coin A released first.
    Per-coin wait M(val) (A: 1, B: 3) against the address tier M_T = 3 for both. Smallest fork depth R
    (counted from the release tip) that lets the adversary spend B with its own intent."""
    P = 6
    out = {}
    for rule in ("per-coin", "tier"):
        a = Addr(b"S5-" + rule.encode(), P, 3, 1, L=6, e0=1, two=True)
        opA, opB = b"coinA".ljust(36, b"\0"), b"coinB".ljust(36, b"\0")
        Mo = {opA: 1, opB: 3} if rule == "per-coin" else {opA: 3, opB: 3}
        e = 3
        k = a.kappa(e - a.e0)
        hon = {e * P: [record([(k, a.salt, e, opA)], intent_digest(b"T_A")),
                       record([(k, a.salt, e, opB)], intent_digest(b"T_B"))]}
        recs = [(e * P, 0, e - a.e0, b"T_A"), (e * P, 1, e - a.e0, b"T_B")]
        t = (e + 1) * P + Mo[opA] - 1        # A released at its own earliest tip
        rel = [a.release(e - a.e0, 0)]
        auth = {(b"T_A", e - a.e0, 0), (b"T_B", e - a.e0, 0)}
        minR = None
        for R in range(0, 12):
            if search_theft(a, opB, hon, t + 1 - R, rel, recs, auth, M_override=Mo):
                minR = R
                break
        out[rule] = (minR, Mo[opB])
    return out


def s6_copies_boundary_ladder():
    res = []
    P, M = 4, 1
    a = Addr(b"S6", P, M, 2, L=8, e0=1, two=True)
    op = b"coinA".ljust(36, b"\0")
    e = 3
    i = e - a.e0
    c = record([(a.kappa(i), a.salt, e, op)], intent_digest(b"T_OWN"))
    rel = a.release(i, 0)
    wit = {"f": rel[3], "g": rel[4], "j": 0}
    s = (e + 1) * P + M
    # copy of the owner's record placed in epoch e + 1: the pointer gives epoch e+1, whose key differs
    ch = {e * P: [c], (e + 1) * P: [c]}
    res.append(check("owner witness against the copy in epoch e+1 is rejected",
                     not spend_valid(ch, s + P, [(a, op, {**wit, "ptr": ((e + 1) * P, 0)})],
                                     intent_digest(b"T_OWN"))))
    res.append(check("a copy inside epoch e carries the same intent (valid, harmless)",
                     spend_valid({e * P: [c], e * P + 1: [c]}, s, [(a, op, {**wit, "ptr": (e * P + 1, 0)})],
                                 intent_digest(b"T_OWN"))))
    # epoch boundary: a record keyed for e mined in the first block of e+1 is inert for every key
    ch2 = {(e + 1) * P: [c]}
    ok_any = False
    for ii in range(a.L):
        for jj in range(a.Lam):
            r = a.release(ii, jj)
            for ss in range((e + 1) * P + 1, HORIZON):
                if spend_valid(ch2, ss, [(a, op, {"f": r[3], "g": r[4], "j": jj, "ptr": ((e + 1) * P, 0)})],
                               intent_digest(b"T_OWN")):
                    ok_any = True
    res.append(check("record keyed for e but mined in e+1: no key of any epoch or level opens it", not ok_any))
    # ladder: level 1 needs a release at level 1; from level 0 nobody reaches it
    kf, kg = derive(a, [rel])
    res.append(check("release at level 0 does not give level 1", (a.Lam * i + 2) not in kg))
    rel1 = a.release(i, 1)
    res.append(check("owner's level-1 release spends at level 1",
                     spend_valid({e * P: [c]}, s, [(a, op, {"f": rel1[3], "g": rel1[4], "j": 1, "ptr": (e * P, 0)})],
                                 intent_digest(b"T_OWN"))))
    res.append(check("from level 1 anyone can build level 0 (lower fee only)",
                     spend_valid({e * P: [c]}, s, [(a, op, {"f": rel1[3],
                                 "g": step(b"SE2/g", rel1[4], a.salt, a.Lam * i + 2), "j": 0,
                                 "ptr": (e * P, 0)})], intent_digest(b"T_OWN"))))
    return res


def s7_pointer():
    h_r, delta = 1000, 30
    rel_ok = [s for s in range(990, 1300) if s - delta == h_r]
    P, M = 144, 20
    e = h_r // P
    abs_ok = [s for s in range(990, 1300) if s // P == e + 1 and s - (e + 1) * P >= M and s - h_r <= 288]
    return len(rel_ok), len(abs_ok)


def s8_liveness():
    """Owner releases at tip t; the spend is held back C blocks (censorship), then included if still
    valid. Withholding = never broadcast. Confirms iff t + C + 1 is inside the window."""
    P, M = 6, 3
    a = Addr(b"S8", P, M, 1, L=8, e0=1, two=True)
    op = b"coinA".ljust(36, b"\0")
    e = 3
    c = record([(a.kappa(e - a.e0), a.salt, e, op)], intent_digest(b"T_OWN"))
    ch = {e * P: [c]}
    r = a.release(e - a.e0, 0)
    wit = {"f": r[3], "g": r[4], "j": 0, "ptr": (e * P, 0)}
    mism = 0
    rows = 0
    for t in range((e + 1) * P + M - 1, (e + 2) * P - 1):
        for C in range(0, 10):
            s = t + 1 + C
            ok = spend_valid(ch, s, [(a, op, wit)], intent_digest(b"T_OWN"))
            pred = s <= (e + 2) * P - 1
            rows += 1
            mism += ok != pred
    # after a dead attempt, a fresh epoch works and the old release gives nothing for it
    e2 = 5
    c2 = record([(a.kappa(e2 - a.e0), a.salt, e2, op)], intent_digest(b"T_NEW"))
    ch2 = {e * P: [c], e2 * P: [c2]}
    kf, kg = derive(a, [r])
    later = [x for x in computable(a, kf, kg) if x[0] > e - a.e0]
    r2 = a.release(e2 - a.e0, 0)
    ok2 = spend_valid(ch2, (e2 + 1) * P + M, [(a, op, {"f": r2[3], "g": r2[4], "j": 0, "ptr": (e2 * P, 0)})],
                      intent_digest(b"T_NEW"))
    return rows, mism, (P - M), later == [], ok2


def s9_groups():
    """V7 groups. (a) Same P = 4, mixed tiers M = 1 and M = 2: the owner's group spend is valid exactly
    from (e + 1)P + max M to (e + 2)P - 1, and theft of either coin is possible iff the fork reaches the
    released epoch. (b) A group whose members have different P (3 and 4) is rejected by V7."""
    X = Addr(b"S9-X", 4, 1, 1, L=12, e0=1, two=True)
    Y = Addr(b"S9-Y", 4, 2, 1, L=12, e0=1, two=True)
    opX, opY = b"coinX".ljust(36, b"\0"), b"coinY".ljust(36, b"\0")
    P = 4
    cases = mism = 0
    for h_r in range(8, 24):
        e = h_r // P
        iX, iY = e - X.e0, e - Y.e0
        c = record([(X.kappa(iX), X.salt, e, opX), (Y.kappa(iY), Y.salt, e, opY)], intent_digest(b"T_GRP"))
        hon = {h_r: [c]}
        rx, ry = X.release(iX, 0), Y.release(iY, 0)
        for s in range(h_r + 1, (e + 3) * P):
            ok = spend_valid(hon, s, [(X, opX, {"f": rx[3], "g": rx[4], "j": 0, "ptr": (h_r, 0)}),
                                      (Y, opY, {"f": ry[3], "g": ry[4], "j": 0, "ptr": (h_r, 0)})],
                             intent_digest(b"T_GRP"))
            cases += 1
            mism += ok != ((e + 1) * P + 2 <= s <= (e + 2) * P - 1)
        t = (e + 1) * P + 2 - 1                  # release tip: W2 for the larger tier
        recs = [(h_r, 0, -1, b"T_GRP")]
        for R in range(0, t - h_r + 3):
            F = t + 1 - R
            gx = bool(search_theft(X, opX, hon, F, [rx], recs, set()))
            gy = bool(search_theft(Y, opY, hon, F, [ry], recs, set()))
            cases += 1
            mism += (gx != (F <= (e + 1) * P - 1)) + (gy != (F <= (e + 1) * P - 1))
    # (b) mixed P
    Z = Addr(b"S9-Z", 3, 1, 1, L=12, e0=1, two=True)
    opZ = b"coinZ".ljust(36, b"\0")
    h_r = 11
    eZ, eY = h_r // 3, h_r // 4
    c = record([(Z.kappa(eZ - Z.e0), Z.salt, eZ, opZ), (Y.kappa(eY - Y.e0), Y.salt, eY, opY)],
               intent_digest(b"T_MIX"))
    rz, ry = Z.release(eZ - Z.e0, 0), Y.release(eY - Y.e0, 0)
    mixed_ok = any(spend_valid({h_r: [c]}, s, [(Z, opZ, {"f": rz[3], "g": rz[4], "j": 0, "ptr": (h_r, 0)}),
                                               (Y, opY, {"f": ry[3], "g": ry[4], "j": 0, "ptr": (h_r, 0)})],
                               intent_digest(b"T_MIX")) for s in range(h_r + 1, HORIZON))
    return cases, mism, mixed_ok


def s10_late_release():
    """Revision 3 (review item 3): with the real validator, P = 6, M = 3, a release at the latest tip W2 allows,
    t = (e + 2)P - 2, leaves one valid height. An adversary that omits the spend there makes it expire, although
    C = 3 <= P - M; at the earliest tip, (e + 1)P + M - 1, the C = 3 heights after the release are all valid."""
    P, M, C = 6, 3, 3
    a = Addr(b"S10", P, M, 1, L=8, e0=1, two=True)
    op = b"coinL".ljust(36, b"\0")
    e = 3
    c = record([(a.kappa(e - a.e0), a.salt, e, op)], intent_digest(b"T_OWN"))
    ch = {e * P: [c]}
    r = a.release(e - a.e0, 0)
    wit = {"f": r[3], "g": r[4], "j": 0, "ptr": (e * P, 0)}
    valid = lambda s: spend_valid(ch, s, [(a, op, wit)], intent_digest(b"T_OWN"))
    late = (e + 2) * P - 2
    early = (e + 1) * P + M - 1
    late_heights = [s for s in range(late + 1, late + C + 1) if valid(s)]
    early_ok = all(valid(s) for s in range(early + 1, early + C + 1))
    expired = not any(valid(s) for s in range(late + 2, late + 40))
    return late_heights, late, early_ok, expired


def tx_valid(chain, s, inputs, I, locktime=0):
    """The whole transaction at height s: the hash-path rules of spend_valid and a height nLockTime
    (Bitcoin: final in a block at height s iff locktime < s). Revision 5, S11."""
    return locktime < s and spend_valid(chain, s, inputs, I)


def s11_locktime():
    """Revision 5 (round-7 review item 6). P = 6, M = 3, C = 3: the owner's tx* carries a height nLockTime
    equal to (e + 2)P - 1, the last height of its window. Its record is in the chain (L1, L3, L4 hold), the
    release is at the earliest tip, and no input is consumed by anyone (L5b holds). Its hash-path rules hold at
    every height of the window, yet the transaction is valid at none: nothing confirms. Revision 4's
    'without L5' conclusion (tx* confirms, or an input is consumed) is false; revision 5's L5a excludes it.
    Control: nLockTime 0 confirms at every one of the C heights after the release."""
    P, M, C = 6, 3, 3
    a = Addr(b"S11", P, M, 1, L=8, e0=1, two=True)
    op = b"coinT".ljust(36, b"\0")
    e = 3
    I = intent_digest(b"T_LOCK")
    c = record([(a.kappa(e - a.e0), a.salt, e, op)], I)
    ch = {e * P: [c]}
    r = a.release(e - a.e0, 0)
    inp = [(a, op, {"f": r[3], "g": r[4], "j": 0, "ptr": (e * P, 0)})]
    t_rel = (e + 1) * P + M - 1
    window = range((e + 1) * P + M, (e + 2) * P)
    hash_ok = all(spend_valid(ch, s, inp, I) for s in window)
    lock = (e + 2) * P - 1
    never = not any(tx_valid(ch, s, inp, I, lock) for s in range(t_rel + 1, HORIZON))
    control = all(tx_valid(ch, s, inp, I, 0) for s in range(t_rel + 1, t_rel + C + 1))
    return hash_ok, never, control, lock


def s12_stale_tip():
    """Revision 5 (round-7 review item 7). P = 6, M = 3, C = 3, record in epoch e = 0 (e0 = 0). The signer's
    checked view has tip 8, the earliest W2 tip, and 8 + C = 11 <= (e + 2)P - 1 = 11: revision 4's L3 holds.
    The view is a prefix of the final chain (no Fork), but the final chain is already at height 20 when the
    spend is broadcast. With the real validator the spend is valid at no height above 20: it expires. The
    deadline must be on the inclusion chain: max(h_b, (e + 1)P + M - 1) + C <= (e + 2)P - 1."""
    P, M, C = 6, 3, 3
    a = Addr(b"S12", P, M, 1, L=8, e0=0, two=True)
    op = b"coinU".ljust(36, b"\0")
    e = 0
    I = intent_digest(b"T_STALE")
    c = record([(a.kappa(e - a.e0), a.salt, e, op)], I)
    ch = {2: [c]}
    r = a.release(e - a.e0, 0)
    inp = [(a, op, {"f": r[3], "g": r[4], "j": 0, "ptr": (2, 0)})]
    t_rel, h_b = 8, 20
    rev4_l3 = t_rel >= (e + 1) * P + M - 1 and t_rel + C <= (e + 2) * P - 1
    after_hb = [s for s in range(h_b + 1, HORIZON) if spend_valid(ch, s, inp, I)]
    at_view = [s for s in range(t_rel + 1, t_rel + C + 1) if spend_valid(ch, s, inp, I)]
    rev5_l3 = max(h_b, (e + 1) * P + M - 1) + C <= (e + 2) * P - 1
    return rev4_l3, after_hb, at_view, rev5_l3


def tx_valid_funded(chain, s, inputs, I, funded_at):
    """The whole transaction at height s, with its input's funding transaction in the final chain at height
    funded_at (None: not in the final chain). An input exists at s only if it was created below s. Revision 7, S13."""
    return funded_at is not None and funded_at < s and spend_valid(chain, s, inputs, I)


def s13_shallow_fork():
    """Revision 7 (round-8 item 7, the reviewer's counterexample). P = 6, M = 3, C = 3, record of epoch e = 3 at
    height 18. The transaction creating the owner coin op is seen at height 24 (epoch e + 1) in the signer's and the
    broadcaster's chain; the signer releases at the earliest tip 26. The final chain forks from height 24, above
    (e + 1)P - 1 = 23, so it agrees with the signer's view at every height of epoch e and below (no Fork_alpha), and
    the funding transaction is not re-mined. Nobody consumes op (L5b), the hash-path rules hold at every height of the
    window, the spend has nLockTime 0 and a competitive fee (revision 6's L5a); yet it is valid at no height, because
    its input does not exist in the final chain. Control: funding at height 17 (below the record and the fork point)."""
    P, M, C = 6, 3, 3
    a = Addr(b"S13", P, M, 1, L=8, e0=1, two=True)
    op = b"coinF".ljust(36, b"\0")
    e = 3
    I = intent_digest(b"T_FUND")
    c = record([(a.kappa(e - a.e0), a.salt, e, op)], I)
    ch = {e * P: [c]}                                # the record, in both the view and the final chain
    r = a.release(e - a.e0, 0)
    inp = [(a, op, {"f": r[3], "g": r[4], "j": 0, "ptr": (e * P, 0)})]
    t_rel = (e + 1) * P + M - 1
    fork_point = (e + 1) * P                         # first height where the final chain differs from the view
    no_fork_alpha = fork_point > (e + 1) * P - 1
    window = range((e + 1) * P + M, (e + 2) * P)
    hash_ok = all(spend_valid(ch, s, inp, I) for s in window)
    seen_in_view = 24                                # funding in the signer's view, removed by the shallow fork
    in_view_ok = all(tx_valid_funded(ch, s, inp, I, seen_in_view) for s in range(t_rel + 1, t_rel + C + 1))
    never = not any(tx_valid_funded(ch, s, inp, I, None) for s in range(t_rel + 1, HORIZON))
    control = all(tx_valid_funded(ch, s, inp, I, 17) for s in range(t_rel + 1, t_rel + C + 1))
    return no_fork_alpha, hash_ok, in_view_ok, never, control


def main():
    allok = []
    for nv in (32, 40):
        PROFILE["nv"] = nv
        tag = f"n_v = {nv}"
        print(f"S1. One release, abandoned owner records before and after, every fork depth ({tag})")
        for two in (True, False):
            n, t, m = s1_single_release(two)
            allok.append(check(f"{'two-chain' if two else 'single-chain variant'}, {tag}: {n:,} cases, {t:,} thefts, "
                               f"{m} mismatches with 'theft iff F <= (e+1)P - 1'", m == 0 and t > 0))
        print(f"S2. Two releases at one address (withheld first attempt, re-registration), abandoned record between ({tag})")
        for two in (True, False):
            n, t, m = s2_two_releases(two)
            allok.append(check(f"{'two-chain' if two else 'single-chain variant'}, {tag}: {n:,} cases, {t:,} thefts, "
                               f"{m} mismatches with 'theft iff F <= (e2+1)P - 1'", m == 0 and t > 0))
    PROFILE["nv"] = 32
    print("S3. Necessity of the one-epoch window (D = 1): D = 2, no reorg at all (R = 0)")
    o = s3_d2_necessity()
    allok.append(check("single chain, D = 2: a later release revives an abandoned record (theft, R = 0)",
                       o[(False, False)]))
    allok.append(check("two chains, D = 2, one release: the abandoned record stays dead", not o[(True, False)]))
    allok.append(check("two chains, D = 2, an earlier and a later release: revived (so D = 1 is needed)",
                       o[(True, True)]))
    print("S4. Necessity of sealing: release while the record's epoch is open")
    o = s4_no_sealing()
    allok.append(check("withholding host steals with R = 0 (two-chain and single-chain)", o[True] and o[False]))
    print("S5. Address reuse, coins of different value sharing an epoch key")
    o = s5_reuse_tiers()
    allok.append(check(f"per-coin wait (A: 1, B: 3): B stolen with a fork of depth {o['per-coin'][0]} "
                       f"(below B's own M + 1 = {o['per-coin'][1] + 1})",
                       o["per-coin"][0] is not None and o["per-coin"][0] < o["per-coin"][1] + 1))
    allok.append(check(f"address tier M_T = 3: B needs depth {o['tier'][0]} = M_T + 1",
                       o["tier"][0] == o["tier"][1] + 1))
    print("S6. Copies, epoch boundary, ladder")
    allok += s6_copies_boundary_ladder()
    print("S7. Pointer")
    nrel, nabs = s7_pointer()
    allok.append(check(f"relative pointer (E2-P): valid at {nrel} height; absolute pointer: {nabs} heights "
                       f"(the whole window, P = 144, M = 20)", nrel == 1 and nabs == 144 - 20))
    print("S8. Liveness under censorship and withholding")
    rows, m, W, nolater, ok2 = s8_liveness()
    allok.append(check(f"{rows} (release tip t, extra delay C) pairs: confirms iff t + 1 + C <= (e+2)P - 1; "
                       f"{m} mismatches; at the earliest release: extra delay <= P - M - 1 = {W - 1}", m == 0))
    allok.append(check("a withheld release gives no key for any later epoch", nolater))
    allok.append(check("re-registration in a later epoch spends", ok2))
    print("S9. Groups (V7): same P with mixed tiers; mixed P rejected")
    n, m, mixed_ok = s9_groups()
    allok.append(check(f"{n} cases: the group spend is valid exactly from (e+1)P + max M_T to (e+2)P - 1, and theft "
                       f"of each coin is possible iff the fork reaches the released epoch; {m} mismatches",
                       m == 0 and n > 0))
    allok.append(check("a group with members of different P (3 and 4) is rejected at every height", not mixed_ok))
    print("S10. Late release (revision 3, negative test for revision 2's Theorem 2)")
    hs, late, early_ok, expired = s10_late_release()
    allok.append(check(f"release at the latest W2 tip {late}: valid only at heights {hs}; omitted there, the spend "
                       f"never becomes valid again (expired): revision 2's Theorem 2 fails with C = 3 <= P - M",
                       hs == [late + 1] and expired))
    allok.append(check("release at the earliest tip: valid at every one of the C = 3 following heights (L2 applies)",
                       early_ok))
    print("S11. nLockTime beyond the window (revision 5, negative test for revision 4's Theorem 2 without L5)")
    hash_ok, never, control, lock = s11_locktime()
    allok.append(check(f"nLockTime {lock}: hash-path rules hold at every height of the window, no input is consumed, "
                       f"and the transaction is valid at no height: revision 4's conclusion without L5 fails",
                       hash_ok and never))
    allok.append(check("control, nLockTime 0: valid at every one of the C = 3 heights after the earliest release",
                       control))
    print("S12. Stale signer tip (revision 5, negative test for revision 4's L3 on the signer's tip)")
    rev4_l3, after_hb, at_view, rev5_l3 = s12_stale_tip()
    allok.append(check(f"signer tip 8 meets revision 4's L3 ({rev4_l3}); the final chain is at 20 when the spend is "
                       f"broadcast; valid heights above 20: {after_hb}; revision 5's L3 holds: {rev5_l3}",
                       rev4_l3 and after_hb == [] and not rev5_l3))
    allok.append(check(f"control: broadcast while the inclusion chain is at 8, valid at heights {at_view}",
                       at_view == [9, 10, 11]))
    print("S13. Shallow fork removes the funding transaction (revision 7, negative test for revision 6's L5a)")
    no_fork_alpha, hash_ok, in_view_ok, never, control = s13_shallow_fork()
    allok.append(check(f"fork from height 24 > (e+1)P - 1 = 23 (no Fork_alpha: {no_fork_alpha}); hash-path rules hold in "
                       f"the window ({hash_ok}); in the signer's view the spend is valid ({in_view_ok}); in the final "
                       f"chain, without the funding transaction, it is valid at no height ({never}): revision 6's L5a "
                       f"holds and the spend cannot confirm", no_fork_alpha and hash_ok and in_view_ok and never))
    allok.append(check("control: funding at height 17, below the fork, valid at every one of the C = 3 heights after "
                       "the earliest release (revision 7's L5a (i) holds)", control))
    print(f"\n{sum(allok)} of {len(allok)} checks pass")
    print("ALL CHECKS PASS" if all(allok) else "SOME CHECKS FAIL")


if __name__ == "__main__":
    main()
