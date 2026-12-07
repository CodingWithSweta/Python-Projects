# Initialising dictionary
student_grades = { }

# Add a new student
def add_student(name, grade) :
    student_grades[name] = grade
    # [Sweta] = 100
    print(f"Added {name} with a {grade}")
    # Added Sweta with a 100

# Update a student
def update_student(name, grade):
    if name in student_grades:
        student_grades[name] = grade
        print(f"{name} with marks are updated {grade}")    # Sweta = 200

    else:
        print(f"{name} is not found!")

# Deleted a student
def deleted_student(name):
    if name in student_grades:
        del student_grades[name]
        print(f"{name} has been successfully deleted")

    else:
        print(f"{name} is not found!")

# View all students
def display_all_student():
    if student_grades:
        for name, grade in student_grades.items():
            print(f"{name} : {grade}")

    else:
        print("No student found/added")

def main():
    while True:
        print("\n Student Grade Managment System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. View Student")
        print("5. Exit")

        choice = int(input("Enter your choice = "))
        if choice == 1:
            name = input("Enter student name = ")
            grade = int(input("Enter student grade = "))
            add_student(name, grade)

        elif choice == 2:
            name = input("Enter student name = ")
            grade = int(input("Enter student grade = "))
            update_student(name, grade)

        elif choice == 3:
            name = input("Enter student name = ")
            deleted_student(name)

        elif choice == 4:
            display_all_student()

        elif choice == 5:
            print("Closing the program...")
            break

        else:
            print("Invalid choice")

main()