q#  Student Management System
# Create an empty dictionary to store student data
students = {}

# Function to add a new student
def add_sudent():
    student_id = input('Enter student ID: ')
    name  = input("Enter student name: ")
    age = input('Enter student age: ')
    grade = input("Enter student grade: ")
    # Save the student's data in the dictionary using ID as the key
    students[student_id] = {
        "name": name,
        "age": age,
        "grade": grade
    }
    print('Student added successfully!')

# Function to view student's information
def view_student():
    # Ask the user for student ID to look up
    student_id = input('enter student ID to look up: ')
    if student_id in students:
        print('Student Details:')
        for key, value in students[student_id].items():
            print(f"{key.capitalize()}: {value}")
    else:
        print('Student not found')

# Function to update a student's grade
def update_grade():
    # Ask for the student Id whose grade need to be updated
    student_id = input('Enter student ID to update: ')
    # check if the student exist
    if student_id in students:
        new_grade = input('Enter new grade: ')
        # Update the grade in the dictionary
        students[student_id]['grade'] = new_grade
        print('Grade updated successfully!')
    else:
        print('Student not found')

# Function to delete a student
def delete_student():
    student_id = input('Enter student ID to delete: ')
    # check if the student exist
    if student_id in students:
        del students[student_id]
        print('Student deleted')
    else:
        print('Student not found')
        
# Function to list all student
def list_students():
    # check if the dictionary is not empty
    if students:
        print('All student:')
        # loop through each student ID and their information
        for sid, info in students.items():
            # Show the student's ID, name and age
            print(f"{sid}: {info['name']} {info['age']} (Grade: {info['grade']})")
        
    else:
        print('No students found.')    


#Main  menu options
while True:
    # print the menu options
    print("\n---Student Management System---")
    print('1. Add Student')
    print('2. View Student')
    print('3. Update Student')
    print('4. Delete Student')
    print('5. List All Student')
    print('6. Exit')
    
    # Ask the user to choose an option
    choice  = input('Enter your choice (1-6): ')
    #  Call the appropriate function based on user's choice
    if choice == '1':
        add_sudent()
    elif choice == '2':
        view_student()
    elif  choice == '3':
        update_grade()
    elif choice == '4':
        delete_student()
    elif choice == '5':
        list_students()
    elif choice == '6':
        print('Exiting...')
    else:
        print('Invalid choice. Try again.')    