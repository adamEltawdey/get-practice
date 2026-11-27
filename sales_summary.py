import csv
from collections import defaultdict

totals = defaultdict(float)
with open("sample_sales.csv", newline="") as f:
    for row in csv.DictReader(f):
        totals[row["category"]] += float(row["sales"])

for category, total in sorted(totals.items(), key=lambda x: -x[1]):
    print(f"{category}: {total:,.2f}")