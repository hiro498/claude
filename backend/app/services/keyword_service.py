import math

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.keyword import KeywordIntent, KeywordStatus
from app.repositories.keyword_repository import KeywordRepository
from app.schemas.keyword import KeywordCreate, KeywordListResponse, KeywordResponse, KeywordUpdate


class KeywordService:
    def __init__(self, db: AsyncSession) -> None:
        self._repo = KeywordRepository(db)

    async def create(self, data: KeywordCreate) -> KeywordResponse:
        keyword = await self._repo.create(data)
        return KeywordResponse.model_validate(keyword)

    async def get_by_id(self, keyword_id: int) -> KeywordResponse:
        keyword = await self._repo.get_by_id(keyword_id)
        if keyword is None:
            raise HTTPException(status_code=404, detail="Keyword not found")
        return KeywordResponse.model_validate(keyword)

    async def list_by_project(
        self,
        project_id: int,
        status: KeywordStatus | None = None,
        intent: KeywordIntent | None = None,
        search: str | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> KeywordListResponse:
        keywords, total = await self._repo.get_by_project(
            project_id, status=status, intent=intent, search=search, page=page, page_size=page_size
        )
        total_pages = math.ceil(total / page_size) if total > 0 else 1
        return KeywordListResponse(
            items=[KeywordResponse.model_validate(kw) for kw in keywords],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        )

    async def update(self, keyword_id: int, data: KeywordUpdate) -> KeywordResponse:
        keyword = await self._repo.update(keyword_id, data)
        if keyword is None:
            raise HTTPException(status_code=404, detail="Keyword not found")
        return KeywordResponse.model_validate(keyword)

    async def delete(self, keyword_id: int) -> None:
        deleted = await self._repo.delete(keyword_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Keyword not found")
