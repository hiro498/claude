from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.keyword_group_repository import KeywordGroupRepository
from app.repositories.keyword_repository import KeywordRepository
from app.schemas.keyword_group import (
    KeywordGroupCreate,
    KeywordGroupListResponse,
    KeywordGroupResponse,
    KeywordGroupUpdate,
)


class KeywordGroupService:
    def __init__(self, db: AsyncSession) -> None:
        self._group_repo = KeywordGroupRepository(db)
        self._keyword_repo = KeywordRepository(db)

    async def create(self, data: KeywordGroupCreate) -> KeywordGroupResponse:
        group = await self._group_repo.create(data)
        return KeywordGroupResponse.model_validate(group)

    async def get_by_id(self, group_id: int) -> KeywordGroupResponse:
        group = await self._group_repo.get_by_id(group_id)
        if group is None:
            raise HTTPException(status_code=404, detail="Keyword group not found")
        return KeywordGroupResponse.model_validate(group)

    async def list_by_project(self, project_id: int) -> KeywordGroupListResponse:
        groups, total = await self._group_repo.get_by_project(project_id)
        return KeywordGroupListResponse(
            items=[KeywordGroupResponse.model_validate(g) for g in groups],
            total=total,
        )

    async def update(self, group_id: int, data: KeywordGroupUpdate) -> KeywordGroupResponse:
        group = await self._group_repo.update(group_id, data)
        if group is None:
            raise HTTPException(status_code=404, detail="Keyword group not found")
        return KeywordGroupResponse.model_validate(group)

    async def delete(self, group_id: int) -> None:
        deleted = await self._group_repo.delete(group_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Keyword group not found")

    async def add_keyword(self, group_id: int, keyword_id: int) -> KeywordGroupResponse:
        group = await self._group_repo.get_by_id(group_id)
        if group is None:
            raise HTTPException(status_code=404, detail="Keyword group not found")

        keyword = await self._keyword_repo.get_by_id(keyword_id)
        if keyword is None:
            raise HTTPException(status_code=404, detail="Keyword not found")

        await self._group_repo.add_keyword(group_id, keyword_id)
        updated = await self._group_repo.get_by_id(group_id)
        return KeywordGroupResponse.model_validate(updated)

    async def remove_keyword(self, group_id: int, keyword_id: int) -> KeywordGroupResponse:
        group = await self._group_repo.get_by_id(group_id)
        if group is None:
            raise HTTPException(status_code=404, detail="Keyword group not found")

        removed = await self._group_repo.remove_keyword(group_id, keyword_id)
        if not removed:
            raise HTTPException(status_code=404, detail="Keyword not in this group")

        updated = await self._group_repo.get_by_id(group_id)
        return KeywordGroupResponse.model_validate(updated)
