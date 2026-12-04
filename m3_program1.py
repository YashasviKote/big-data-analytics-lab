
import json
import os

FILE = "Books.json"

# Sample book records from the practical PDF
books = [
    {
        "book_id": "B101",
        "title": "Database System Concepts",
        "author": "Abraham Silberschatz",
        "category": "Database",
        "year": 2019
    },
    {
        "book_id": "B102",
        "title": "Python for Data Analysis",
        "author": "Wes McKinney",
        "category": "Programming",
        "year": 2022
    },
    {
        "book_id": "B103",
        "title": "Big Data Fundamentals",
        "author": "Thomas Erl",
        "category": "Big Data",
        "year": 2020
    },
    {
        "book_id": "B104",
        "title": "Operating System Concepts",
        "author": "Abraham Silberschatz",
        "category": "Operating Systems",
        "year": 2018
    }
]

# Create Books collection (JSON file)
with open(FILE, "w") as f:
    json.dump(books, f, indent=4)

print("Books collection created successfully.")

# Retrieve all book records
with open(FILE, "r") as f:
    books = json.load(f)

print("\n=== All Book Records ===")
for book in books:
    print(book)

# Update author name of book B103
for book in books:
    if book["book_id"] == "B103":
        book["author"] = "Thomas Erl and Wajid Khattak"

with open(FILE, "w") as f:
    json.dump(books, f, indent=4)

print("\nAuthor name updated successfully.")

# Display updated book
print("\n=== Updated Book B103 ===")
for book in books:
    if book["book_id"] == "B103":
        print(book)

# Delete book B104
books = [
    book for book in books
    if book["book_id"] != "B104"
]

with open(FILE, "w") as f:
    json.dump(books, f, indent=4)

print("\nBook B104 deleted successfully.")

# Display remaining records
print("\n=== Remaining Book Records ===")
for book in books:
    print(book)

print("\nTotal remaining books:", len(books))
print("\nProgram 1 completed successfully!")
