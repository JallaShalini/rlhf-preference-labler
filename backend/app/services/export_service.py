from sqlalchemy.orm import Session
from app.models.annotation import Annotation
from app.models.prompt_pair import PromptPair
from app.schemas.export import ExportRow, ExportMetadata
from typing import Optional

def export_labels(db: Session, category: Optional[str] = None):
    query = db.query(Annotation, PromptPair).join(PromptPair)
    query = query.filter(Annotation.chosen.in_(["A", "B"]))
    
    if category:
        query = query.filter(PromptPair.category == category)
        
    for annotation, pair in query.yield_per(100):
        if annotation.chosen == "A":
            chosen_text = pair.response_a
            rejected_text = pair.response_b
        elif annotation.chosen == "B":
            chosen_text = pair.response_b
            rejected_text = pair.response_a
        else:
            continue
            
        yield ExportRow(
            prompt=pair.prompt,
            chosen=chosen_text,
            rejected=rejected_text,
            metadata=ExportMetadata(
                category=pair.category,
                annotator_id=annotation.annotator_id
            )
        )
