from pydantic import BaseModel,field_validator,model_validator

class User(BaseModel):
    name:str

    @field_validator('name')
    def name_length(cls,v):     #  v vlause getting validated    cls = class parameter 
        if len(v)<4:
            raise ValueError("user name invalid")
        return v
    


class Signup(BaseModel):
    password:str
    confirm_password:str


    @model_validator(mode="after")
    def password_matched(cls,val):      # val can access all the values i.e password and confirm_password 
        if val.password != val.confirm_password:
            raise ValueError('password incorrect')
        return val