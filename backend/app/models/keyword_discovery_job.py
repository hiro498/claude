import enum

from sqlalchemy import JSON, Column, DateTime, Enum, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class JobStatus(str, enum.Enum):
    pending = "pending"
    running = "running"
    completed = "completed"
    failed = "failed"


class KeywordDiscoveryJob(Base):
    __tablename__ = "keyword_discovery_jobs"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, nullable=False, index=True)
    seed_keywords = Column(JSON, nullable=False)
    language = Column(String(10), default="ja", nullable=False)
    country = Column(String(10), default="JP", nullable=False)
    max_keywords = Column(Integer, default=100, nullable=False)
    status = Column(Enum(JobStatus), default=JobStatus.pending, nullable=False)
    error_message = Column(Text, nullable=True)
    result_summary = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    started_at = Column(DateTime(timezone=True), nullable=True)
    completed_at = Column(DateTime(timezone=True), nullable=True)

    keywords = relationship("Keyword", back_populates="discovery_job")
