"""Write the child series from the FRS disability tables to tidy CSV files.

Run: python3 -I scripts/extract_frs.py
"""
import csv
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("read_ods", ROOT / "scripts/read_ods.py")
read_ods = importlib.util.module_from_spec(spec)
spec.loader.exec_module(read_ods)

book = read_ods.sheets(ROOT / "data/raw/frs/ch4_disability.ods")


def write(name, header, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(header)
        out.writerows(rows)


# Table 4.1: column 7 is the percentage of children, column 8 their sample size.
years = [r for r in book["4_1"] if str(r[0])[:2] == "20"]
write("frs_children_disabled.csv", ["year", "percent", "sample"],
      [(r[0][:7], int(r[7]), int(r[8])) for r in years])

# Table 4.6: column 2 is the percentage of disabled children with each impairment.
table = book["4_6"]
start = next(i for i, r in enumerate(table) if str(r[0]).startswith("Impairment type"))
write("frs_child_impairments_2024_25.csv", ["impairment", "percent_of_disabled_children"],
      [(r[0].split(" [")[0], int(r[2])) for r in table[start + 1:]])
