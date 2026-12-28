
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models import Employee, Department
from sqlalchemy import text

router = APIRouter(prefix="/reports", tags=["Reports"])


# Existing SQL View: Employee Details
@router.get("/employee-details")
def get_employee_details(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT * FROM employee_details"))
    return [dict(row) for row in result.mappings().all()]


# Existing SQL View: Department Salary Report
@router.get("/department-salaries")
def get_department_salary_report(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT * FROM department_salary_report"))
    return [dict(row) for row in result.mappings().all()]


# INNER JOIN: Employees with matching departments
@router.get("/employee-details-join")
def get_employee_details_join(db: Session = Depends(get_db)):
    results = db.query(Employee, Department).join(
        Department,
        Employee.department_id == Department.department_id
    ).all()

    return [
        {
            "employee_id": employee.employee_id,
            "employee_name": employee.employee_name,
            "email": employee.email,
            "salary": employee.salary,
            "department_name": department.department_name
        }
        for employee, department in results
    ]


# LEFT OUTER JOIN: All departments and matching employees
@router.get("/department-employees-left-join")
def get_department_employees_left_join(
    db: Session = Depends(get_db)
):
    results = db.query(Department, Employee).outerjoin(
        Employee,
        Department.department_id == Employee.department_id
    ).all()

    return [
        {
            "department_id": department.department_id,
            "department_name": department.department_name,
            "employee_id": employee.employee_id if employee else None,
            "employee_name": employee.employee_name if employee else None,
            "salary": employee.salary if employee else None
        }
        for department, employee in results
    ]


# RIGHT OUTER JOIN equivalent:
# All departments and matching employees
@router.get("/department-employees-right-join")
def get_department_employees_right_join(
    db: Session = Depends(get_db)
):
    results = db.query(Employee, Department).select_from(
        Department
    ).outerjoin(
        Employee,
        Department.department_id == Employee.department_id
    ).all()

    return [
        {
            "department_id": department.department_id,
            "department_name": department.department_name,
            "employee_id": employee.employee_id if employee else None,
            "employee_name": employee.employee_name if employee else None,
            "salary": employee.salary if employee else None
        }
        for employee, department in results
    ]

@router.get("/employee-departments-full-join")
def get_employee_departments_full_join(
    db: Session = Depends(get_db)
):
    results = db.query(Department, Employee).select_from(
        Department
    ).join(
        Employee,
        Department.department_id == Employee.department_id,
        full=True
    ).all()

    return [
        {
            "department_id": department.department_id if department else None,
            "department_name": department.department_name if department else None,
            "employee_id": employee.employee_id if employee else None,
            "employee_name": employee.employee_name if employee else None,
            "salary": employee.salary if employee else None
        }
        for department, employee in results
    ]