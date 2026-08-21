from pydantic import BaseModel, Field

class LabelCreate(BaseModel):
    pair_id: int
    annotator_id: str
    chosen: str = Field(..., pattern="^(A|B|tie|skip)$")
