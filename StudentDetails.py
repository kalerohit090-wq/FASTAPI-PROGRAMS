# 1. Student API

# Requirements:

# POST /student → Add name, age, and course.
# Store the data in a dictionary or list.
# GET /student → Display all student details.



from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class student(BaseModel):
    name : str
    age : int
    course :str

students={}


@app.post("/")
def Add_student(std:student):
    # name=std["name"]=name
    # age=std["Age"]=age
    # course=std["course"]=course



    students["student name :"]=std.name
    students["student Age :"]=std.age
    students["course Name :"]=std.course


    return {"message":"student added successfully..."}


@app.get("/student")
def display():
    return students
