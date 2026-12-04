import csv

FILE = "Employee.csv"

# Sample employee records
employees = [
    [101, "Rahul", "IT", 60000],
    [102, "Priya", "HR", 45000],
    [103, "Anil", "Finance", 75000],
    [104, "Sneha", "IT", 55000],
    [105, "Kiran", "Sales", 40000]
]

# Create Employee table as a CSV file
with open(FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["emp_id", "emp_name", "department", "salary"])
    writer.writerows(employees)

print("Employee table created successfully.")

# Read all employee records
with open(FILE, "r") as f:
    reader = csv.DictReader(f)
    employee_data = list(reader)

print("\n=== All Employee Records ===")
for emp in employee_data:
    print(
        emp["emp_id"],
        emp["emp_name"],
        emp["department"],
        emp["salary"]
    )

# Filter employees earning more than Rs. 50,000
print("\n=== Employees Earning More Than Rs. 50,000 ===")

filtered_employees = [
    emp for emp in employee_data
    if float(emp["salary"]) > 50000
]

for emp in filtered_employees:
    print(
        emp["emp_id"],
        emp["emp_name"],
        emp["department"],
        emp["salary"]
    )

print("\nTotal employees earning above Rs. 50,000:",
      len(filtered_employees))

print("\nProgram 1 completed successfully!")
