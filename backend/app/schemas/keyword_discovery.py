from datetime import datetime

from pydantic import BaseModel, Field

from app.models.keyword_discovery_job import JobStatus
from app.schemas.keyword import KeywordResponse


class KeywordDiscoveryJobCreate(BaseModel):
    project_id: int
    seed_keywords: list[str] = Field(..., min_length=1)
    language: str = Field("ja", min_length=2, max_length=10)
    country: str = Field("JP", min_length=2, max_length=10)
    max_keywords: int = Field(100, ge=10, le=500)


class KeywordDiscoveryJobResponse(BaseModel):
    id: int
    project_id: int
    seed_keywords: list[str]
    language: str
    country: str
    max_keywords: int
    status: JobStatus
    error_message: str | None
    result_summary: dict | None
    created_at: datetime
    started_at: datetime | None
    completed_at: datetime | None

    model_config = {"from_attributes": True}


class KeywordDiscoveryJobDetailResponse(KeywordDiscoveryJobResponse):
    keywords: list[KeywordResponse] = []


class KeywordDiscoveryJobListResponse(BaseModel):
    items: list[KeywordDiscoveryJobResponse]
    total: int


class DiscoveredKeywordItem(BaseModel):
    keyword: str
    intent: str
    relevance_score: float
    search_volume_estimate: int | None
    cpc_estimate: float | None
    difficulty_estimate: float | None
    notes: str | None
