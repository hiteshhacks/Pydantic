from typing import List,Optional
from pydantic import BaseModel

class Address(BaseModel):
    street:str
    city:str
    postal_code:str


class User(BaseModel):
    id:int
    name:str
    address:Address


address=Address(
    street="123aiofhb",
    city="nagpur",
    postal_code="1324"
)

 


# nested exmaple 

user_data ={
    "id":1,
    "name":"hitesh",
    "address":{
        "street":"bauodv",
        "city":"paris",
        "postal_code":"28437"
    }
}

user=User(**user_data)
print(user)