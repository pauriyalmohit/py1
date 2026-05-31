student = {}


while True:
    print("\n-------student result analyser-------")
    print("1. Add student ")
    print("2. View students ")
    print("3. Check result ")
    print("4. exit")
    
    
    choice = input("Enter your choice: ")
    
    #add student
    if choice == "1":
        name = input("Enter student name: ")
        roll_no = input("Enter student roll number: ")
        marks = input("Enter student marks: ")
        
        student[roll_no] = {"name": name, "marks": marks}
        print(f"{roll_no}Student added successfully!")
    
   #view student
    elif choice == "2":
        if not student:
            print("No student found.")
        else:
            roll_no = input("Enter student roll number to view: ")
            if roll_no in student:
                print(f"Name: {student[roll_no]['name']}")
                print(f"Roll Number: {roll_no}")
                print(f"Marks: {student[roll_no]['marks']}")
            else:
                print("Student not found.")
                
                #check student result
    elif choice == "3":
        name = input("Enter student name: ")
        roll_no = input("Enter student roll number: ")  
        
        if roll_no in student:
            marks = student[roll_no]['marks']
            print(f"{name} has scored {marks} marks.")
            
            #exit
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")