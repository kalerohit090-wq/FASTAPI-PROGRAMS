# Car API

# Requirements:

# POST /car → Accept brand, model, and price.
# If price is less than or equal to 0, return an error message.
# Otherwise, save the car details.
# GET /car → Display all cars.



from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()
cars=[]
class Car(BaseModel):
    brand:str
    model:str
    price:int
# cars=[]
@app.post("/")
def Add_car(car:Car):
    try:
        if car.price <=0:
            return {"message":"car price must be greater than 0"}
        
        cars_data ={

            "car brand :":car.brand,
            "car model :":car.model,
            "car price :":car.price

        }
        cars.append(cars_data)

        return cars_data

    except Exception as e:
        return {"car not found":str(e)}
   



@app.get("/cars")
def display():
    try:
        return cars
    except Exception as e:
        return {"message ":str(e)}

