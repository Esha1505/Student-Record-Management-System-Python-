# Student Record Management System

import os

# Create a directory to store student records if it doesn't exist
'''
if not os.path.exists("Student_Records"):
    os.makedirs("Student_Records")
    with open("Student_Records/Student.txt", "w") as f:
          or
    f.write("Student.txt", "w")  # this will create a file named 'Student.txt' in the 'Student_Records' directory
    '''

# Function to display the menu
def display_menu():
    print("\n")
    print("================Student Record Management System================")
    print("\n")
    print("1. Add Student Record")
    print("2. Search Student Record")
    print("3. Update Student Record")
    print("4. Delete Student Record")
    print("5. Exit")
    print("\n")
    print("=================================================================")
    print("\n")

while True:
    display_menu()
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        #Add Student Record
        name = input("Enter the Student Name: ")
        age = int(input("Enter the Students Age: "))
        roll_no = int(input("Enter the Students roll no: "))
        course = input("Enter the Students course: ")

        # Check if roll number already exists
        if(os.path.exists(f"Student_Records/{roll_no}.txt")):
                print("Student record already exists. Please use a different roll number. \n")
        else:
            # Create a new file for the student
            with open(f"Student_Records/Student.txt", "a") as f:  # this will store all the student records in a single file
                f.write(f"Name: {name}\n")
                f.write(f"Age: {age}\n")
                f.write(f"Roll No: {roll_no}\n")
                f.write(f"Course: {course}\n")
            
            with open(f"Student_Records/{roll_no}.txt", "w") as f:  # this will store each student record in a separate individual files
                f.write(f"Name: {name}\n")
                f.write(f"Age: {age}\n")
                f.write(f"Roll No: {roll_no}\n")
                f.write(f"Course: {course}\n")

            print("\n Student record added successfully.")


    elif choice == "2":
        # Search the Student Record
        roll_no = int(input("Enter your roll number to view the record: "))
        if(os.path.exists(f"Student_Records/{roll_no}.txt")):  # Search from the individual student record files
            f = open(f"Student_Records/{roll_no}.txt", "r")
            details = f.read()
            print(details)
            f.close()
        else:
            print("\n Student record not available. Please check the roll number and try again. ")
    
    elif choice == "3":
        # Update the Student Record
        roll_no = int(input("Enter the roll number of the student to update: "))
        if(os.path.exists(f"Student_Records/{roll_no}.txt")):  # This will update the individual student file not the main 'Student.txt' file
            name = input("Enter the Student Name: ")
            age = int(input("Enter the Students Age: "))
            roll_no = int(input("Enter the Students roll no: "))
            course = input("Enter the Students course: ")
            f = open(f"Student_Records/{roll_no}.txt", "w")
            f.write(f"Name: {name} \n")
            f.write(f"Age: {age} \n")
            f.write(f"Roll No: {roll_no} \n")
            f.write(f"Course: {course} \n")
            f.close()
        
        else:
            print("\n Student record not available. Please check the roll number and try again.")
        
                
    elif choice == "4":
        # Delete the Student Record
        roll_no = int(input("Enter the roll number of the student to delete: "))
        if(os.path.exists(f"Student_Records/{roll_no}.txt")):  # it will delete the data from the individual student record file 
            os.remove(f"Student_Records/{roll_no}.txt")
            print("Student record deleted successfully.")
        else:
            print("\n Student record is not available. Please check the roll number and try afain \n")
        
    elif choice == "5":
        # Exit the program
        print("Exiting the proogram...")
        break
    else:
        print("\n Invalid choice. \n please try again. ")


