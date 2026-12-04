import os
import shutil

BASE = "university"

departments = ["CSE", "ECE", "ISE", "Mechanical", "Civil"]

# Create department directories
for dept in departments:
    os.makedirs(f"{BASE}/assignments/{dept}", exist_ok=True)

os.makedirs(f"{BASE}/archive", exist_ok=True)

print("Department directories created.")

# Create sample assignment files
files = {
    "CSE": ["ds_assignment1.txt", "os_assignment2.txt"],
    "ECE": ["dsp_assignment1.txt", "vlsi_assignment1.txt"],
    "ISE": ["dbms_assignment1.txt"],
    "Mechanical": ["thermo_assignment1.txt"],
    "Civil": ["survey_assignment1.txt"]
}

for dept, names in files.items():
    for name in names:
        path = f"{BASE}/assignments/{dept}/{name}"
        with open(path, "w") as f:
            f.write(f"{dept} Assignment: {name}\n")

# Display files
print("\nAssignment files:")
for root, dirs, filenames in os.walk(f"{BASE}/assignments"):
    for name in filenames:
        print(os.path.join(root, name))

# Display file contents
print("\nCSE Assignment:")
with open(f"{BASE}/assignments/CSE/ds_assignment1.txt") as f:
    print(f.read())

# Move file
shutil.move(
    f"{BASE}/assignments/CSE/os_assignment2.txt",
    f"{BASE}/archive/os_assignment2.txt"
)

print("File moved to archive.")

# Rename file
os.rename(
    f"{BASE}/assignments/ECE/vlsi_assignment1.txt",
    f"{BASE}/assignments/ECE/vlsi_lab_assignment1.txt"
)

print("File renamed.")

# Delete a file
os.remove(
    f"{BASE}/assignments/Mechanical/thermo_assignment1.txt"
)

print("File deleted.")

# Delete a directory
shutil.rmtree(f"{BASE}/assignments/Civil")

print("Civil directory deleted.")

print("\nProgram 1 completed successfully.")
