from pydantic import BaseModel,field_validator,model_validator
from datetime import datetime

class Person(BaseModel):
    first_name: str
    last_name:str

    @field_validator('first_name','last_name')
    def capitalname(cls,v):
        if not v.istitle():
            raise ValueError('name must capital')
        return v
    

class User(BaseModel):
    email:str

    @field_validator
    def normalize_mail(cls,v):
        return v.lower().strip()
    

class Produst(BaseModel):
    price:str

    @field_validator('price',mode="before")

    def perprice(cls,v):
        if isinstance(v,str):
            return float(v.replace('$',''))
        return v
    
class Daterange(BaseModel):
    start_date:datetime
    end_date:datetime


    @model_validator(mode="after")
    def validate(cls,val):
        if val.start_date>=val.end_date:
            raise ValueError("invalid date")
        return val