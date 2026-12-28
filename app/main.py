from fastapi import FastAPI

from app.routers.employees import router as employee_router

app = FastAPI(
    title="Employee Management API",
    description="Employee management and department reporting system",
    version="1.0.0"
)

app.include_router(employee_router)


@app.get("/")
def home():
    return {"message": "Employee Management API is running"}