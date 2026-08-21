from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.models.base import Base

class Annotation(Base):
    __tablename__ = "annotations"

    id = Column(Integer, primary_key=True, index=True)
    pair_id = Column(Integer, ForeignKey("prompt_pairs.id"), nullable=False, index=True)
    annotator_id = Column(String(255), nullable=False, index=True)
    chosen = Column(String(50), nullable=True, index=True)
    labeled_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    pair = relationship("PromptPair", backref="annotations")
