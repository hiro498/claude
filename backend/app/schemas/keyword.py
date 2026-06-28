from datetime import datetime

from pydantic import BaseModel, Field

from app.models.keyword import KeywordIntent, KeywordStatus


class KeywordBase(BaseModel):
    keyword: str = Field(..., min_length=1, max_length=500)
    search_volume: int | None = None
    cpc: float | None = None
    competition: float | None = Field(None, ge=0.0, le=1.0)
    difficulty: float | None = Field(None, ge=0.0, le=100.0)
    relevance_score: float | None = Field(None, ge=0.0, le=1.0)
    intent: KeywordIntent = KeywordIntent.unknown
    source: str | None = None
    notes: str | None = None
    status: KeywordStatus = KeywordStatus.active
    project_id: int


class KeywordCreate(KeywordBase):
    discovery_job_id: int | None = None


class KeywordUpdate(BaseModel):
    keyword: str | None = Field(None, min_length=1, max_length=500)
    search_volume: int | None = None
    cpc: float | None = None
    competition: float | None = Field(None, ge=0.0, le=1.0)
    difficulty: float | None = Field(None, ge=0.0, le=100.0)
    relevance_score: float | None = Field(None, ge=0.0, le=1.0)
    intent: KeywordIntent | None = None
    source: str | None = None
    notes: str | None = None
    status: KeywordStatus | None = None


class KeywordResponse(KeywordBase):
    id: int
    discovery_job_id: int | None
    created_at: datetime
    updated_at: datetime | None

    model_config = {"from_attributes": True}


class KeywordListResponse(BaseModel):
    items: list[KeywordResponse]
    total: int
    page: int
    page_size: int
    total_pages: int
