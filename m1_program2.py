
import sqlite3
import json
import os

# Sample student dataset
students = [
    (1001, "Ananya Rao", "CSE", 5, "ananya.rao@biet.edu", 9.12),
    (1002, "Rahul Sharma", "ECE", 3, "rahul.sharma@biet.edu", 8.45),
    (1003, "Meera Nair", "CSE", 7, "meera.nair@biet.edu", 8.90),
    (1004, "Arjun Patel", "ISE", 5, "arjun.patel@biet.edu", 7.85),
    (1005, "Sneha Iyer", "ECE", 5, "sneha.iyer@biet.edu", 8.20),
    (1006, "Kiran Reddy", "ME", 7, "kiran.reddy@biet.edu", 7.60)
]

# Convert records into document format
documents = [
    {
        "student_id": s[0],
        "name": s[1],
        "department": s[2],
        "semester": s[3],
        "email": s[4],
        "cgpa": s[5]
    }
    for s in students
]

# ---------------------------------
# PART 1: RELATIONAL DATABASE
# ---------------------------------

print("\n=== RELATIONAL DATABASE ===")

conn = sqlite3.connect("college_db.sqlite")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS student (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    semester INTEGER NOT NULL,
    email TEXT UNIQUE,
    cgpa REAL
)
""")

# Clear previous records to allow repeated runs
cursor.execute("DELETE FROM student")

# Insert student records
cursor.executemany("""
INSERT INTO student
(student_id, name, department, semester, email, cgpa)
VALUES (?, ?, ?, ?, ?, ?)
""", students)

conn.commit()

print("6 student records inserted successfully.")

# Display all students
print("\nAll student records:")

cursor.execute("SELECT * FROM student")
for row in cursor.fetchall():
    print(row)

# Students with CGPA >= 8.5
print("\nStudents with CGPA >= 8.5:")

cursor.execute("""
SELECT name, cgpa FROM student
WHERE cgpa >= 8.5
""")

for row in cursor.fetchall():
    print(row)

# Sort by CGPA
print("\nStudents sorted by CGPA:")

cursor.execute("""
SELECT name, department, cgpa
FROM student ORDER BY cgpa DESC
""")

for row in cursor.fetchall():
    print(row)

# Count students by department
print("\nDepartment-wise student count:")

cursor.execute("""
SELECT department, COUNT(*)
FROM student
GROUP BY department
ORDER BY department
""")

for row in cursor.fetchall():
    print(row)

# ---------------------------------
# PART 2: DOCUMENT DATABASE
# ---------------------------------

print("\n=== DOCUMENT DATABASE ===")

# Save documents as JSON
with open("students.json", "w") as f:
    json.dump(documents, f, indent=4)

print("6 student documents saved successfully.")

# Retrieve documents
with open("students.json", "r") as f:
    mongo_students = json.load(f)

print("\nAll student documents:")
for doc in mongo_students:
    print(doc)

# Filter CGPA >= 8.5
print("\nStudents with CGPA >= 8.5:")

for doc in mongo_students:
    if doc["cgpa"] >= 8.5:
        print(doc["name"], doc["cgpa"])

# Sort by CGPA descending
print("\nStudents sorted by CGPA:")

sorted_students = sorted(
    mongo_students,
    key=lambda x: x["cgpa"],
    reverse=True
)

for doc in sorted_students:
    print(doc["name"], doc["department"], doc["cgpa"])

# Department-wise count
print("\nDepartment-wise student count:")

department_count = {}

for doc in mongo_students:
    dept = doc["department"]
    department_count[dept] = department_count.get(dept, 0) + 1

for dept in sorted(department_count):
    print(dept, department_count[dept])

# ---------------------------------
# PART 3: SCHEMA FLEXIBILITY
# ---------------------------------

print("\n=== SCHEMA FLEXIBILITY ===")

for doc in mongo_students:
    if doc["student_id"] == 1001:
        doc["skills"] = ["Python", "Hadoop", "MongoDB"]

with open("students.json", "w") as f:
    json.dump(mongo_students, f, indent=4)

print("Added skills field to student 1001.")

print("\nUpdated student document:")

for doc in mongo_students:
    if doc["student_id"] == 1001:
        print(doc)

# Close database
conn.close()

print("\nProgram 2 completed successfully!")
