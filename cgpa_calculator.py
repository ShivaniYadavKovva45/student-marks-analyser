# List of subjects
subjects = ["Python", "Database", "Maths", "English", "Computer"]
marks = []

# Get student details
name = input("Enter student full name: ")

# Collect marks for each subject
for subject in subjects:
    mark = float(input(f"Enter marks for {subject}: "))
    marks.append(mark)

# Calculate average and convert to a 10-point CGPA scale
average_marks = sum(marks) / len(marks)
cgpa = average_marks / 10

# Display the results
print(f"\n--- Student Report ---")
print(f"Student Name: {name}")
print(f"Calculated CGPA: {round(cgpa, 2)} / 10.0")