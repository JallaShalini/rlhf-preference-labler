from pydantic import BaseModel

class PairResponse(BaseModel):
    id: int
    prompt: str
    response_a: str
    response_b: str
    
    class Config:
        from_attributes = True
