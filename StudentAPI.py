from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class student(BaseModel):

    name:str
    age:int
    address:str

@app.get("/")
def home():
    return "welcome to home"

@app.post("/student")
def create_student(student: student):
    return {
        "student name :": student.name,
        "student age :": student.age,
        "address :":student.address
        }

