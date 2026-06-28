import math

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import ProjectStatus
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectListResponse, ProjectResponse, ProjectUpdate


class ProjectService:
    def __init__(self, db: AsyncSession) -> None:
        self._repo = ProjectRepository(db)

    async def create(self, data: ProjectCreate) -> ProjectResponse:
        project = await self._repo.create(data)
        return ProjectResponse.model_validate(project)

    async def get_by_id(self, project_id: int) -> ProjectResponse:
        project = await self._repo.get_by_id(project_id)
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found")
        return ProjectResponse.model_validate(project)

    async def list(
        self,
        status: ProjectStatus | None = None,
        search: str | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> ProjectListResponse:
        projects, total = await self._repo.list(
            status=status, search=search, page=page, page_size=page_size
        )
        total_pages = math.ceil(total / page_size) if total > 0 else 1
        return ProjectListResponse(
            items=[ProjectResponse.model_validate(p) for p in projects],
            total=total,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
        )

    async def update(self, project_id: int, data: ProjectUpdate) -> ProjectResponse:
        project = await self._repo.update(project_id, data)
        if project is None:
            raise HTTPException(status_code=404, detail="Project not found")
        return ProjectResponse.model_validate(project)

    async def delete(self, project_id: int) -> None:
        deleted = await self._repo.delete(project_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Project not found")
