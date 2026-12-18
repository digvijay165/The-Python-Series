# Create a dictionary of student names and marks
students = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78,
    "David": 92
}

# Ask the user to enter a student's name
name = input("Enter the student's name: ")

# Check if the student exists in the dictionary
if name in students:
    print(name + "'s marks:", students[name])
else:
    print("Student not found.")