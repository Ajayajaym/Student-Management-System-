# Student Management System using Python


# Student Management System

students = []


def add_student():
    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")
    marks = float(input("Enter marks: "))

    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    student = {
        "Name": name,
        "Roll No": roll_no,
        "Marks": marks,
        "Result": result
    }

    students.append(student)
    print("\nStudent record added successfully!\n")



def view_students():
    if len(students) == 0:
        print("\nNo student records found.\n")
        return

    print("\nStudent Records")
    print("-" * 50)

    for student in students:
        print(f"Name      : {student['Name']}")
        print(f"Roll No   : {student['Roll No']}")
        print(f"Marks     : {student['Marks']}")
        print(f"Result    : {student['Result']}")
        print("-" * 50)



def search_student():
    roll_no = input("Enter roll number to search: ")

    for student in students:
        if student['Roll No'] == roll_no:
            print("\nStudent Found")
            print("-" * 30)
            print(f"Name      : {student['Name']}")
            print(f"Roll No   : {student['Roll No']}")
            print(f"Marks     : {student['Marks']}")
            print(f"Result    : {student['Result']}")
            return

    print("\nStudent not found.\n")



def delete_student():
    roll_no = input("Enter roll number to delete: ")

    for student in students:
        if student['Roll No'] == roll_no:
            students.remove(student)
            print("\nStudent record deleted successfully!\n")
            return

    print("\nStudent not found.\n")



def menu():
    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_student()

        elif choice == '2':
            view_students()

        elif choice == '3':
            search_student()

        elif choice == '4':
            delete_student()

        elif choice == '5':
            print("\nThank you for using Student Management System!")
            break

        else:
            print("\nInvalid choice! Please try again.\n")


menu()
