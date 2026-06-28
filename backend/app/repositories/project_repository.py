from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import Project, ProjectStatus
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectRepository:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db

    async def create(self, data: ProjectCreate) -> Project:
        project = Project(**data.model_dump())
        self._db.add(project)
        await self._db.flush()
        await self._db.refresh(project)
        return project

    async def get_by_id(self, project_id: int) -> Project | None:
        result = await self._db.execute(select(Project).where(Project.id == project_id))
        return result.scalar_one_or_none()

    async def list(
        self,
        *,
        status: ProjectStatus | None = None,
        search: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[Project], int]:
        query = select(Project)

        if status is not None:
            query = query.where(Project.status == status)
        if search:
            query = query.where(Project.name.ilike(f"%{search}%"))

        count_query = select(func.count()).select_from(query.subquery())
        total_result = await self._db.execute(count_query)
        total = total_result.scalar_one()

        offset = (page - 1) * page_size
        query = query.order_by(Project.created_at.desc())
        query = query.offset(offset).limit(page_size)

        result = await self._db.execute(query)
        return list(result.scalars().all()), total

    async def update(self, project_id: int, data: ProjectUpdate) -> Project | None:
        project = await self.get_by_id(project_id)
        if project is None:
            return None
        for field, value in data.model_dump(exclude_unset=True).items():
            setattr(project, field, value)
        await self._db.flush()
        await self._db.refresh(project)
        return project

    async def delete(self, project_id: int) -> bool:
        project = await self.get_by_id(project_id)
        if project is None:
            return False
        await self._db.delete(project)
        await self._db.flush()
        return True
