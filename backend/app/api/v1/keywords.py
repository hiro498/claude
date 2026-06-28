from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.models.keyword import KeywordIntent, KeywordStatus
from app.schemas.keyword import KeywordCreate, KeywordListResponse, KeywordResponse, KeywordUpdate
from app.services.keyword_service import KeywordService

router = APIRouter(prefix="/keywords", tags=["keywords"])


@router.post("", response_model=KeywordResponse, status_code=201)
async def create_keyword(
    data: KeywordCreate,
    db: AsyncSession = Depends(get_db),
) -> KeywordResponse:
    service = KeywordService(db)
    result = await service.create(data)
    await db.commit()
    return result


@router.get("", response_model=KeywordListResponse)
async def list_keywords(
    project_id: int = Query(...),
    status: KeywordStatus | None = Query(None),
    intent: KeywordIntent | None = Query(None),
    search: str | None = Query(None, max_length=200),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=200),
    db: AsyncSession = Depends(get_db),
) -> KeywordListResponse:
    service = KeywordService(db)
    return await service.list_by_project(
        project_id, status=status, intent=intent, search=search, page=page, page_size=page_size
    )


@router.get("/{keyword_id}", response_model=KeywordResponse)
async def get_keyword(
    keyword_id: int,
    db: AsyncSession = Depends(get_db),
) -> KeywordResponse:
    service = KeywordService(db)
    return await service.get_by_id(keyword_id)


@router.patch("/{keyword_id}", response_model=KeywordResponse)
async def update_keyword(
    keyword_id: int,
    data: KeywordUpdate,
    db: AsyncSession = Depends(get_db),
) -> KeywordResponse:
    service = KeywordService(db)
    result = await service.update(keyword_id, data)
    await db.commit()
    return result


@router.delete("/{keyword_id}", status_code=204)
async def delete_keyword(
    keyword_id: int,
    db: AsyncSession = Depends(get_db),
) -> None:
    service = KeywordService(db)
    await service.delete(keyword_id)
    await db.commit()
