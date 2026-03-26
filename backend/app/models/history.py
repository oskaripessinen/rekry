from sqlalchemy import Column, Integer, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class HistorySnapshot(Base):
    __tablename__ = "history_snapshots"

    id = Column(Integer, primary_key=True)
    scraped_at = Column(DateTime, default=datetime.utcnow)
    was_active = Column(Boolean)
    job_id = Column(Integer, ForeignKey("job_postings.id"))

    job = relationship("JobPosting", back_populates="history")