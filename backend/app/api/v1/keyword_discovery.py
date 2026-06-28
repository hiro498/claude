from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.keyword_discovery import (
    KeywordDiscoveryJobCreate,
    KeywordDiscoveryJobDetailResponse,
    KeywordDiscoveryJobListResponse,
    KeywordDiscoveryJobResponse,
)
from app.services.keyword_discovery_service import KeywordDiscoveryService

router = APIRouter(prefix="/keyword-discovery", tags=["keyword-discovery"])


@router.post("/jobs", response_model=KeywordDiscoveryJobResponse, status_code=201)
async def create_discovery_job(
    data: KeywordDiscoveryJobCreate,
    db: AsyncSession = Depends(get_db),
) -> KeywordDiscoveryJobResponse:
    service = KeywordDiscoveryService(db)
    return await service.create_job(data)


@router.post("/jobs/{job_id}/run", response_model=KeywordDiscoveryJobDetailResponse)
async def run_discovery_job(
    job_id: int,
    db: AsyncSession = Depends(get_db),
) -> KeywordDiscoveryJobDetailResponse:
    service = KeywordDiscoveryService(db)
    return await service.run_job(job_id)


@router.get("/jobs", response_model=KeywordDiscoveryJobListResponse)
async def list_discovery_jobs(
    project_id: int = Query(...),
    db: AsyncSession = Depends(get_db),
) -> KeywordDiscoveryJobListResponse:
    service = KeywordDiscoveryService(db)
    return await service.list_jobs(project_id)


@router.get("/jobs/{job_id}", response_model=KeywordDiscoveryJobDetailResponse)
async def get_discovery_job(
    job_id: int,
    db: AsyncSession = Depends(get_db),
) -> KeywordDiscoveryJobDetailResponse:
    service = KeywordDiscoveryService(db)
    return await service.get_job(job_id)
