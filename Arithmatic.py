from fastapi import FastAPI


app=FastAPI()

@app.get("/ADD")
def addition(a:int,b:int):
    return {"addition :":a+b}

@app.get("/SUB")
def addition(a:int,b:int):
    return {"subtraction :":a-b}

@app.get("/MUL")
def addition(a:int,b:int):
    return {"MULTIPLICATION :":a*b}

@app.get("/DIV")
def addition(a:int,b:int):
    return {"DIVISION :":a/b}

