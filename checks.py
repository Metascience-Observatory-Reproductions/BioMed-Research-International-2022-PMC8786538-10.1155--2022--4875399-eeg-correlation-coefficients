"""Consistency checks on Table 4 of PMC8786538 that need no random-number generator.

Run:  python checks.py
"""

import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table4.csv", encoding="utf-8")))
M = ["PSO-DCN [8]", "GWO-DCN [7]", "DPE-EWA-DCN [38]", "EFO-DCN [11]", "DS-EFO-DCN"]
TYPO = "80.936"   # subject 4, electrode 1, DPE-EWA-DCN, as printed in the XML and the PDF

print(f"Table 4: {len(rows)} rows (9 subjects x 22 electrodes), {len(rows) * len(M)} cells\n")

# 1. printed precision
dec = Counter(len(r[m].split(".")[1]) for r in rows for m in M)
print("1. Decimals printed per cell:", dict(sorted(dec.items())))
for r in rows:
    for m in M:
        if len(r[m].split(".")[1]) != 3 or r[m] == TYPO:
            print(f"   subject {r['Subject']}, electrode {r['Electrodes']}, {m}: {r[m]}")

# 2. each method sits in its own band; the bands do not overlap
print("\n2. Range of each column (all 198 rows; the cell printed '80.936' left out):")
vals = {m: [float(r[m]) for r in rows if r[m] != TYPO] for m in M}
for m in M:
    v = vals[m]
    print(f"   {m:<17} min {min(v):.4f}  max {max(v):.4f}  mean {sum(v) / len(v):.4f}  n {len(v)}")
order = sorted(M, key=lambda m: -min(vals[m]))
gaps = all(min(vals[a]) > max(vals[b]) for a, b in zip(order, order[1:]))
print(f"   bands from highest to lowest: {', '.join(order)}; non-overlapping: {gaps}")
same_rank = sum(
    all(float(r[a]) > float(r[b]) for a, b in zip(order, order[1:])) for r in rows if TYPO not in r.values()
)
print(f"   rows ranked in exactly this order: {same_rank} of {len(rows) - 1} (the row with '80.936' left out)")

# 3. duplicated rows
print("\n3. Rows of one subject repeated in another:")
key = {}
for r in rows:
    key.setdefault(tuple(r[m] for m in M), []).append((int(r["Subject"]), int(r["Electrodes"])))
for k, where in key.items():
    if len(where) > 1:
        print(f"   {where}: {', '.join(k)}")

# 4. the percentages quoted in Section 5.6, recomputed from the printed values
print("\n4. Section 5.6, subject 2, electrode 5: 100*(DS-EFO-DCN - X)/X from the printed values")
r = next(r for r in rows if r["Subject"] == "2" and r["Electrodes"] == "5")
ds = float(r["DS-EFO-DCN"])
quoted = dict(zip(M[:4], ["15.22", "44.92", "1.46", "12.29"]))
for m in M[:4]:
    x = float(r[m])
    print(f"   vs {m:<17} printed {r[m]} and {r['DS-EFO-DCN']} give {100 * (ds - x) / x:6.2f}%   quoted {quoted[m]}%")

# 5. the percentages quoted in Section 5.5 (Figure 6), compared with Table 4's printed values
print("\n5. Section 5.5 (Figure 6), subject 5, electrode 5, against Table 4's printed values")
r = next(r for r in rows if r["Subject"] == "5" and r["Electrodes"] == "5")
ds = float(r["DS-EFO-DCN"])
quoted = dict(zip(M[:4], ["16.87", "58", "3.19", "7.77"]))
for m in M[:4]:
    x = float(r[m])
    print(f"   vs {m:<17} Table 4 gives {100 * (ds - x) / x:6.2f}%   Section 5.5 quotes {quoted[m]}%")
