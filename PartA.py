import csv
import json
from pathlib import Path
from datetime import datetime

# -----------------------------
# Locate CSV files
# -----------------------------
files = list(Path(".").glob("data*.csv"))

all_rows = []

# -----------------------------
# Read CSV files
# -----------------------------
for file in files:
    with open(file, newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            row["qty"] = int(row["qty"])
            row["price"] = float(row["price"])
            all_rows.append(row)

# -----------------------------
# Remove duplicate rows
# -----------------------------
seen = set()
unique_rows = []

for row in all_rows:
    key = (row["date"], row["product"], row["qty"], row["price"])

    if key not in seen:
        seen.add(key)
        unique_rows.append(row)

# -----------------------------
# Sort by date
# -----------------------------
unique_rows.sort(key=lambda x: x["date"])

# -----------------------------
# Calculate revenue
# -----------------------------
revenue_by_product = {}
total_revenue = 0

for row in unique_rows:
    revenue = row["qty"] * row["price"]
    product = row["product"]

    revenue_by_product[product] = revenue_by_product.get(product, 0) + revenue
    total_revenue += revenue

# -----------------------------
# Export merged CSV
# -----------------------------
with open("merged_sales.csv", "w", newline="") as f:
    fieldnames = ["date", "product", "qty", "price"]

    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()

    for row in unique_rows:
        writer.writerow(row)

# -----------------------------
# Prepare JSON output
# -----------------------------
output = {
    "metadata": {
        "files_processed": len(files),
        "total_rows": len(unique_rows),
        "total_revenue": total_revenue,
        "generated_at": datetime.now().isoformat()
    },
    "revenue_by_product": revenue_by_product
}

# -----------------------------
# Export JSON
# -----------------------------
with open("revenue_summary.json", "w") as f:
    json.dump(output, f, indent=2)