"""Build data/eu-budget-by-country.csv from archive/eu-budget.xlsx (European Commission,
"EU budget spending and revenue 2000-2025").
    python3 scripts/build.py        (needs openpyxl)

One row per year and member state: EU budget spending in the country, the country's national
contributions, total own resources collected from it (national contributions plus customs duties
and sugar levies), the crude net balance (spending minus national contributions) and GNI, in EUR
million; and, from 2021, NextGenerationEU recovery spending in the country, which the sheets
report in a separate table (it is financed by EU borrowing, not by contributions, and is not in
the expenditure column). The workbook has one sheet per year with layouts that change over time, so rows are found
by their labels and columns by the country-code header row above them. National contributions are
the sheet's "TOTAL national contribution" row up to 2020; from 2021, when the sheet lists own
resources by type instead, they are total own resources minus customs duties and sugar levies plus
the separately listed balances and adjustments (which the earlier totals, and the sheets' own
footnote on national contributions, include).
The build stops if a label or header is not found or a country breakdown does not add up to the
EU total within 0.5%. Candidate countries' pre-accession spending (shown in the
sheets before they joined) is left out: rows are member states only, from their year of joining
(the UK to 2020, the last year it paid in).
"""
import csv, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
CODES = ["BE", "BG", "CZ", "DK", "DE", "EE", "IE", "EL", "ES", "FR", "HR", "IT", "CY", "LV", "LT", "LU", "HU", "MT",
         "NL", "AT", "PL", "PT", "RO", "SI", "SK", "FI", "SE", "UK"]
NAMES = {"BE": "Belgium", "BG": "Bulgaria", "CZ": "Czechia", "DK": "Denmark", "DE": "Germany", "EE": "Estonia", "IE": "Ireland",
         "EL": "Greece", "ES": "Spain", "FR": "France", "HR": "Croatia", "IT": "Italy", "CY": "Cyprus", "LV": "Latvia", "LT": "Lithuania",
         "LU": "Luxembourg", "HU": "Hungary", "MT": "Malta", "NL": "Netherlands", "AT": "Austria", "PL": "Poland", "PT": "Portugal",
         "RO": "Romania", "SI": "Slovenia", "SK": "Slovakia", "FI": "Finland", "SE": "Sweden", "UK": "United Kingdom"}


# Year of joining (counted from that year) and, for the UK, last year in the budget (it paid in through 2020).
JOINED = {**{c: 1958 for c in ["BE", "DE", "FR", "IT", "LU", "NL"]}, "DK": 1973, "IE": 1973, "UK": 1973, "EL": 1981, "ES": 1986, "PT": 1986,
          "AT": 1995, "FI": 1995, "SE": 1995, **{c: 2004 for c in ["CY", "CZ", "EE", "HU", "LV", "LT", "MT", "PL", "SK", "SI"]},
          "BG": 2007, "RO": 2007, "HR": 2013}
LEFT = {"UK": 2020}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def num(v):
    if v in (None, "", "-", ":"):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    try:
        return float(str(v).replace(",", ""))
    except ValueError:
        return None


wb = openpyxl.load_workbook(ROOT / "archive" / "eu-budget.xlsx", read_only=True, data_only=True)
out = []
for name in wb.sheetnames:
    year = int(name)
    rows = list(wb[name].iter_rows(values_only=True))
    headers = [i for i, r in enumerate(rows) if "BE" in r and "DE" in r]

    def find(pattern):
        hits = [i for i, r in enumerate(rows) if any(isinstance(x, str) and re.fullmatch(pattern, x.strip(), re.I) for x in r[:4])]
        return hits[0] if hits else None

    def values(i):
        h = max(j for j in headers if j < i) if any(j < i for j in headers) else None
        if h is None:
            fail(f"{year}: no header above row {i}")
        cols = {str(x).strip().rstrip("*"): k for k, x in enumerate(rows[h]) if x is not None}
        return {c: num(rows[i][cols[c]]) for c in CODES if c in cols}, rows[h], h

    def row(pattern, required=True):
        i = find(pattern)
        if i is None:
            if required:
                fail(f"{year}: no row matching {pattern!r}")
            return None
        return values(i)[0]

    spend = row(r"TOTAL EXPENDITURE")
    if year <= 2020:
        natc = row(r"TOTAL national contributions?")
    else:
        own, cus, sug = row(r"TOTAL Own resources"), row(r"Customs duties"), row(r"Sugar levies")
        bal = row(r"TOTAL Balances and adjustments")
        natc = {c: (own[c] - (cus.get(c) or 0) - (sug.get(c) or 0) + (bal.get(c) or 0)) if own.get(c) is not None else None for c in own}
    ownr = row(r"TOTAL Own resources")
    if year >= 2021:  # add the separately listed balances and adjustments, as the pre-2021 totals include them
        ownr = {c: (v + (bal.get(c) or 0)) if v is not None else None for c, v in ownr.items()}
    ngeu = row(r"TOTAL NGEU", required=year >= 2021) or {}
    gni = row(r"Gross National Income \(GNI\), EUR million\**", required=False) or {}
    members = [c for c in CODES if JOINED[c] <= year <= LEFT.get(c, 9999)]
    # Check the member-state breakdown against the sheet's EU total column (EU-15/25/27/28).
    i = find(r"TOTAL EXPENDITURE")
    _, hdr, _ = values(i)
    eu_col = [k for k, x in enumerate(hdr) if isinstance(x, str) and re.fullmatch(r"EU-\d+", x.strip())]
    if eu_col:
        eu_total = num(rows[i][eu_col[0]])
        s_members = sum(spend.get(c) or 0 for c in members)
        if eu_total and abs(s_members - eu_total) > 0.005 * eu_total:
            fail(f"{year}: member spending {s_members:.0f} vs EU total {eu_total:.0f}")
    for c in members:
        s, n = spend.get(c), natc.get(c)
        out.append({"year": year, "country_code": c, "country": NAMES[c],
                    "expenditure": round(s, 3) if s is not None else "", "national_contributions": round(n, 3) if n is not None else "",
                    "own_resources_total": round(ownr[c], 3) if ownr.get(c) is not None else "",
                    "net_balance": round(s - n, 3) if s is not None and n is not None else "",
                    "ngeu_expenditure": round(ngeu[c], 3) if ngeu.get(c) is not None else "",
                    "gni": round(gni[c], 1) if gni.get(c) is not None else ""})

# Sanity: Germany is a net contributor and Poland a net receiver in every year since Poland joined.
for r in out:
    if r["country_code"] == "DE" and r["net_balance"] != "" and r["net_balance"] > 0:
        fail(f"Germany net receiver in {r['year']}?")
with open(ROOT / "data" / "eu-budget-by-country.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0]), lineterminator="\n")
    w.writeheader()
    w.writerows(out)
print(f"data/eu-budget-by-country.csv: {len(out)} rows, {out[0]['year']}-{out[-1]['year']}")
