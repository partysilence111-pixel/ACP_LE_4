import os

doc_path = os.path.expanduser("~/Documents")

if not os.path.exists(doc_path):
    os.makedirs(doc_path)

while True:
    try:
        print("""===Student Records Menu===
    1. Register Student
    2. Open Student Record
    3. Exit""")
        choice = int(input("Enter your choice: "))
    
        if choice == 1:
            studentNo = input("Enter Student No.:")
            lastName = input("Enter last name: ")
            firstName = input("Enter first name: ")
            middName = input("Enter middle name: ")
            prog = input("Enter program: ")
            age = input("Enter age: ")
            gender = input("Enter gender: ")
            bday = input("Enter birthday: ")
            contNo = input("Enter Contact No.: ")
        
            data = f"""Student No.: {studentNo}\n
    Full Name: {lastName}, {firstName} {middName}\n
    Program: {prog}\n
    Age: {age}\n
    Gender: {gender}\n
    Birthday: {bday}\n
    Contact No.: {contNo}\n
    -------------------------\n"""

            with open("student_record.txt", "a") as f:
                f.write(data)
            print("Student record saved.")
    
        elif choice == 2:  
            inp = input("Enter Student No.: ")
            try:
                with open("student_record.txt", "r") as file:
                    records = file.read().split("-------------------------\n")
                found = False
                for record in records:
                    if f"Student No.: {inp}" in record:
                        print("=== Student Record Found ===")
                        print(record.strip())
                        found = True
                        break
                if not found:
                    print("Student doesn't have a record.")
            except FileNotFoundError:
                print("File not found.")    


        elif choice == 3:
            print("Goodbye guys...")
            break
        
        else:
            print("Re-enter your choice. Please enter 1, 2, or 3.")
                
    except ValueError:
        print("Invalid choice. Enter numeric only.") 
        
    except FileNotFoundError:
        print("X Student record not found.")