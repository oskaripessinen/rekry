from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class JobPosting(Base):
    __tablename__ = "job_postings"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    url = Column(String)
    is_active = Column(Boolean, default=True)
    posted_at = Column(DateTime, default=datetime.now)
    company_id = Column(Integer, ForeignKey("companies.id"))

    company = relationship("Company", back_populates="jobs")
    history = relationship("HistorySnapshot", back_populates="job")