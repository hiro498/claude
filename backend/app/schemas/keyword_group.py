from datetime import datetime

from pydantic import BaseModel, Field

from app.schemas.keyword import KeywordResponse


class KeywordGroupBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    project_id: int


class KeywordGroupCreate(KeywordGroupBase):
    pass


class KeywordGroupUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = None


class KeywordGroupItemCreate(BaseModel):
    keyword_id: int


class KeywordGroupItemResponse(BaseModel):
    id: int
    keyword_group_id: int
    keyword_id: int
    keyword: KeywordResponse
    created_at: datetime

    model_config = {"from_attributes": True}


class KeywordGroupResponse(KeywordGroupBase):
    id: int
    created_at: datetime
    updated_at: datetime | None
    items: list[KeywordGroupItemResponse] = []

    model_config = {"from_attributes": True}


class KeywordGroupListResponse(BaseModel):
    items: list[KeywordGroupResponse]
    total: int
