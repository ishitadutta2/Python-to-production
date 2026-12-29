#Project: student record system

students = {}

def add_Student(name,marks):
    students[name] = marks

def show_Students():
    if not students:
        print("NO records yet!!!")
    for name, marks in students.items():
        print(name ,":" ,marks)

def search_student(name):
    if name in students:
        print(name, ":", students[name])
    else:
        print("Student NOT found!!!")

def del_student(name):
    if name in students:
        del students[name]
        print("Deleted!")
    else:
        print("Student NOT found!!!")

def show_topper():
    if not students:
        print("No records yet")
        return
    name = max(students, key=students.get)
    print("Topper:", name, students[name])

def show_average():
    if not students:
        print("No records yet")
        return
    average = sum(students.values()) / len(students)
    print("Average:", average)

while True:
    print("1.Add")
    print("2.Show")
    print("3.Search")
    print("4.Delete")
    print("5.Topper")
    print("6.Average")
    print("7.Exit")

    choice = int(input("Enter your choice : "))

    if choice == 1:
        name = input("Enter name : ")
        marks = float(input("Enter marks : "))
        add_Student(name,marks)
    elif choice == 2:
        show_Students()
    elif choice == 3:
        name = input("Enter name to search : ")
        search_student(name)
    elif choice == 4:
        name = input("Enter name to delete : ")
        del_student(name)
    elif choice == 5:
        show_topper()
    elif choice == 6:
        show_average()
    elif choice == 7:
        break
    else:
        print("Invalid Choice!!!")