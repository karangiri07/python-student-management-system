import os
from re import search

print(os.getcwd())

def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    grade = input("Enter student grade: ")

    with open("student-management-system/students.txt", "a") as file:
        file.write(f"{name},{age},{grade}\n")
    print("Student added successfully!")

def view_student():
     print("Your Student list:")
     try:
          with open("student-management-system/students.txt","r") as file:
              data = file.readlines()
          if len(data) == 0:
             print("no students found.")
          else:
           for index, line in enumerate(data, 1):
               try:
                   name, age, grade = line.strip().split(",")
                   print(f"{index}. Name: {name}, Age: {age}, Grade: {grade}")
               except ValueError:
                   print(f"Error in line {index}: {line.strip()}")
     except ValueError:
       print(f"Error in line view students")
   
def search_student():
    try:
        with open("student-management-system/students.txt","r") as file:
            data = file.readlines()
        if len(data) == 0:
           print("no students found.")
        else:
            search_name = input("Enter the name of the student to search: ")
            found_students = []
            for index, line in enumerate(data, 1):
                try:
                    name, age, grade = line.strip().split(",")
                    if search_name.lower() in name.lower():
                        found_students.append((index, name, age, grade))
                except ValueError:
                    print(f"Error in line {index}: {line.strip()}")
            if found_students:
                print("Search Results:")
                for index, name, age, grade in found_students:
                    print(f"{index}. Name: {name}, Age: {age}, Grade: {grade}")
            else:
                print(f"No students found with the name '{search_name}'.")
    except FileNotFoundError:
        print("No students found. Please add a student first.")

def update_student():
    try:
        with open("student-management-system/students.txt","r") as file:
            data = file.readlines()
        if len(data) == 0:
            print("no students found.")
            return
        view_student()
        search_index = int(input("Enter the number of the student to update: ")) - 1
        if 0 <= search_index < len(data):
            name, age, grade = data[search_index].strip().split(",")
            print(f"Current details - Name: {name}, Age: {age}, Grade: {grade}")
            new_name = input("Enter new name (leave blank to keep current): ")
            new_age = input("Enter new age (leave blank to keep current): ")
            new_grade = input("Enter new grade (leave blank to keep current): ")

            updated_name = new_name if new_name else name
            updated_age = new_age if new_age else age
            updated_grade = new_grade if new_grade else grade

            data[search_index] = f"{updated_name},{updated_age},{updated_grade}\n"
            with open("student-management-system/students.txt","w") as file:
                file.writelines(data)
            print("Student details updated successfully!")
    except FileNotFoundError:
        print("No students found. Please add a student first.")

def delete_student():
    try:
         with open("student-management-system/students.txt","r") as file:
             data = file.readlines()
         if len(data) == 0:
            print("no students found.")
            return 
         
         view_student()
         search_index = int(input("enter the number of student delete: "))-1
         if 0 <= search_index < len(data):
             remove_student = data.pop(search_index)
             with open("student-management-system/students.txt","w") as file:
                    file.writelines(data)
             print(f"remove student:{remove_student.strip()}.")
         else:
             print("invalid student number")
    except ValueError:
        print("Please enter a valid student number.")
    except FileNotFoundError:
       print("No students found. Please add a student first.")

def main():
    while True:
        print("\n Welcome to the student management system!")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_student()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Exiting Student Management System!")
            break
main()