import csv
from collections import defaultdict

INPUT_FILE = "retail.csv"
OUTPUT_FILE = "retail_analysis.csv"

# Sample retail transaction dataset from the PDF
transactions = [
    ["T101", "2026-01-10", "South", "Electronics", 101, 2, 25000],
    ["T102", "2026-01-12", "North", "Clothing", 102, 3, 1500],
    ["T103", "2026-02-05", "South", "Electronics", 103, 1, 55000],
    ["T104", "2026-02-15", "East", "Footwear", 104, 2, 3000],
    ["T105", "2026-03-10", "West", "Electronics", 105, 1, 40000],
    ["T106", "2026-03-20", "North", "Clothing", 106, 4, 2000],
    ["T107", "2026-03-25", "South", "Footwear", 107, 2, 5000]
]

# Create retail CSV file
with open(INPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "transaction_id", "transaction_date", "region",
        "product_category", "item_id", "quantity", "price"
    ])
    writer.writerows(transactions)

print("Retail dataset created successfully.")

# Load the dataset
with open(INPUT_FILE, "r") as f:
    reader = csv.DictReader(f)
    records = list(reader)

print("\n=== All Retail Transactions ===")
for record in records:
    print(record)

# Simulate optimized schema with ARRAY and STRUCT
print("\n=== Optimized Schema ===")
print("Transaction items represented using ARRAY and STRUCT.")
print("Storage format requirement: ORC.")
print("Partitioning: transaction_year and transaction_month.")
print("Bucketing: product_category into 8 buckets.")

# Simulate dynamic partitioning
partitions = defaultdict(list)

for record in records:
    year = int(record["transaction_date"][:4])
    month = int(record["transaction_date"][5:7])

    partitions[(year, month)].append(record)

print("\n=== Dynamic Partitions ===")
for year, month in sorted(partitions):
    print(
        f"transaction_year={year}/"
        f"transaction_month={month}: "
        f"{len(partitions[(year, month)])} records"
    )

# Calculate monthly revenue
monthly_revenue = defaultdict(float)
category_revenue = defaultdict(float)
regional_revenue = defaultdict(float)

for record in records:
    date = record["transaction_date"]
    year = int(date[:4])
    month = int(date[5:7])

    quantity = int(record["quantity"])
    price = float(record["price"])
    revenue = quantity * price

    monthly_revenue[(year, month)] += revenue
    category_revenue[record["product_category"]] += revenue
    regional_revenue[record["region"]] += revenue

# Monthly revenue trend
print("\n=== Monthly Revenue Trend ===")
for (year, month), revenue in sorted(monthly_revenue.items()):
    print(year, month, "Revenue: Rs.", int(revenue))

# Top-performing product categories
print("\n=== Revenue by Product Category ===")
for category, revenue in sorted(
    category_revenue.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(category, "Revenue: Rs.", int(revenue))

# Regional sales performance
print("\n=== Regional Sales Performance ===")
for region, revenue in sorted(
    regional_revenue.items(),
    key=lambda item: item[1],
    reverse=True
):
    print(region, "Revenue: Rs.", int(revenue))

# Three-month rolling revenue
print("\n=== Three-Month Rolling Revenue ===")
months = sorted(monthly_revenue.keys())

for index, (year, month) in enumerate(months):
    start = max(0, index - 2)
    rolling = sum(
        monthly_revenue[months[i]]
        for i in range(start, index + 1)
        if months[i][0] == year
    )

    print(
        year, month,
        "Monthly Revenue: Rs.", int(monthly_revenue[(year, month)]),
        "Rolling Revenue: Rs.", int(rolling)
    )

# Save analytical results
with open(OUTPUT_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Analysis", "Category/Period", "Revenue"])

    for (year, month), revenue in sorted(monthly_revenue.items()):
        writer.writerow([
            "Monthly Revenue", f"{year}-{month:02d}", int(revenue)
        ])

    for category, revenue in category_revenue.items():
        writer.writerow(["Category Revenue", category, int(revenue)])

    for region, revenue in regional_revenue.items():
        writer.writerow(["Regional Revenue", region, int(revenue)])

print("\nAnalytical results saved to:", OUTPUT_FILE)
print("\nProgram 4 completed successfully!")
