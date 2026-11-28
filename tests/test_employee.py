
import pytest

from app.employee import create_employee, calculate_annual_salary


def test_create_employee():

    employee = create_employee(101, "Safwan", 30000, "IT")

    assert employee == {
        "id": 101,
        "name": "Safwan",
        "salary": 30000,
        "department": "IT"
    }


def test_employee_name():

    employee = create_employee(101, "Safwan", 30000)

    assert employee["name"] == "Safwan"


def test_annual_salary():

    result = calculate_annual_salary(30000)

    assert result == 360000


def test_negative_salary():

    with pytest.raises(ValueError):
        create_employee(101, "Safwan", -30000)


def test_zero_salary():

    with pytest.raises(ValueError):
        create_employee(101, "Safwan", 0)


def test_empty_department():

    with pytest.raises(ValueError):
        create_employee(101, "Safwan", 30000, "   ")
