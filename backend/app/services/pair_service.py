from sqlalchemy.orm import Session
from app.models.prompt_pair import PromptPair
from app.models.annotation import Annotation

def get_next_pair(db: Session, annotator_id: str):
    # Find all pair_ids that this annotator has already labeled
    annotated_subquery = db.query(Annotation.pair_id).filter(Annotation.annotator_id == annotator_id).subquery()
    
    # Find a pair that is not in the subquery
    pair = db.query(PromptPair).filter(PromptPair.id.not_in(annotated_subquery)).first()
    return pair
