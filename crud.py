import sqlite3

# Connect to database
conn = sqlite3.connect("hiring_system.db")
cursor = conn.cursor()


# Add Employee
def add_employee(name, age, gender, degree, salary):
    cursor.execute("""
    INSERT INTO employee(name, age, gender, degree, salary)
    VALUES (?, ?, ?, ?, ?)
    """, (name, age, gender, degree, salary))

    conn.commit()


# Show All Employees
def show_employee():
    cursor.execute("SELECT * FROM employee")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No employee found.")
    else:
        for row in rows:
            print(row)


# Update Salary
def update_salary(emp_id, new_salary):
    cursor.execute("""
    UPDATE employee
    SET salary = ?
    WHERE id = ?
    """, (new_salary, emp_id))

    conn.commit()

    if cursor.rowcount > 0:
        print("Salary updated successfully.")
    else:
        print("Employee not found.")


# Search Employee
def search_employee(emp_id):
    cursor.execute("""
    SELECT * FROM employee
    WHERE id = ?
    """, (emp_id,))

    row = cursor.fetchone()

    if row:
        print(row)
    else:
        print("Employee not found.")


# Delete Employee
def delete_employee(emp_id):
    cursor.execute("""
    DELETE FROM employee
    WHERE id = ?
    """, (emp_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Employee deleted successfully.")
    else:
        print("Employee not found.")