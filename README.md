Germany is the EU budget's biggest net contributor every year, about €17 billion in 2025, and Poland has been the biggest net receiver in most years since 2009. What each EU member state pays into the EU budget and what the EU spends in it, every year since 2000. From the European Commission's annual figures on EU spending and revenue.

This is a frozen snapshot of the 2000-2025 edition, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Germany pays the most, every year.** Its national contributions exceeded EU spending in Germany by €16.8 billion in 2025, more than twice France (€6.6 billion), then Italy (€4.1 billion) and the Netherlands (€3.6 billion). The gap peaked at €21.3 billion in 2021.
- **Poland gets the most back.** Leaving aside Belgium and Luxembourg, Poland was the biggest net receiver in 16 of the 17 years from 2009 to 2025: €6.2 billion in 2025 and over €12 billion a year in 2012-2014 and 2018-2022. Before that, Spain (2000-2005) and Greece (2006-2008) received the most.
- **Recovery money is on top.** From 2021 the EU also spent NextGenerationEU recovery funds, financed by borrowing: €40 billion across member states in 2025, most of it in Italy (€10.2 billion) and Spain (€7.5 billion). They are in a separate column, not in the balance.

## Data

### data/eu-budget-by-country.csv

One row per member state and year, 2000-2025 (656 rows; countries from the year they joined, the UK to 2020), in EUR million:

- `expenditure`: EU budget spending allocated to the country.
- `national_contributions`: what the country pays from its own budget (VAT-, GNI- and, from 2021, plastics-based contributions, with rebates and corrections); customs duties are excluded because they are collected at the border on behalf of the EU.
- `own_resources_total`: all own resources from the country, including customs duties and sugar levies (net of the share member states keep for collection costs).
- `net_balance`: expenditure minus national contributions. Positive means the country gets more than it pays.
- `ngeu_expenditure`: NextGenerationEU recovery spending in the country, from 2021.
- `gni`: gross national income.

The workbook has one sheet per year and its layout changes over time; the build script finds each row by its label. Up to 2020 national contributions are the workbook's "TOTAL national contribution" row; from 2021, when the workbook lists own resources by type, they are total own resources minus customs duties and sugar levies, plus the separately listed balances and adjustments, which the earlier totals include.

## Caveats

- **A crude balance, not the official one.** The Commission's "operating budgetary balance" leaves out administrative spending and adjusts contributions differently, so official figures differ, especially for Belgium and Luxembourg, which look like big receivers here because the EU institutions and their staff are based there.
- **Not the whole story.** The balance leaves out the benefits of the single market and NextGenerationEU funds, and counts spending where it is paid, which is not always where its benefit goes.
- **Accession years**: countries appear in full from the year they joined (2004 and 2013 joiners were members for part of that year).

## Source and licence

Source: European Commission, "EU spending and revenue 2000-2025" data workbook (https://commission.europa.eu/strategy-and-policy/eu-budget/long-term-eu-budget/2021-2027/spending-and-revenue_en), retrieved 19 December 2026. `archive/` holds the workbook as downloaded, the Commission's legal notice and `SHA256SUMS`.

Licence: Creative Commons Attribution 4.0 International (CC BY 4.0). The Commission's legal notice: "Unless otherwise indicated..., content owned by the EU on this website is licensed under the Creative Commons Attribution 4.0 International (CC BY 4.0) licence." Credit: © European Union; source: European Commission, EU spending and revenue 2000-2025. Changes: rows reorganised into one table, net balance calculated, national contributions from 2021 derived from the own-resource rows, pre-accession spending left out.

## Upkeep

Frozen snapshot of the 2000-2025 edition. The Commission adds a year each autumn under a new document link; to update, change the URL in `scripts/fetch.sh`, run it and `python3 scripts/build.py` (needs `openpyxl`), and update the figures quoted here.
