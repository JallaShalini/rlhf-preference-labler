from pydantic import BaseModel
from typing import Dict, Any

class ExportMetadata(BaseModel):
    category: str
    annotator_id: str

class ExportRow(BaseModel):
    prompt: str
    chosen: str
    rejected: str
    metadata: ExportMetadata
