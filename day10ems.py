import json

employees = [
    {"id": 1, "name": "Nisha", "salary": 30000},
    {"id": 2, "name": "Rahul", "salary": 40000}
]


def display_employees():
    for employee in employees:
        print(employee)


def add_employee(emp_id, name, salary):
    employee = {
        "id": emp_id,
        "name": name,
        "salary": salary
    }

    employees.append(employee)
    print("Employee added successfully")


def search_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            print(employee)
            return

    print("Employee not found")


def update_salary(emp_id, new_salary):
    for employee in employees:
        if employee["id"] == emp_id:
            employee["salary"] = new_salary
            print("Salary updated")
            return

    print("Employee not found")


def delete_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            print("Employee deleted")
            return

    print("Employee not found")


def save_employees():
    with open("employees.json", "w") as file:
        json.dump(employees, file, indent=4)

    print("Employees saved")


def load_employees():
    global employees

    try:
        with open("employees.json", "r") as file:
            employees = json.load(file)

    except FileNotFoundError:
        print("No saved file found")


# Project execution

load_employees()

display_employees()

add_employee(3, "Priya", 35000)

search_employee(1)

update_salary(1, 35000)

delete_employee(2)

save_employees()

print("Final employee list:")
display_employees()
