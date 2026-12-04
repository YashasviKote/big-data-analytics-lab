import csv

FILE = "sales.csv"

# Sample supermarket sales dataset
sales_data = [
    [101, "Mobile", "Electronics", 25000],
    [102, "Shirt", "Clothing", 5000],
    [103, "Laptop", "Electronics", 55000],
    [104, "Shoes", "Footwear", 8000],
    [105, "Watch", "Accessories", 15000],
    [106, "Headphones", "Electronics", 3000]
]

# Create sales CSV file
with open(FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["product_id", "product_name", "category", "sales"])
    writer.writerows(sales_data)

print("Sales dataset created successfully.")

# Load sales records
with open(FILE, "r") as f:
    reader = csv.DictReader(f)
    records = list(reader)

print("\n=== All Sales Records ===")
for record in records:
    print(
        record["product_id"],
        record["product_name"],
        record["category"],
        record["sales"]
    )

# Filter records where sales exceed Rs. 10,000
filtered_sales = [
    record for record in records
    if int(record["sales"]) > 10000
]

print("\n=== Filtered Sales (Above Rs. 10,000) ===")
for record in filtered_sales:
    print(
        "("
        + record["product_id"] + ","
        + record["product_name"] + ","
        + record["category"] + ","
        + record["sales"]
        + ")"
    )

print("\nTotal filtered records:", len(filtered_sales))
print("\nProgram 2 completed successfully!")
