from fastapi import APIRouter, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db

router = APIRouter(prefix="/reports", tags=["Reports"])

@router.get("/employee-details")
def get_employee_details(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT * FROM employee_details"))

    return [dict(row) for row in result.mappings().all()]

@router.get("/department-salaries")
def get_department_salary_report(db: Session = Depends(get_db)):
    result = db.execute(text("SELECT * FROM department_salary_report"))

    return [dict(row) for row in result.mappings().all()]