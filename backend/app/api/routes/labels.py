from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.label import LabelCreate
from app.services import label_service

router = APIRouter(prefix="/labels")

@router.post("", status_code=status.HTTP_201_CREATED)
def submit_label(label: LabelCreate, db: Session = Depends(get_db)):
    label_service.submit_label(db, label)
    return {"message": "Label submitted successfully"}
