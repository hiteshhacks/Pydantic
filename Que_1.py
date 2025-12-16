# ❓ Question 1
# Create a Pydantic model AgentInput with:
# query → required string (min length 5)
# max_tokens → integer ≥ 50
# temperature → float between 0 and 1
# tags → list of strings (optional)
# Add a model validator that ensures:
# If temperature > 0.7, then max_tokens must be ≥ 200

from pydantic import BaseModel,Field,model_validator
from typing import List,Optional

class AgentInput(BaseModel):
    query : str = Field(..., min_length=5 )
    max_tokens:int = Field(..., ge=50)
    temperature: float = Field(..., ge=0,le=1)
    tags:Optional[List[str]]=None


    @model_validator(mode='before')
    def inputvalidation(cls,v):
        tem = v.get('temperature')
        token= v.get('max_tokens')
        
        if tem is not None and tem>0.7 and token<=200:
            raise ValueError(
                "If temperature > 0.7, max_tokens must be at least 200"
                )
        return v
    
print("hello")


