from fastapi import FastAPI

app=FastAPI()

@app.get("/") 
def home():
    nums=[10,20,30,50,40,70]
    average=sum(nums) / len(nums)
    minimum=min(nums)
    maximum=max(nums)
    even_no=[]
    odd_no=[]
    for i in nums:
        if i % 2 == 0:
            even_no.append(i)
        else:
            odd_no.append(i)

    ascending=sorted(nums)
    descending=sorted(nums,reverse=True)
    return {
        "numbers in list ":nums,
        "average of numbers :":average,
        "minimum number is :":minimum,
        "maximum number is :":maximum,
        "even numbers are :":even_no,
        "odd numbers are :":odd_no,
        "numbers in ascending order :":ascending,
        "numbers in descending order :":descending }















    