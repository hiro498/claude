import pytest
import pytest_asyncio
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import ProjectStatus
from app.repositories.project_repository import ProjectRepository
from app.schemas.project import ProjectCreate, ProjectUpdate


@pytest.mark.asyncio
async def test_create_project(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    data = ProjectCreate(name="Test Project", description="desc", status=ProjectStatus.DRAFT)
    project = await repo.create(data)

    assert project.id is not None
    assert project.name == "Test Project"
    assert project.description == "desc"
    assert project.status == ProjectStatus.DRAFT
    assert project.created_at is not None


@pytest.mark.asyncio
async def test_get_by_id_found(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    created = await repo.create(ProjectCreate(name="Find Me"))
    found = await repo.get_by_id(created.id)

    assert found is not None
    assert found.id == created.id
    assert found.name == "Find Me"


@pytest.mark.asyncio
async def test_get_by_id_not_found(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    result = await repo.get_by_id(99999)
    assert result is None


@pytest.mark.asyncio
async def test_list_all(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    await repo.create(ProjectCreate(name="Project A", status=ProjectStatus.ACTIVE))
    await repo.create(ProjectCreate(name="Project B", status=ProjectStatus.DRAFT))
    await repo.create(ProjectCreate(name="Project C", status=ProjectStatus.ARCHIVED))

    projects, total = await repo.list()
    assert total == 3
    assert len(projects) == 3


@pytest.mark.asyncio
async def test_list_filter_by_status(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    await repo.create(ProjectCreate(name="Active 1", status=ProjectStatus.ACTIVE))
    await repo.create(ProjectCreate(name="Active 2", status=ProjectStatus.ACTIVE))
    await repo.create(ProjectCreate(name="Draft 1", status=ProjectStatus.DRAFT))

    projects, total = await repo.list(status=ProjectStatus.ACTIVE)
    assert total == 2
    assert all(p.status == ProjectStatus.ACTIVE for p in projects)


@pytest.mark.asyncio
async def test_list_search(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    await repo.create(ProjectCreate(name="Hydra Alpha"))
    await repo.create(ProjectCreate(name="Hydra Beta"))
    await repo.create(ProjectCreate(name="Other Project"))

    projects, total = await repo.list(search="Hydra")
    assert total == 2


@pytest.mark.asyncio
async def test_list_pagination(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    for i in range(5):
        await repo.create(ProjectCreate(name=f"Project {i}"))

    projects, total = await repo.list(page=1, page_size=2)
    assert total == 5
    assert len(projects) == 2

    projects_p2, _ = await repo.list(page=2, page_size=2)
    assert len(projects_p2) == 2


@pytest.mark.asyncio
async def test_update_project(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    project = await repo.create(ProjectCreate(name="Old Name", status=ProjectStatus.DRAFT))

    updated = await repo.update(project.id, ProjectUpdate(name="New Name", status=ProjectStatus.ACTIVE))
    assert updated is not None
    assert updated.name == "New Name"
    assert updated.status == ProjectStatus.ACTIVE


@pytest.mark.asyncio
async def test_update_not_found(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    result = await repo.update(99999, ProjectUpdate(name="X"))
    assert result is None


@pytest.mark.asyncio
async def test_update_partial(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    project = await repo.create(ProjectCreate(name="Name", description="desc"))

    updated = await repo.update(project.id, ProjectUpdate(description="new desc"))
    assert updated is not None
    assert updated.name == "Name"
    assert updated.description == "new desc"


@pytest.mark.asyncio
async def test_delete_project(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    project = await repo.create(ProjectCreate(name="Delete Me"))

    deleted = await repo.delete(project.id)
    assert deleted is True

    found = await repo.get_by_id(project.id)
    assert found is None


@pytest.mark.asyncio
async def test_delete_not_found(db_session: AsyncSession) -> None:
    repo = ProjectRepository(db_session)
    result = await repo.delete(99999)
    assert result is False
