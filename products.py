# from fastapi import FastAPI , Path , status , HTTPException
# from pydantic import BaseModel
# from productlist import products


# app=FastAPI()
# class Product(BaseModel):
#     # id:int
#     name:str
#     price:int


# @app.get("/")
# def home():
#     return {"message":"welcome"}

# @app.get("/products")
# def get_products():
#     return {
        
#         "message ":"list of products",
#         "products":products
#     }
# @app.get("/products/{product_id}",status_code=status.HTTP_200_OK)
# def get_prodict_by_product_id(product_id :int = Path(..., description="the id of product")):

#     try:
#         for product in products:
#             if product["id"]==product_id:
#                     return product
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, details="product not found")
        
#     except HTTPException as e:
#          raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=str(e))
    



# @app.post("/products/{product_id}", status_code=status.HTTP_201_CREATED)
# def create_product(product_id: int = Path(..., description="Type only integer value"),product: Product=None):    
#      for p in products:
#         if p["id"] == product_id:

#             raise HTTPException(
#                 status_code=status.HTTP_409_CONFLICT,
#                 detail="Product ID already exists."
#             )

#         new_product = product.model_dump()
#         new_product["id"] = product_id

#         products.append(new_product)
#         # new_product["id"] = product_id

#         # products.append(new_product)
#         return {
#         "message": "Product added successfully",
#         "product": new_product
            
#         }
    

from fastapi import FastAPI,status,Path,HTTPException,Query
from pydantic import BaseModel
from mockdata import products
from typing import Optional


app = FastAPI()

class Product(BaseModel):
    id: int
    name: str
    # price: float
    price: int
    category: str
    # price: int


class updateproduct(BaseModel):
    id:Optional[int]=None
    name:Optional[str]=None
    price:Optional[int]=None
    quantity:Optional[int]=None


@app.get("/welcome", status_code=status.HTTP_200_OK) 
def home():
    return {"message": "welcome to home"}

@app.get("/products")
def get_products():
    return {
        "message": "List of products",
        "products": products
    }

@app.get("/products/{product_name}/{product_id}", status_code=status.HTTP_200_OK)
def get_product_by_id_and_name(product_id: int = Path(..., description="ID of the product to retrieve",le=10),
                     product__name: str = Query(..., description="product name to search")):
# def get_product_by_id(product_id: int = Path(..., description="ID of the product to retrieve"),name: str = Query(None)):

    try:

        for product in products:
            print("hello from for loop")
            if product["id"] == product_id:
                print("hello")
                return product
            

        for product in products:
            if product["name"].lower()==product__name.lower():
                return product
            

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))   


@app.post("/products",status_code=status.HTTP_201_CREATED)
def create_product(product_id: Product):
   
   for p in products:
       if p["id"]==product_id:
           raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Product id is already existing")
    
   products.append(product_id.model_dump())
   
   return{
       "message": "product has been added successfully",
       "product": product_id
   }

@app.get("/products/category/price/{category}")  
def get_products(type__category: str,price:int):
    # if category is None:
    #     return products

    result=[] 
    
    for product in products:
        if (product["category"].lower() == type__category.lower() and product["price"]<=price):
                # return product
            # result.append(product)

            
                    result.append(product)

    if not result:

        raise HTTPException(status_code=404,detail="Category Not Found")
        
    return result


@app.put("/products/{product_id}")
def update_product(product_id:int, updated_product:updateproduct):
    
    for product in products:
        if product["id"]==product_id:

            if updated_product.name is not None:
                product["name"]=updated_product.name
            
            if updated_product.price is not None:
                product["price"]=updated_product.price
            
            if updated_product.quantity is not None:
                product["quantity"]=updated_product.quantity

            return {
                "message":"Product updated successfully",
                "product": product
            }

    raise HTTPException(
        status_code=404,
        detail="given detail not found"
    )



@app.delete("/product/{product_id}")
def delete_product(product_id:int):
    for product in products:

        if product["id"]== product_id:
            products.remove(product)

            return{
                "message":"product has been removed successfully",  
            }
    raise HTTPException(
        status_code=404,
        detail="given id not found"
    )



                        




  