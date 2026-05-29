students = {}

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    # Add Student
    if choice == "1":
        name = input("Enter student name: ")
        age = input("Enter age: ")
        marks = input("Enter marks: ")

        students[name] = {
            "Age": age,
            "Marks": marks
        }

        print("Student Added!")

    # View Students
    elif choice == "2":
        if students:
            for name, data in students.items():
                print("\nName:", name)
                print("Age:", data["Age"])
                print("Marks:", data["Marks"])
        else:
            print("No records found")

    # Delete Student
    elif choice == "3":
        name = input("Enter student name to delete: ")

        if name in students:
            del students[name]
            print("Student Deleted!")
        else:
            print("Student not found")

    # Exit
    elif choice == "4":
        print("Program Ended")
        break

    else:
        print("Invalid Choice")