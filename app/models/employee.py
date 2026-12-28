from sqlalchemy import Column, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import relationship

from app.database.connection import Base


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True)
    employee_name = Column(String(100), nullable=False)
    email = Column(String(150), nullable=False, unique=True)
    salary = Column(Numeric(10, 2), nullable=False)
    department_id = Column(
        Integer,
        ForeignKey("departments.department_id"),
        nullable=False
    )

    department = relationship("Department", back_populates="employees")