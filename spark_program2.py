import csv
from collections import Counter

FILE = "page_visits.csv"

# Step 1: Create page visit dataset
visits = [
    ("U01", "/home", "2026-11-01 09:00:05"),
    ("U02", "/products", "2026-11-01 09:01:10"),
    ("U03", "/home", "2026-11-01 09:02:45"),
    ("U01", "/cart", "2026-11-01 09:03:30"),
    ("U04", "/home", "2026-11-01 09:05:12"),
    ("U02", "/cart", "2026-11-01 09:06:40"),
    ("U05", "/products", "2026-11-01 09:07:55"),
    ("U03", "/login", "2026-11-01 09:08:20"),
    ("U06", "/home", "2026-11-01 09:10:03"),
    ("U04", "/products", "2026-11-01 09:11:47"),
    ("U07", "/contact", "2026-11-01 09:13:15"),
    ("U05", "/cart", "2026-11-01 09:14:02"),
    ("U08", "/home", "2026-11-01 09:15:36"),
    ("U06", "/products", "2026-11-01 09:16:58"),
    ("U09", "/login", "2026-11-01 09:18:21"),
    ("U07", "/about", "2026-11-01 09:19:44"),
    ("U08", "/products", "2026-11-01 09:21:09"),
    ("U10", "/home", "2026-11-01 09:22:30"),
    ("U09", "/cart", "2026-11-01 09:24:17"),
    ("U10", "/login", "2026-11-01 09:25:49"),
    ("U01", "/contact", "2026-11-01 09:27:03")
]

# Save page visit records into CSV
with open(FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["user_id", "page", "visit_time"])
    writer.writerows(visits)

print("Website page visit dataset created successfully.")

# Step 2: Display first 10 visit records
print("\n=== Page Visit Log (First 10 Records) ===")

for record in visits[:10]:
    print(record)

# Step 3: Count visits for each page
page_counts = Counter(
    record[1] for record in visits
)

# Step 4: Sort pages by visits in descending order
sorted_pages = sorted(
    page_counts.items(),
    key=lambda item: (-item[1], item[0])
)

# Step 5: Display top 5 most visited pages
print("\n=== Top 5 Most Visited Pages ===")

for page, count in sorted_pages[:5]:
    print(page, ":", count, "visits")

print("\nTotal page visits:", len(visits))
print("\nProgram 2 completed successfully!")
