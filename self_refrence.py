from typing import List,Optional
from pydantic import BaseModel

class Comment(BaseModel):
    id:int
    content:str
    replies:Optional[List['Comment']]=None


Comment.model_rebuild()


comment=Comment(
    id=1,
    content="nalihvfoad",
    replies=[
        Comment(id=2,content="casfgtrheesf"),#reply is none by default 
        Comment(id=3,content="casfgtrheesf"),

    ]
)