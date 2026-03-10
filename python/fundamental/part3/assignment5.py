# Q5. Create a dictionary where:
# • Keys = student names
# • Values = marks (integer)
# Write a menu-based program where user presses a key CA', 1B',
# depending on the operation they want to perform on the dictionary:

# A - Add a student
# B - Update marks
# C - Search for a student
# D - Display all students and marks

students = {}

while True:
    print("###################### Menu ######################")
    print("A - Add a student")
    print("B - Update marks")
    print("C - Search for student")
    print("D - Display all students and marks")
    print("E - Exit")

    print("##################################################")

    choice = input("Enter your choice: ").upper()

    if (choice == "A"):
        name = input("Enter name: ").lower()
        marks = int(input("Enter marks: "))
        students[name] = marks
        print("Student added successfully!")
    elif (choice == "B"):
        name = input("Enter name: ")
        if (name in students):
            marks = int(input("Enter new marks: "))
            students[name] = marks
            print("Marks updated successfully!")
        else:
            print("Student not found!")
    elif (choice == "C"):
        name = input("Enter name: ")
        if (name in students):
            print("Marks: ", students[name])
        else:
            print("Student not found!")
    elif (choice == "D"):
        if (len(students) == 0):
            print("No students found!")
        else:
            print("\n############################Students and Marks############################")
            for name, marks in students.items():
                print(f"{name}: {marks}")
            print("##########################################################################")
    elif (choice == "E"):
            print("Exiting program... Goodbye!")
            break
    else:
        print("Invalid choice!")


