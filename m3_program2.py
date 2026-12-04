import json

FILE = "Student.json"

# Create student records
students = [
    {"student_id": "S101", "name": "Ananya", "department": "CSE", "marks": 92},
    {"student_id": "S102", "name": "Rahul", "department": "ECE", "marks": 76},
    {"student_id": "S103", "name": "Meera", "department": "CSE", "marks": 88},
    {"student_id": "S104", "name": "Arjun", "department": "ISE", "marks": 81},
    {"student_id": "S105", "name": "Sneha", "department": "ECE", "marks": 69},
    {"student_id": "S106", "name": "Kiran", "department": "CSE", "marks": 95}
]

# Store records in JSON file
with open(FILE, "w") as f:
    json.dump(students, f, indent=4)

print("Student collection created successfully.")

# Read student records
with open(FILE, "r") as f:
    students = json.load(f)

print("\n=== All Student Records ===")
for student in students:
    print(student)

# Find students scoring above 80
print("\n=== Students Scoring Above 80 ===")
top_students = [s for s in students if s["marks"] > 80]

for student in top_students:
    print(student)

# Sort students by marks in descending order
print("\n=== Sorted Results (Highest Marks First) ===")
top_students.sort(key=lambda s: s["marks"], reverse=True)

for student in top_students:
    print(student)

print("\nTotal students scoring above 80:", len(top_students))
print("\nProgram 2 completed successfully!")
