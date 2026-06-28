from fastapi import APIRouter

from app.api.v1.keyword_discovery import router as discovery_router
from app.api.v1.keyword_groups import router as groups_router
from app.api.v1.keywords import router as keywords_router
from app.api.v1.projects import router as projects_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(projects_router)
api_router.include_router(keywords_router)
api_router.include_router(groups_router)
api_router.include_router(discovery_router)
