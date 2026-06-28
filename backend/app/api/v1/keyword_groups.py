from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.keyword_group import (
    KeywordGroupCreate,
    KeywordGroupItemCreate,
    KeywordGroupListResponse,
    KeywordGroupResponse,
    KeywordGroupUpdate,
)
from app.services.keyword_group_service import KeywordGroupService

router = APIRouter(prefix="/keyword-groups", tags=["keyword-groups"])


@router.post("", response_model=KeywordGroupResponse, status_code=201)
async def create_group(
    data: KeywordGroupCreate,
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupResponse:
    service = KeywordGroupService(db)
    result = await service.create(data)
    await db.commit()
    return result


@router.get("", response_model=KeywordGroupListResponse)
async def list_groups(
    project_id: int = Query(...),
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupListResponse:
    service = KeywordGroupService(db)
    return await service.list_by_project(project_id)


@router.get("/{group_id}", response_model=KeywordGroupResponse)
async def get_group(
    group_id: int,
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupResponse:
    service = KeywordGroupService(db)
    return await service.get_by_id(group_id)


@router.patch("/{group_id}", response_model=KeywordGroupResponse)
async def update_group(
    group_id: int,
    data: KeywordGroupUpdate,
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupResponse:
    service = KeywordGroupService(db)
    result = await service.update(group_id, data)
    await db.commit()
    return result


@router.delete("/{group_id}", status_code=204)
async def delete_group(
    group_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    service = KeywordGroupService(db)
    await service.delete(group_id)
    await db.commit()


@router.post("/{group_id}/keywords", response_model=KeywordGroupResponse)
async def add_keyword_to_group(
    group_id: int,
    data: KeywordGroupItemCreate,
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupResponse:
    service = KeywordGroupService(db)
    result = await service.add_keyword(group_id, data.keyword_id)
    await db.commit()
    return result


@router.delete("/{group_id}/keywords/{keyword_id}", response_model=KeywordGroupResponse)
async def remove_keyword_from_group(
    group_id: int,
    keyword_id: int,
    db: AsyncSession = Depends(get_db),
) -> KeywordGroupResponse:
    service = KeywordGroupService(db)
    result = await service.remove_keyword(group_id, keyword_id)
    await db.commit()
    return result
