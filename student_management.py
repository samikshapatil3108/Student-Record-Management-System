
import csv
import json

def load_students():
    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.DictReader(file)
            return list(reader)

    except FileNotFoundError:
        return []


students = load_students()


def save_students():
    with open("students.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["roll_no", "name", "marks"]
        )
        writer.writeheader()
        writer.writerows(students)


def show_menu():
    print("\n================================")
    print(" STUDENT RECORD MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")


def add_student():
    print("\n--- Add New Student ---")

    roll_no = input("Enter Roll Number: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Roll Number already exists!")
            return

    name = input("Enter Student Name: ")

    try:
        marks = int(input("Enter Marks: "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Invalid input! Please enter numeric marks.")
        return
    finally:
        print("Marks validation process completed.")
    student = {
        "roll_no": roll_no,
        "name": name,
        "marks": str(marks)
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


def view_students():
    print("\n--- Student Records ---")

    if not students:
        print("No student records found!")
    else:
        for student in students:
            print("\n----------------------")
            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])
            print("Marks:", student["marks"])
    if students:
        student_names = [student["name"] for student in students]
        print("\nStudent Names:", student_names)

def update_student():
    print("\n--- Update Student ---")

    roll_no = input("Enter Roll Number to update: ")

    for student in students:
        if student["roll_no"] == roll_no:
            print("Student Found!")

            student["name"] = input("Enter New Name: ")
            student["marks"] = input("Enter New Marks: ")

            save_students()

            print("Student record updated successfully!")
            return

    print("Student not found!")

# Lambda function to calculate bonus marks

bonus_marks = lambda marks: marks + 5

def delete_student():
    print("\n--- Delete Student ---")

    roll_no = input("Enter Roll Number to delete: ")

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students()

            print("Student record deleted successfully!")
            return

    print("Student not found!")


while True:
    show_menu()

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you for using Student Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
sample_student = {
    "roll_no": "101",
    "name": "Amit",
    "marks": "85"
}

with open("student_demo.json", "w") as file:
    json.dump(sample_student, file, indent=4)

print("Student data saved in JSON file!")
with open("student_demo.json", "r") as file:
    loaded_student = json.load(file)

print("Student data loaded:", loaded_student)