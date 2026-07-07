students = []
while True:
    print("1.Add student")
    print("2.Show students")
    print("3.Exit")
    choice = input("choose:")
    if choice == "1":
        name = input("Student Name:")
        students.append(name)
    elif choice == "2":
        print(students)
    elif choice == "3":
        break
    else:
        print("Wrong choice")


