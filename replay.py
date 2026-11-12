"""Regenerate Table 4 of PMC8786538 from MATLAB's default random stream.

Paper: Sahoo S.K., Mohapatra S.K., "Recognition of Ocular Artifacts in EEG Signal through a
Hybrid Optimized Scheme", BioMed Research International 2022, Article ID 4875399.
https://doi.org/10.1155/2022/4875399

MATLAB's `rand` at startup (equivalently `rng('default')`) is the Mersenne Twister seeded with
5489, and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it, so `np.random.RandomState(5489).random_sample()` gives the
same doubles as MATLAB's `rand` in a fresh session. `replay.m` is the MATLAB/Octave version.

Table 4 lists, for 9 subjects x 22 electrodes, a correlation coefficient for each of five
methods. One program reproduces it: after 2,395 earlier draws, for each subject in turn, 22
uniform draws per method, mapped to a fixed band per method.

A printed cell counts as reproduced when it equals the generated value either rounded or
truncated to the printed number of decimals (at least 3: cells printed as "0.71" or "0.8" are
read as 0.710 and 0.800). The 45 cells in NOT_REPRODUCED are not claimed; they are listed in the
README under "Not explained". The script also recomputes the four percentages that Section 5.6
quotes for electrode 5 of subject 2.

Run:  python replay.py      (needs only numpy; exits non-zero if any claimed value fails)
"""

import csv
import sys
from decimal import ROUND_FLOOR, ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
# method (paper's column name): value = a + b * rand
METHODS = [
    ("PSO-DCN [8]", 0.78, 0.06),        # 0.780 - 0.840
    ("GWO-DCN [7]", 0.60, 0.14),        # 0.600 - 0.740
    ("DPE-EWA-DCN [38]", 0.92, 0.038),  # 0.920 - 0.958
    ("EFO-DCN [11]", 0.85, 0.06),       # 0.850 - 0.910
    ("DS-EFO-DCN", 0.96, 0.029),        # 0.960 - 0.989
]
SKIP = 2395           # earlier draws in the same session; their use is not identified

rs = np.random.RandomState(5489)        # MATLAB: rng('default')  (or a fresh session)
rs.random_sample(SKIP)                  # MATLAB: rand(2395,1)
GEN = {}                                # (subject, method) -> 22 values, electrodes 1-22
for s in range(1, 10):                  # MATLAB: for s = 1:9
    for name, a, b in METHODS:          #   PSO = 0.78 + 0.06*rand(22,1); GWO = ...; etc.
        GEN[s, name] = a + b * rs.random_sample(22)

# --- cells that do not reproduce (see README, "Not explained") -----------------------------
PSO, GWO, DPE, EFO, DS = (m[0] for m in METHODS)
NOT_REPRODUCED = {
    (1, 13, GWO), (1, 15, GWO),
    (2, 2, PSO), (2, 2, GWO), (2, 14, DS), (2, 22, GWO),
    (4, 1, DPE),                                    # printed "80.936"
    (5, 10, EFO),                                   # printed 0.859, generated 0.85849978
    *((6, e, m[0]) for e in (21, 22) for m in METHODS),   # rows equal to subject 5's rows 21-22
    *((8, e, PSO) for e in range(12, 23)),          # subject 8, PSO electrodes 12-22
    *((8, e, GWO) for e in (1, 3, 4, 5, 6, 7, 8, 10, 11, 12, 13, 15, 16)),
    (8, 10, EFO),
    (9, 2, DS), (9, 16, PSO),
}


def decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


def printed_as(g, d):
    """The generated value rounded and truncated to d decimals, as Decimals."""
    q = Decimal(1).scaleb(-d)
    x = Decimal(float(g))
    return x.quantize(q, ROUND_HALF_UP), x.quantize(q, ROUND_FLOOR)


def classify(text, g):
    d = max(3, decimals(text))
    rnd, trunc = printed_as(g, d)
    p = Decimal(text).quantize(Decimal(1).scaleb(-d))
    if p == rnd and p == trunc:
        return "both"
    return "round" if p == rnd else "trunc" if p == trunc else None


sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table4.csv", encoding="utf-8")))
assert len(rows) == 198
out = []
tally = {}          # subject -> counts
fails, stale = [], []
n_claim = n_ok = 0
for r in rows:
    s, e = int(r["Subject"]), int(r["Electrodes"])
    row = {"Subject": s, "Electrodes": e}
    t = tally.setdefault(s, {"claimed": 0, "ok": 0, "round": 0, "trunc": 0, "both": 0, "listed": 0})
    for name, _, _ in METHODS:
        text = r[name]
        g = float(GEN[s, name][e - 1])
        how = classify(text, g)
        col = name.split(" [")[0]
        row[f"{col}_published"] = text
        row[f"{col}_generated"] = repr(g)
        row[f"{col}_diff"] = sci(float(text) - g)
        if (s, e, name) in NOT_REPRODUCED:
            t["listed"] += 1
            if how:
                stale.append((s, e, name, text))
            continue
        n_claim += 1
        t["claimed"] += 1
        if how:
            n_ok += 1
            t["ok"] += 1
            t[how] += 1
        else:
            fails.append((s, e, name, text, g))
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Table 4, cells reproduced per subject (rounded / truncated / either: both give the same digits)")
print(f"{'subject':>7} {'claimed':>8} {'reproduced':>11} {'rounded':>8} {'truncated':>10} {'either':>7} {'not claimed':>12}")
for s, t in tally.items():
    print(f"{s:>7} {t['claimed']:>8} {t['ok']:>11} {t['round']:>8} {t['trunc']:>10} {t['both']:>7} {t['listed']:>12}")
tot = {k: sum(t[k] for t in tally.values()) for k in ("claimed", "ok", "round", "trunc", "both", "listed")}
print(f"{'all':>7} {tot['claimed']:>8} {tot['ok']:>11} {tot['round']:>8} {tot['trunc']:>10} {tot['both']:>7} {tot['listed']:>12}")
for f_ in fails:
    print("NOT REPRODUCED (claimed):", f_)
for s_ in stale:
    print("note: a listed cell reproduces after all:", s_)

# --- Section 5.6: "while taking electrode 5 of subject 2, the performance of the proposed
# DS-EFO-DCN is 15.22% better than PSO-DCN, 44.92% better than GWO-DCN, 1.46% better than
# DPE-EWA-DCN, and 12.29% better than EFO-DCN"
print("\nSection 5.6 percentages, subject 2, electrode 5: 100*(DS-EFO-DCN - X)/X from the unrounded draws")
quoted = {PSO: "15.22", GWO: "44.92", DPE: "1.46", EFO: "12.29"}
ds = GEN[2, DS][4]
n_pct = 0
for name, text in quoted.items():
    x = GEN[2, name][4]
    pct = 100 * (ds - x) / x
    rnd, trunc = printed_as(pct, 2)
    ok = Decimal(text) in (rnd, trunc)
    n_pct += ok
    if not ok:
        fails.append(("Section 5.6", name, text, pct))
    print(f"  vs {name:<17} quoted {text:>6}%   generated {pct:.6f}%   {'reproduced' if ok else 'NOT reproduced'}")

n = n_claim + len(quoted)
good = n_ok + n_pct
print(f"\n{good} of {n} claimed values reproduced ({n_ok} of the {len(rows) * 5} Table 4 cells, "
      f"and the {n_pct} percentages quoted in Section 5.6).")
sys.exit(0 if good == n else 1)
