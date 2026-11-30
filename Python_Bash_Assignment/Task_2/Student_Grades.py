students = {
    "Rahul": "A",
    "Vipin": "D",
    "Abhishek": "C",
    "Talha": "A+",
    "Vishal": "B"
}

print("1. Add a student")
print("2. Update a student's grade")
print("3. Show all student grades")


choice = input("Enter your choice: ")

if choice =="1":
    name = input("Enter student name: ")
    grade = input("Enter student grade: ")

    students[name]=grade

    print("Student Added Successfully")

elif choice == "2":
    name = input("Enter student name: ")

    if name in students:
        grade = input("Enter new grade: ")
        students[name]=grade

        print("Grade updated Successfully!")
    else:
        print("Student not found!")
elif choice == "3":
    for name, grade in students.items():
        print(f"Student Name: {name}, Grade: {grade}")
else:
    print("invalid choice!")