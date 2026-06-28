from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.db.base import Base


class KeywordGroup(Base):
    __tablename__ = "keyword_groups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    project_id = Column(Integer, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), onupdate=func.now(), nullable=True)

    items = relationship("KeywordGroupItem", back_populates="group", cascade="all, delete-orphan")


class KeywordGroupItem(Base):
    __tablename__ = "keyword_group_items"

    id = Column(Integer, primary_key=True, index=True)
    keyword_group_id = Column(Integer, ForeignKey("keyword_groups.id"), nullable=False)
    keyword_id = Column(Integer, ForeignKey("keywords.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    group = relationship("KeywordGroup", back_populates="items")
    keyword = relationship("Keyword", back_populates="group_items")
