from pydantic import BaseModel,computed_field,Field

class Product(BaseModel):
    price:float
    quantity:int

    @computed_field
    @property
    def total_price(self)->float:
        return self.price*self.quantity
    

class Booking(BaseModel):
    user_id :int 
    room:int 
    nights:int=Field(...,ge=1)

    rate_pernight:float

    @computed_field
    @property
    def total(self)->float:
        return self.nights*self.rate_pernight
    

booking = Booking(
    user_id=123,
    room= 456,
    nights=3,
    rate_pernight=1000.00
)

print(booking.total)