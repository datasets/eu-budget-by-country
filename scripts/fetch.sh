#!/bin/sh
# Download the European Commission's "EU budget spending and revenue 2000-2025" workbook into archive/
# (frozen snapshot). A new edition each autumn gets a new document id; see README, Upkeep.
set -eu
cd "$(dirname "$0")/../archive"
UA="datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
curl -sSfL -A "$UA" -o eu-budget.xlsx "https://commission.europa.eu/document/download/9f334bee-d097-4b68-8f93-2225eabeb631_en?filename=eu_budget_spending_and_revenue_2000-2025.xlsx"
curl -sSfL -A "$UA" -o legal-notice.html "https://commission.europa.eu/legal-notice_en"
shasum -a 256 eu-budget.xlsx legal-notice.html > SHA256SUMS
