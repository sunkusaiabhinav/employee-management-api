
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Employee Management API")

# Temporary in-memory storage
employees = []

# Employee request model
class Employee(BaseModel):
    id: int
    name: str
    department: str
    salary: float


@app.get("/")
def home():
    return {"message": "Employee Management API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/employees")
def create_employee(employee: Employee):

    if any(emp["id"] == employee.id for emp in employees):
        raise HTTPException(
            status_code=400,
            detail="Employee already exists"
        )

    employees.append(employee.model_dump())

    return {
        "message": "Employee created successfully",
        "employee": employee
    }


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
