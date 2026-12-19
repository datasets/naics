"""Build the 2022 NAICS code list from the US Census Bureau workbooks.

archive/2022_NAICS_Structure.xlsx      https://www.census.gov/naics/2022NAICS/2022_NAICS_Structure.xlsx
    every code and title; a trailing "T" on a title marks a code shared by the US, Canada and Mexico
archive/2022_NAICS_Descriptions.xlsx   https://www.census.gov/naics/2022NAICS/2022_NAICS_Descriptions.xlsx
archive/2-6_digit_2022_Codes.xlsx      https://www.census.gov/naics/2022NAICS/2-6%20digit_2022_Codes.xlsx
    (used only to check the code list)

Writes data/naics-2022.csv (one row per code) and data/sectors.csv (industries per sector).
Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import re
from collections import Counter
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
LEVELS = {2: "Sector", 3: "Subsector", 4: "Industry group", 5: "NAICS industry", 6: "National industry"}


def rows(name, skip):
    wb = openpyxl.load_workbook(ROOT / "archive" / name, read_only=True)
    return [r for r in list(wb.active.iter_rows(values_only=True))[skip:] if r[1] is not None]


def main():
    struct = rows("2022_NAICS_Structure.xlsx", 3)
    desc = {str(r[0]).strip(): (r[2] or "").strip() for r in rows("2022_NAICS_Descriptions.xlsx", 1)}
    # The workbook has the literal text "NULL" for four-digit groups with a single five-digit child
    desc = {k: "" if v == "NULL" else v for k, v in desc.items()}
    check = {str(r[1]).strip() for r in rows("2-6_digit_2022_Codes.xlsx", 2) if r[0] is not None}
    sectors = {}
    out = []
    for r in struct:
        code = str(r[1]).strip()
        title = re.sub(r"\s+", " ", str(r[2])).strip()
        trilateral = title.endswith("T") and not title.endswith(" T")
        if trilateral:
            title = title[:-1].rstrip()
        digits = len(code.split("-")[0])
        if digits == 2:
            a, b = (code.split("-") + [code])[:2]
            for s in range(int(a), int(b) + 1):
                sectors[str(s)] = code
            parent = ""
        elif digits == 3:
            parent = sectors[code[:2]]
        else:
            parent = code[:-1]
        sector = code if digits == 2 else sectors[code[:2]]
        d = desc.get(code, "")
        assert d or digits == 4, f"no description for {code}"
        out.append([code, title, digits if "-" not in code else 2, LEVELS[digits], parent, sector, "yes" if trilateral else "no", d])
    codes = [r[0] for r in out]
    assert len(codes) == len(set(codes)) == 2125, len(codes)
    assert set(codes) == check, set(codes) ^ check
    assert set(codes) == set(desc), set(codes) ^ set(desc)
    for r in out:
        assert r[4] == "" or r[4] in set(codes), ("missing parent", r[:5])
    with open(ROOT / "data" / "naics-2022.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "title", "digits", "level", "parent_code", "sector_code", "trilateral", "description"])
        w.writerows(out)
    six = Counter(r[5] for r in out if r[2] == 6)
    with open(ROOT / "data" / "sectors.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["sector_code", "sector", "subsectors", "national_industries"])
        for r in out:
            if r[2] == 2:
                w.writerow([r[0], r[1], sum(1 for x in out if x[2] == 3 and x[5] == r[0]), six[r[0]]])
    print(f"{len(out)} codes: " + ", ".join(f"{v} {LEVELS[k].lower()}" for k, v in sorted(Counter(r[2] for r in out).items())))


if __name__ == "__main__":
    main()
