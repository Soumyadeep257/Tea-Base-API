from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Tea(BaseModel):
    id:int
    name:str
    origin:str

teas: List[Tea] = []

#decorator setup
@app.get("/")

#method defination
def read_root():
    return {"message" : "Welcome to the Tea base"}

#another decorator
@app.get("/teas")
def get_teas():
    return teas

#using post decorator for addition
@app.post("/teas")
def add_tea(tea : Tea):
    teas.append(tea)
    print("new tea addded succesfully")
    return tea


#using put decorator for updation
#here we need an id where we'll route
@app.put("/teas/{tea_id}")
def update_tea(tea_id:int, updated_tea:Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            print("tea value updated")
            return updated_tea
        
    return{"error" : "tea not found"}
        
#using delete decorator for deletion
#here also need that id for delete
@app.delete("/teas/{tea_id}")
def delete_tea(tea_id :int ):
    for index,tea in enumerate(teas):
        if tea.id == tea_id:
            deleted=teas.pop(index)
            print("deleted was",deleted)
            return deleted
        
    return{"error" : "tea not found"}