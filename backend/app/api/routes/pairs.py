from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.pair import PairResponse
from app.services import pair_service

router = APIRouter(prefix="/pairs")

@router.get("/next", response_model=PairResponse)
def get_next_pair(annotator_id: str = Query(...), db: Session = Depends(get_db)):
    pair = pair_service.get_next_pair(db, annotator_id)
    if not pair:
        raise HTTPException(status_code=404, detail="No more UNLABELED pairs available for this annotator.")
    return pair
