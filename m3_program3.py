import json

FILE = "Products.json"

# Sample product dataset
products = [
    {
        "sku": "E101",
        "title": "Smart TV",
        "brand": "Vision",
        "category": "Electronics",
        "base_price": 30000,
        "inventory_count": 10,
        "attributes": {
            "warranty_period_months": 24,
            "voltage": 220,
            "screen_size_inches": 43
        }
    },
    {
        "sku": "A101",
        "title": "Cotton T-Shirt",
        "brand": "WearWell",
        "category": "Apparel",
        "base_price": 799,
        "inventory_count": 50,
        "attributes": {
            "size": "M",
            "colour": "Blue",
            "fabric": "Cotton"
        }
    },
    {
        "sku": "G101",
        "title": "Fresh Apples",
        "brand": "FarmFresh",
        "category": "Fresh Groceries",
        "base_price": 180,
        "inventory_count": 100,
        "attributes": {
            "weight_kg": 1,
            "origin": "Kashmir",
            "storage": "Refrigerated"
        }
    }
]

# Store products in JSON file
with open(FILE, "w") as f:
    json.dump(products, f, indent=4)

print("E-commerce product collection created successfully.")

# Read product records
with open(FILE, "r") as f:
    products = json.load(f)

print("\n=== All Products ===")
for product in products:
    print(product)

# Simulate creation of indexes
print("\n=== Index Creation ===")
print("Compound index created on category and base_price.")
print("Wildcard index created on attributes fields.")

# Find products with warranty of at least 12 months
print("\n=== Products with Warranty >= 12 Months ===")
warranty_products = [
    p for p in products
    if p["attributes"].get("warranty_period_months", 0) >= 12
]

for product in warranty_products:
    print(product["title"], "-", product["attributes"]["warranty_period_months"], "months")

# Find products by category
print("\n=== Apparel Products ===")
apparel_products = [
    p for p in products if p["category"] == "Apparel"
]

for product in apparel_products:
    print(product["title"], "-", product["category"])

# Inventory valuation and average price by category
print("\n=== Inventory Analysis ===")

categories = {}

for product in products:
    category = product["category"]

    if category not in categories:
        categories[category] = {
            "item_count": 0,
            "total_stock_valuation": 0,
            "total_price": 0
        }

    categories[category]["item_count"] += 1
    categories[category]["total_stock_valuation"] += (
        product["base_price"] * product["inventory_count"]
    )
    categories[category]["total_price"] += product["base_price"]

for category in sorted(categories):
    data = categories[category]
    average_price = data["total_price"] / data["item_count"]

    print("\nCategory:", category)
    print("Item Count:", data["item_count"])
    print("Total Stock Valuation: Rs.", data["total_stock_valuation"])
    print("Average Item Price: Rs.", average_price)

total_valuation = sum(
    data["total_stock_valuation"] for data in categories.values()
)

print("\nTotal Stock Valuation: Rs.", total_valuation)
print("\nProgram 3 completed successfully!")
