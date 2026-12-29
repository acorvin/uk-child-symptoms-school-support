"""Three checks on the study. Run: python3 -I verify/verify.py"""
import csv
import re
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent.parent
failures = []


def check(label, ok):
    print(("ok    " if ok else "FAIL  ") + label)
    if not ok:
        failures.append(label)


def rows(name):
    with open(ROOT / "data" / name) as f:
        return list(csv.DictReader(f))


print("Pass 1: figures against their sources")
# The table's own sample sizes must add up, which confirms the columns were read correctly.
book = {}
exec(compile((ROOT / "scripts/read_ods.py").read_text(), "read_ods", "exec"), book)
table = [r for r in book["sheets"](ROOT / "data/raw/frs/ch4_disability.ods")["4_1"] if str(r[0])[:2] == "20"]
check("FRS sample sizes by age add to the all-people sample in all 11 years",
      len(table) == 11 and all(r[4] + r[6] + r[8] == r[2] for r in table))
saved = rows("frs_children_disabled.csv")
check("FRS headline values on the publication page: 7% in 2014/15, 12% in 2023/24 and 2024/25",
      [saved[i]["percent"] for i in (0, -2, -1)] == ["7", "12", "12"])
# DfE: other statements on the same page must follow from the transcribed series.
school = {r["year"]: (float(r["ehc_plan_percent"]), float(r["sen_support_percent"])) for r in rows("dfe_sen_england.csv")}
(e0, s0), (e1, s1) = school["2015/16"], school["2025/26"]
check("plans as a share of SEN students, 19.3% in 2016", abs(100 * e0 / (e0 + s0) - 19.3) < 0.35)
check("plans as a share of SEN students, 29.0% in 2026", abs(100 * e1 / (e1 + s1) - 29.0) < 0.35)
check("SEN support count up 33.0% with students up 4.2%", abs(s1 / s0 - 1.330 / 1.042) < 0.01)
check("plans more than doubled", e1 / e0 > 2)

print("\nPass 2: independent recalculation")
sym = {(r["measure"], int(r["year"])): (float(r["percent"]), float(r["low"] or "nan"), float(r["high"] or "nan")) for r in rows("symptoms_published.csv")}
measures = ["Emotional problems", "Hyperactivity", "Conduct problems"]
either0, either1 = e0 + s0, e1 + s1


def row_of(rec, start, end, low, high):
    if rec >= 1.25 * high / start:
        return "recognition"
    if low / start >= 1.25 * rec:
        return "symptoms"
    if 0.8 * rec <= end / start <= 1.25 * rec:
        return "similar"
    return "unresolved"


def verdict(school_end, starts=None, ends=None):
    rec = sum(school[school_end]) / either0
    found = set()
    for m in measures:
        start = (starts or {}).get(m, sym[m, 2015][0])
        end = (ends or {}).get(m, sym[m, 2024][0])
        found.add(row_of(rec, start, end, sym[m, 2024][1], sym[m, 2024][2]))
    return found


for year in ["2023/24", "2024/25", "2025/26"]:
    check(f"no single verdict with schools ending {year}: {sorted(verdict(year))}", len(verdict(year)) > 1)
rise = {m: sym[m, 2024][0] / sym[m, 2015][0] for m in measures}
check("emotional and hyperactivity at least match plan or support",
      min(rise["Emotional problems"], rise["Hyperactivity"]) >= either1 / either0)
check("conduct rose less than plan or support", rise["Conduct problems"] < either1 / either0)
check("plans alone rose more than any symptom measure", e1 / e0 > max(rise.values()))

print("\nPass 3: wording and alternatives")
# The article's abstract prints values 0.1 away from its results section.
abstract_ends = {"Emotional problems": 27.1, "Hyperactivity": 27.4, "Conduct problems": 11.4}
check("abstract end values give the same outcome", len(verdict("2025/26", ends=abstract_ends)) > 1)
# The curves read from the supplement must reproduce the values printed in the article.
curve = {(r["measure"], int(r["year"])): float(r["percent"]) for r in rows("symptoms_fitted_from_supplement.csv")}
printed = [k for k, v in sym.items() if k[1] != 2015]
check(f"supplement curves match all {len(printed)} printed values within 0.15 points",
      all(abs(curve[k] - sym[k][0]) <= 0.15 for k in printed))
check("2015 start values equal the supplement curves",
      all(abs(curve[m, 2015] - sym[m, 2015][0]) < 0.05 for m in measures))
import itertools
single = set()
for d in itertools.product((-0.3, 0, 0.3), repeat=3):
    found = verdict("2025/26", starts={m: sym[m, 2015][0] + x for m, x in zip(measures, d)})
    if len(found) == 1:
        single |= found
check(f"shifted starts never give recognition faster: {sorted(single)}", single == {"similar"})
nb = nbformat.read(ROOT / "notebooks/01_pace_comparison.ipynb", 4)
text = " ".join(c.source for c in nb.cells if c.cell_type == "markdown") + (ROOT / "README.md").read_text()
check("no em dashes in reader text", "—" not in text)
check("no contractions in reader text", not re.search(r"\b\w+(n't|'re|'ve|'ll)\b|\b(it|that|there)'s\b", text, re.I))
check("no causal wording", not re.search(r"\b(because of|caused by|driven by|led to|due to)\b", text, re.I))
check("notebook ran without errors",
      not any(o.output_type == "error" for c in nb.cells if c.cell_type == "code" for o in c.outputs))
print(f"\n{len(failures)} failures")
