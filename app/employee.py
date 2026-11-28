
def create_employee(employee_id, name, salary, department="General"):

    if employee_id <= 0:
        raise ValueError("Employee ID must be greater than zero")

    if not name.strip():
        raise ValueError("Employee name cannot be empty")

    if salary <= 0:
        raise ValueError("Salary must be greater than zero")

    if not department.strip():
        raise ValueError("Department cannot be empty")

    employee = {
        "id": employee_id,
        "name": name,
        "salary": salary,
        "department": department
    }

    return employee


def calculate_annual_salary(salary):

    if salary <= 0:
        raise ValueError("Salary must be greater than zero")

    return salary * 12
