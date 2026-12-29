import json         #using json to store data

student_management = {}         #The dictonary

#Writing JSON file and saving student's info
def save_student_info():
    
    file_path = "students.json"     #file name

    try:
        #Open JSON file in write mode
        with open(file_path, 'w') as file:
            #Convert the dictonary to JSON and save it
            json.dump(student_management, file, indent=4)

        print("Studetns records saved successfully")

    except OSError as e:
        #Handle file-related errors
        print(f"Error saving student records: {e}")

#Reading JSON file to see student's info
def load_student():

    global student_management

    file_path = "students.json"

    try:
        with open(file_path, 'r') as file:
            #Read JSON and convert it into python dictonary
            student_management = json.load(file)

        #Convert JSON lists back into tuples
        for id in student_management:
            student_management[id] = tuple(student_management[id])

        print("Student records loaded successfully!")

    except FileNotFoundError:
        student_management = {}
        print("NO existing records found. Start with an empty database")

    except PermissionError:
        print("You do not have permission to read the file.")

    except json.JSONDecodeError:
        print("The JSON file contains invalid data!")

#Add new students
def add_students(id, name, department, grade):
    student_management[id] = name, department, grade

    save_student_info()         #adding student info to json file

    print("---------------------------------")
    print(f"The student of {id}, named {name} in {department} with grade {grade} is added")

#Update students
def update_student(id):
    #First check the student's existence through 'ID"   
    if id in student_management:
        name, department, grade = student_management[id]
        print("---------------------------------")
        change = input("What do you want to update? (ID/Name/Department/Grade): ").lower()
        print("---------------------------------")

        if change == "id":
            new_id = input("Enter the new ID: ")
            print("---------------------------------")
            #Check is it new or old ID
            if new_id not in student_management:
                student_management[new_id] = student_management.pop(id)

                #Pop out old ID and then add new ID
                #ID is a key, so it needed to pop out
                #As a result, the key is replaced without loosing its values

                save_student_info()     #save the updated id in JSON

                print(f"The ID :{new_id} is updated")
                print("---------------------------------")
            else:
                print("The ID already exists")
                print("---------------------------------")

        elif change == "name":
            new_name = input("Enter the new Name: ")
            student_management[id] = (new_name, department, grade)

            #Tuples are immutable (unchangable)
            #If only 1 value changed, the whole tuple is replaced by only the 1 value
            #EX: prevoius: (ratul, cse, 3.55) -> update name to 'rahman' -> new: (rahman) ; department, grade missing
            #This way we keep previous vlaues intact (Just replacing old values with old one)
            #Ex: pevious: (ratul, cse, 3.55) -> update name to 'rahman' -> new: (rahman, cse, 3.55): department, grade unchanged
            
            save_student_info()

            print("---------------------------------")
            print(f"The Name is updated to :{new_name}")

        elif change == "department":
            new_department = input("Enter the new Department: ").upper()
            student_management[id] = (name, new_department, grade)

            #Tuples are immutable (unchangable)
            #If only 1 value changed, the whole tuple is replaced by only the 1 value
            
            save_student_info()

            print("---------------------------------")
            print(f"The Department is updated to {new_department}")

        elif change == "grade":
            new_grade = float(input("Enter the new Grade: "))
            student_management[id] = (name, department, new_grade)     

            #Tuples are immutable (unchangable)
            #If only 1 value changed, the whole tuple is replaced by only the 1 value
            
            save_student_info()

            print("---------------------------------")           
            print(f"The Grade is updated to {new_grade}")

        else:
            print("---------------------------------")
            print("Invalid update option!")


def delete_student(id):
    if id in student_management:
        del student_management[id]

        save_student_info()     #Save the deleted record

        print("---------------------------------")
        print(f"The student with ID {id} is successfully deleted")
        

    else:
        print("---------------------------------")
        print("The student does not exist")

def search_student(id):
    if id in student_management:
        print("---------------------------------")
        print("The student has been found!")
        print("---------------------------------")

        #Access the student's tuple using ID
        #Unpack the tuple into separate variables for easier access
        name, department, grade = student_management[id]

        #Display the student's information
        print(f"ID: {id}")
        print(f"Name: {name}")
        print(f"Department: {department}")
        print(f"Grade: {grade}")

    else:
        print("Not Found!")
        print("---------------------------------")

def show_students():
    #Check if the dictorany is empyt
    if student_management:
        #.items() returns all 'keys' and 'values' from dictonary
        #ID is the key, while name, department, grade are tuples inside dictory
        #Unpack the tuple to access all values separately
        for id,(name, department, grade) in student_management.items():
            print(f"ID: {id}")
            print(f"Name: {name}")
            print(f"Department: {department}")
            print(f"Grade: {grade}")
            print("-----------------------------------------")

    else:
        print("---------------------------------")
        print("The record is empty!")

def main():

    load_student()      #Load previously saved student records

    is_running = True
    while  is_running:
        print("---------------------------------")
        print("Student Management System")
        print("---------------------------------")
        print("1. Add Students")
        print("2. Update Students")
        print("3. Delete Students")
        print("4. Search Students")
        print("5. Show Student")
        print("6. Exit")
        print("---------------------------------")

        choice = input("Enter Your choice: ")
        print("---------------------------------")

        if choice == "1":
            id = input("Enter student's id: ")
            name = input("Enter student's name: ")
            department = input("Enter student's department: ").upper()
            grade = float(input("Enter student's grade: "))

            if not id in student_management:
                add_students(id, name, department, grade)

            else:
                print("---------------------------------")
                print("The student already exists")

        elif choice == "2":
            id = input("Enter the student's id you want to change: ")
            update_student(id)

        elif choice == "3":
            id = input("Enter the student's ID you want to delete: ")
            delete_student(id)

        elif choice == "4":
            id = input("Enter the student's ID you want to search: ")
            search_student(id)

        elif choice == "5":
            show_students()

        elif choice == "6":
            print("Closing the programme!")
            print("---------------------------------")
            break

        else:
            print("Invalid input! Try again.")
    is_running = False

if __name__ == "__main__":
    main()