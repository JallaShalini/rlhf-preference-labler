from pydantic import BaseModel
from typing import Dict

class AnalyticsResponse(BaseModel):
    total_labels: int
    label_distribution: Dict[str, int]
    agreement_rate: float
