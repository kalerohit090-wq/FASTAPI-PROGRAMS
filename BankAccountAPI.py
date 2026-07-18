# Bank Account API

# Requirements:

# POST /account → Accept account_holder and balance.
# If balance is less than 1000, return "Minimum balance required".
# Otherwise, save the account.
# GET /account → Display account details


from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()


accounts=[]

class Account(BaseModel):

    acount_holder : str
    balance : int




@app.post("/")
def add_account(account :Account):

    try:


        if account.balance < 10000:
            return {"message":"minimum balance required"}
        
        account_data={
            "Account holder ":account.acount_holder,
            "balance ":account.balance


        }
        

        accounts.append(account_data)
        


        return {
            "message":"account created successfully",
            "Account data": account_data
        }
    
    except Exception as e:
        return {"error ":str(e)}
    


@app.get("/account")
def display():
    return accounts
    
