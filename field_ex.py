from pydantic import BaseModel
from typing import List, Dict, Optional

class Cart(BaseModel):
    user_id: int
    items: List[str]
    quantities:Dict[str, int]


cart_data ={
    "user_id":123,
    "items": ['laptop','mouse','keybord'],
    "quantities":{'laptop':1, 'mouse':2, 'keybord':3}
}

cart = Cart(**cart_data)


class Blogpost(BaseModel):
    title:str
    content:str
    image_url:Optional[str]=None

