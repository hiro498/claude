from datetime import datetime, timezone

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.keyword_discovery_job import JobStatus, KeywordDiscoveryJob
from app.schemas.keyword_discovery import KeywordDiscoveryJobCreate


class KeywordDiscoveryJobRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def create(self, data: KeywordDiscoveryJobCreate) -> KeywordDiscoveryJob:
        job = KeywordDiscoveryJob(**data.model_dump())
        self._db.add(job)
        await self._db.flush()
        await self._db.refresh(job)
        return job

    async def get_by_id(self, job_id: int) -> KeywordDiscoveryJob | None:
        result = await self._db.execute(
            select(KeywordDiscoveryJob).where(KeywordDiscoveryJob.id == job_id)
        )
        return result.scalar_one_or_none()

    async def get_with_keywords(self, job_id: int) -> KeywordDiscoveryJob | None:
        result = await self._db.execute(
            select(KeywordDiscoveryJob)
            .options(selectinload(KeywordDiscoveryJob.keywords))
            .where(KeywordDiscoveryJob.id == job_id)
        )
        return result.scalar_one_or_none()

    async def get_by_project(self, project_id: int) -> tuple[list[KeywordDiscoveryJob], int]:
        count_result = await self._db.execute(
            select(func.count()).where(KeywordDiscoveryJob.project_id == project_id)
        )
        total = count_result.scalar_one()
        result = await self._db.execute(
            select(KeywordDiscoveryJob)
            .where(KeywordDiscoveryJob.project_id == project_id)
            .order_by(KeywordDiscoveryJob.created_at.desc())
        )
        return result.scalars().all(), total

    async def mark_running(self, job_id: int) -> KeywordDiscoveryJob | None:
        job = await self.get_by_id(job_id)
        if job is None:
            return None
        job.status = JobStatus.running
        job.started_at = datetime.now(timezone.utc)
        await self._db.flush()
        await self._db.refresh(job)
        return job

    async def mark_completed(
        self, job_id: int, result_summary: dict
    ) -> KeywordDiscoveryJob | None:
        job = await self.get_by_id(job_id)
        if job is None:
            return None
        job.status = JobStatus.completed
        job.completed_at = datetime.now(timezone.utc)
        job.result_summary = result_summary
        await self._db.flush()
        await self._db.refresh(job)
        return job

    async def mark_failed(self, job_id: int, error_message: str) -> KeywordDiscoveryJob | None:
        job = await self.get_by_id(job_id)
        if job is None:
            return None
        job.status = JobStatus.failed
        job.completed_at = datetime.now(timezone.utc)
        job.error_message = error_message
        await self._db.flush()
        await self._db.refresh(job)
        return job
