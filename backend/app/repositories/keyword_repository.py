from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.keyword import Keyword, KeywordIntent, KeywordStatus
from app.schemas.keyword import KeywordCreate, KeywordUpdate


class KeywordRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def create(self, data: KeywordCreate) -> Keyword:
        keyword = Keyword(**data.model_dump())
        self._db.add(keyword)
        await self._db.flush()
        await self._db.refresh(keyword)
        return keyword

    async def bulk_create(self, items: list[KeywordCreate]) -> list[Keyword]:
        keywords = [Keyword(**item.model_dump()) for item in items]
        self._db.add_all(keywords)
        await self._db.flush()
        for kw in keywords:
            await self._db.refresh(kw)
        return keywords

    async def get_by_id(self, keyword_id: int) -> Keyword | None:
        result = await self._db.execute(select(Keyword).where(Keyword.id == keyword_id))
        return result.scalar_one_or_none()

    async def get_by_project(
        self,
        project_id: int,
        *,
        status: KeywordStatus | None = None,
        intent: KeywordIntent | None = None,
        search: str | None = None,
        page: int = 1,
        page_size: int = 50,
    ) -> tuple[list[Keyword], int]:
        query = select(Keyword).where(Keyword.project_id == project_id)

        if status is not None:
            query = query.where(Keyword.status == status)
        if intent is not None:
            query = query.where(Keyword.intent == intent)
        if search:
            query = query.where(Keyword.keyword.ilike(f"%{search}%"))

        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self._db.execute(count_query)
        total = total_result.scalar_one()

        offset = (page - 1) * page_size
        query = query.order_by(Keyword.relevance_score.desc().nullslast(), Keyword.created_at.desc())
        query = query.offset(offset).limit(page_size)

        result = await self._db.execute(query)
        return result.scalars().all(), total

    async def get_by_discovery_job(self, job_id: int) -> list[Keyword]:
        result = await self._db.execute(
            select(Keyword).where(Keyword.discovery_job_id == job_id).order_by(Keyword.relevance_score.desc().nullslast())
        )
        return result.scalars().all()

    async def update(self, keyword_id: int, data: KeywordUpdate) -> Keyword | None:
        keyword = await self.get_by_id(keyword_id)
        if keyword is None:
            return None
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(keyword, field, value)
        await self._db.flush()
        await self._db.refresh(keyword)
        return keyword

    async def delete(self, keyword_id: int) -> bool:
        keyword = await self.get_by_id(keyword_id)
        if keyword is None:
            return False
        await self._db.delete(keyword)
        await self._db.flush()
        return True

    async def exists_in_project(self, project_id: int, keyword_text: str) -> bool:
        result = await self._db.execute(
            select(Keyword).where(
                Keyword.project_id == project_id,
                Keyword.keyword == keyword_text,
            )
        )
        return result.scalar_one_or_none() is not None
