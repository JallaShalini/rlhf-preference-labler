from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from typing import Optional
from app.core.database import get_db
from app.services import export_service
from app.utils.jsonl import generate_jsonl

router = APIRouter(prefix="/export")

@router.get("")
def export_data(category: Optional[str] = Query(None), db: Session = Depends(get_db)):
    rows = export_service.export_labels(db, category=category)
    return StreamingResponse(
        generate_jsonl(rows),
        media_type="application/x-jsonlines",
        headers={"Content-Disposition": 'attachment; filename="labels.jsonl"'}
    )
