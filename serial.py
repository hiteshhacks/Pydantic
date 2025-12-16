from pydantic import BaseModel,ConfigDict
from typing import List
from datetime import datetime


class Address(BaseModel):
    street:str
    city:str
    pincode:str



class User(BaseModel):
    id:int
    name:str
    email:str
    is_active:bool=True
    created:datetime
    addree:Address
    tags:List[str]=[]


    model_config=ConfigDict(
         json_encoders={datetime: lambda v: v.strftime('%d-%m-%Y %H-%M-%S')}
    )
user = User(
    id=1,
    name="naspdjbv",
    email="jcpnas@ajcnp",
    created=datetime(2025,12,16,12,50)
    
)


