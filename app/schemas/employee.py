from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeResponse(BaseModel):
    employee_id: int
    employee_name: str
    email: EmailStr
    salary: Decimal
    department_id: int

    model_config = ConfigDict(from_attributes=True)

class EmployeeCreate(BaseModel):
    employee_name: str
    email: EmailStr
    salary: Decimal
    department_id: int