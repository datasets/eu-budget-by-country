# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, collections
r=list(csv.DictReader(open('data/eu-budget-by-country.csv')))
by=collections.defaultdict(list)
for x in r: by[x['year']].append((float(x['net_balance']), x['country']))
print('top payer each year', {y: min(v)[1] for y, v in by.items()})
print('top receiver excl BE/LU', {y: max(c for c in v if c[1] not in ('Belgium','Luxembourg'))[1] for y, v in by.items()})
y25=sorted(by['2025']); print(y25[:4], max(v[0] for v in by['2021'] if v[1]=='Germany'))
print(sorted((float(x['ngeu_expenditure']), x['country']) for x in r if x['year']=='2025')[-3:], sum(float(x['ngeu_expenditure']) for x in r if x['year']=='2025'))
PY
```

Expected: Germany the largest net contributor in every year 2000-2025; 2025 -16,770 (France -6,570, Italy -4,138, Netherlands -3,643); Germany 2021 -21,324 (minimum). (After the fact check: 2021+ national contributions include balances and adjustments.) Poland top receiver (excluding BE/LU) 2009-2023 and 2025 (16 of 17 years 2009-2025; Greece in 2024); Spain 2000-2005, Greece 2006-2008. Poland above 12,000 in 2012-2014 and 2018-2022; 2025 6,214. NGEU 2025 total 40,257 (= workbook EU-27 NGEU total); Italy 10,162, Spain 7,471.
