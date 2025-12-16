from pydantic import BaseModel

class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool = True


product1 = Product(id = 1 , name='laptop', price='99.99',in_stock=True)
product2 = Product(id = 2 , name='mobile', price='199.99',in_stock=True)
product3= Product(id = 3 , name='computer', price='1199.99',in_stock=False)