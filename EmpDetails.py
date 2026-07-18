from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()


class Employee(BaseModel):
    name : str
    salary:int

employees={}


@app.post("/")
def add_emp(employee : Employee):
    hra=employee.salary *0.20
    total_salary=employee.salary+hra


    employees["name"]=employee.name
    employees["salary"]=employee.salary
    employees["hra salary"]= hra
    employees["total salary "]= total_salary


    return {

        "message ":"employee added successfully"
    }

@app.get("/employee")
def display():

    return employees

