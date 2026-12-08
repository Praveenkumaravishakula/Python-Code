student = {}

while True:
    print("\n-------Student Manager App----------")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")

    choice = input("Enter your choice:")

    if choice == "1":
        name = input("Enter student name:")
        try:
            marks = float(input("Enter marks:"))
        except ValueError:
            print("Please enter a number, for example 75")
            continue
        student[name] = marks
        print(f"{name} successfully added!")

    if choice == "2":
        if not student:
            print("No student found!")
        else:
            for name, marks in student.items():
                print(name, ":", marks)

    elif choice == "3":
        name = input("Enter Student name:")

        if name in student:
            marks = student[name]

            if marks >= 40:
                print("Pass")
            else:
                print("Fail")
        else:
            print("Sstudent not found!")

    elif choice == "4":
        print("Exiting....")
        break

    else:
        print("Invalid Input!")
