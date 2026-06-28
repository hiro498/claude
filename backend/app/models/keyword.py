import enum

from sqlalchemy import Column, DateTime, Enum, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class KeywordIntent(str, enum.Enum):
    informational = "informational"
    navigational = "navigational"
    transactional = "transactional"
    commercial = "commercial"
    unknown = "unknown"


class KeywordStatus(str, enum.Enum):
    active = "active"
    archived = "archived"
    pending = "pending"


class Keyword(Base):
    __tablename__ = "keywords"

    id = Column(Integer, primary_key=True, index=True)
    keyword = Column(String(500), nullable=False, index=True)
    search_volume = Column(Integer, nullable=True)
    cpc = Column(Float, nullable=True)
    competition = Column(Float, nullable=True)
    difficulty = Column(Float, nullable=True)
    relevance_score = Column(Float, nullable=True)
    intent = Column(Enum(KeywordIntent), default=KeywordIntent.unknown, nullable=False)
    source = Column(String(100), nullable=True)
    notes = Column(Text, nullable=True)
    status = Column(Enum(KeywordStatus), default=KeywordStatus.active, nullable=False)
    project_id = Column(Integer, nullable=False, index=True)
    discovery_job_id = Column(Integer, ForeignKey("keyword_discovery_jobs.id"), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)

    group_items = relationship("KeywordGroupItem", back_populates="keyword", cascade="all, delete-orphan")
    discovery_job = relationship("KeywordDiscoveryJob", back_populates="keywords")
