from sqlalchemy.orm import Session
from app.models.annotation import Annotation
from app.schemas.label import LabelCreate
from datetime import datetime

def submit_label(db: Session, label_data: LabelCreate):
    annotation = db.query(Annotation).filter(
        Annotation.pair_id == label_data.pair_id,
        Annotation.annotator_id == label_data.annotator_id
    ).first()
    
    if annotation:
        annotation.chosen = label_data.chosen
        annotation.labeled_at = datetime.utcnow()
    else:
        annotation = Annotation(
            pair_id=label_data.pair_id,
            annotator_id=label_data.annotator_id,
            chosen=label_data.chosen,
            labeled_at=datetime.utcnow()
        )
        db.add(annotation)
        
    db.commit()
    return annotation
