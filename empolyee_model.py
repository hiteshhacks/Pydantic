from typing import Optional
from pydantic import BaseModel, Field

class Employee(BaseModel):
    id:int 
    name:str = Field(
        ...,
        min_length=3,
        max_length=50,
        
        description="empolyee name",
        examples='Hitesh Parate'
    )
    department: Optional[str]='general'
    salary:float = Field(
        ...,
        ge=10000,
        le=100000,
        description="Annual Salary in USD"
    )
    age:int = Field(
        ...,
        ge=0,
        le=50,
        description="agr in number"
    )