from pydantic import BaseModel
from typing import List,Optional,Union

class Address(BaseModel):
    street:str
    city:str
    postal_code:str



class Company(BaseModel):
    name:str
    add:Optional[Address]=None


class employee(BaseModel):
    name:str
    company:Optional[Company]=None


class Text(BaseModel):
    type:str='text'
    content:str


class Image(BaseModel):
    type:str='image'
    url:str


class Article(BaseModel):
    title:str
    section:List[Union[Text,Image]]