from fastapi import FastAPI

app=FastAPI()

@app.get("/HOME")
def roll_no(rollnumber:int):
    return {"rollnumber":rollnumber}

@app.get("/NAME")
def roll_no(name:str):
    return {"name":name}

@app.get("/AGE")
def roll_no(age:int):
    return {"age":age}

@app.get("/ADDRESS")
def roll_no(address:str):
    return {"age":address}


