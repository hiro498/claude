from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.keyword_group import KeywordGroup, KeywordGroupItem
from app.schemas.keyword_group import KeywordGroupCreate, KeywordGroupUpdate


class KeywordGroupRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def create(self, data: KeywordGroupCreate) -> KeywordGroup:
        group = KeywordGroup(**data.model_dump())
        self._db.add(group)
        await self._db.flush()
        await self._db.refresh(group)
        return group

    async def get_by_id(self, group_id: int) -> KeywordGroup | None:
        result = await self._db.execute(
            select(KeywordGroup)
            .options(selectinload(KeywordGroup.items).selectinload(KeywordGroupItem.keyword))
            .where(KeywordGroup.id == group_id)
        )
        return result.scalar_one_or_none()

    async def get_by_project(self, project_id: int) -> tuple[list[KeywordGroup], int]:
        query = (
            select(KeywordGroup)
            .options(selectinload(KeywordGroup.items).selectinload(KeywordGroupItem.keyword))
            .where(KeywordGroup.project_id == project_id)
        )
        count_result = await self._db.execute(
            select(func.count()).where(KeywordGroup.project_id == project_id)
        )
        total = count_result.scalar_one()
        result = await self._db.execute(query.order_by(KeywordGroup.created_at.desc()))
        return result.scalars().all(), total

    async def update(self, group_id: int, data: KeywordGroupUpdate) -> KeywordGroup | None:
        group = await self.get_by_id(group_id)
        if group is None:
            return None
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(group, field, value)
        await self._db.flush()
        await self._db.refresh(group)
        return group

    async def delete(self, group_id: int) -> bool:
        group = await self.get_by_id(group_id)
        if group is None:
            return False
        await self._db.delete(group)
        await self._db.flush()
        return True

    async def add_keyword(self, group_id: int, keyword_id: int) -> KeywordGroupItem | None:
        existing = await self._db.execute(
            select(KeywordGroupItem).where(
                KeywordGroupItem.keyword_group_id == group_id,
                KeywordGroupItem.keyword_id == keyword_id,
            )
        )
        if existing.scalar_one_or_none():
            return None
        item = KeywordGroupItem(keyword_group_id=group_id, keyword_id=keyword_id)
        self._db.add(item)
        await self._db.flush()
        await self._db.refresh(item)
        return item

    async def remove_keyword(self, group_id: int, keyword_id: int) -> bool:
        result = await self._db.execute(
            select(KeywordGroupItem).where(
                KeywordGroupItem.keyword_group_id == group_id,
                KeywordGroupItem.keyword_id == keyword_id,
            )
        )
        item = result.scalar_one_or_none()
        if item is None:
            return False
        await self._db.delete(item)
        await self._db.flush()
        return True
