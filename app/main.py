from fastapi import FastAPI
from app.routers.departments import router as department_router

from app.routers.employees import router as employee_router

app = FastAPI(
    title="Employee Management API",
    description="Employee management and department reporting system",
    version="1.0.0"
)

app.include_router(employee_router)

app.include_router(department_router)

@app.get("/")
def home():
    return {"message": "Employee Management API is running"}

from app.routers.reports import router as reports_router

app.include_router(reports_router)