from fastapi import FastAPI , status,HTTPException

app = FastAPI()

@app.post("/login")
def login(username: str,password: int ):
    try:
        

    
        if username =="Admin" :
            if password==1234:
                    return {
                        "message":"login successfully"
                    }
            else:
                raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid  password")
        else:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="Invalid username")
            
    except HTTPException as e:
             raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,details="Something went Wrong")
            























    
    # except Exception as e:
    #     raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail="something wrong")
    

        

    #         return {"message":"login successfully"}
    #     else:
    #         return {"message":"Invalid passward !"}
        
    # else: 
    #     return {"message":"Invalid Username !"}
        




# from fastapi import FastAPI, HTTPException, status

# app = FastAPI()

# @app.post("/login")
# def login(username: str, password: int):
#     try:
#         x=10/0
#         if username == "Admin":
#             if password == 1234:
#                 return {
#                     "message": "Login successful"
#                 }
#             else:
#                 raise HTTPException(
#                     status_code=status.HTTP_401_UNAUTHORIZED,
#                     detail="Invalid password"
#                 )
#         else:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid username"
#             )

#     except HTTPException:
#         raise

#     except Exception :
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Something went wrong ")

        
    