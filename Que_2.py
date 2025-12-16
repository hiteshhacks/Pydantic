# ❓ Question 2
# Create a Pydantic model UserProfile with:
# first_name → string
# last_name → string
# age → integer ≥ 18
# Add a computed property full_name that:
# Combines first name and last name
# Appears in serialized output

from pydantic import BaseModel, computed_field,Field

class UserProfile(BaseModel):
    first_name: str
    last_name:str
    age:int = Field(..., ge=18)

    @computed_field
    @property
    def fullname(self)->str:
        return f"{self.first_name} {self.last_name}"
    

input_field = {'first_name':"Hitesh",'last_name':"Parate",'age':19}
user=UserProfile(**input_field)
print(user)