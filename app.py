import gaurav
import crud

while True:

    print("\n========== Hiring System ==========")
    print("1. Add Employee")
    print("2. Show Employees")
    print("3. Update Salary")
    print("4. Search Employee")
    print("5. Delete Employee")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        gender = input("Enter Gender: ")
        degree = input("Enter Degree: ")
        salary = int(input("Enter Salary: "))

        crud.add_employee(name, age, gender, degree, salary)
        print("Employee added successfully.")

    elif choice == "2":
        crud.show_employee()

    elif choice == "3":
        emp_id = int(input("Enter Employee ID: "))
        salary = int(input("Enter New Salary: "))
        crud.update_salary(emp_id, salary)

    elif choice == "4":
        emp_id = int(input("Enter Employee ID: "))
        crud.search_employee(emp_id)

    elif choice == "5":
        emp_id = int(input("Enter Employee ID: "))
        crud.delete_employee(emp_id)

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid choice. Please try again.")