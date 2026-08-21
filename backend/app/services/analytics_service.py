from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.annotation import Annotation
from app.schemas.analytics import AnalyticsResponse
from app.utils.agreement import calculate_agreement_rate
from collections import defaultdict

def get_analytics(db: Session) -> AnalyticsResponse:
    annotations = db.query(Annotation).filter(Annotation.chosen != None).all()
    
    total_labels = len(annotations)
    label_distribution = {"A": 0, "B": 0, "tie": 0, "skip": 0}
    
    pair_labels = defaultdict(list)
    
    for ann in annotations:
        if ann.chosen in label_distribution:
            label_distribution[ann.chosen] += 1
        else:
            label_distribution[ann.chosen] = 1
            
        pair_labels[ann.pair_id].append(ann.chosen)
        
    agreement_rate = calculate_agreement_rate(list(pair_labels.values()))
    
    return AnalyticsResponse(
        total_labels=total_labels,
        label_distribution=label_distribution,
        agreement_rate=agreement_rate
    )
