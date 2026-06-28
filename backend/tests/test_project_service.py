import pytest
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.project import ProjectStatus
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.services.project_service import ProjectService


@pytest.mark.asyncio
async def test_create_project(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    data = ProjectCreate(name="Service Test", description="test", status=ProjectStatus.ACTIVE)
    result = await service.create(data)

    assert result.id is not None
    assert result.name == "Service Test"
    assert result.status == ProjectStatus.ACTIVE


@pytest.mark.asyncio
async def test_get_by_id_found(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    created = await service.create(ProjectCreate(name="Find Me"))
    found = await service.get_by_id(created.id)

    assert found.id == created.id
    assert found.name == "Find Me"


@pytest.mark.asyncio
async def test_get_by_id_not_found(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    with pytest.raises(HTTPException) as exc_info:
        await service.get_by_id(99999)
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_list_returns_paginated(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    for i in range(3):
        await service.create(ProjectCreate(name=f"Project {i}"))

    result = await service.list(page=1, page_size=2)
    assert result.total == 3
    assert len(result.items) == 2
    assert result.total_pages == 2


@pytest.mark.asyncio
async def test_list_filter_status(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    await service.create(ProjectCreate(name="Active", status=ProjectStatus.ACTIVE))
    await service.create(ProjectCreate(name="Draft", status=ProjectStatus.DRAFT))

    result = await service.list(status=ProjectStatus.ACTIVE)
    assert result.total == 1
    assert result.items[0].status == ProjectStatus.ACTIVE


@pytest.mark.asyncio
async def test_update_project(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    created = await service.create(ProjectCreate(name="Original"))

    updated = await service.update(created.id, ProjectUpdate(name="Updated", status=ProjectStatus.ACTIVE))
    assert updated.name == "Updated"
    assert updated.status == ProjectStatus.ACTIVE


@pytest.mark.asyncio
async def test_update_not_found(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    with pytest.raises(HTTPException) as exc_info:
        await service.update(99999, ProjectUpdate(name="X"))
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_delete_project(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    created = await service.create(ProjectCreate(name="Delete Me"))
    await service.delete(created.id)

    with pytest.raises(HTTPException) as exc_info:
        await service.get_by_id(created.id)
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_delete_not_found(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    with pytest.raises(HTTPException) as exc_info:
        await service.delete(99999)
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_list_empty(db_session: AsyncSession) -> None:
    service = ProjectService(db_session)
    result = await service.list()
    assert result.total == 0
    assert result.items == []
    assert result.total_pages == 1
