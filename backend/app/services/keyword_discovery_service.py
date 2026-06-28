import logging

from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.keyword_discovery_agent import KeywordDiscoveryAgent
from app.engines.keyword_expansion_engine import KeywordExpansionEngine
from app.engines.keyword_scoring_engine import KeywordScoringEngine
from app.models.keyword import KeywordIntent, KeywordStatus
from app.repositories.keyword_discovery_job_repository import KeywordDiscoveryJobRepository
from app.repositories.keyword_repository import KeywordRepository
from app.schemas.keyword import KeywordCreate
from app.schemas.keyword_discovery import (
    DiscoveredKeywordItem,
    KeywordDiscoveryJobCreate,
    KeywordDiscoveryJobDetailResponse,
    KeywordDiscoveryJobListResponse,
    KeywordDiscoveryJobResponse,
)

logger = logging.getLogger(__name__)


class KeywordDiscoveryService:
    def __init__(self, db: AsyncSession) -> None:
        self._db = db
        self._job_repo = KeywordDiscoveryJobRepository(db)
        self._keyword_repo = KeywordRepository(db)
        self._agent = KeywordDiscoveryAgent()
        self._expansion_engine = KeywordExpansionEngine()
        self._scoring_engine = KeywordScoringEngine()

    async def create_job(self, data: KeywordDiscoveryJobCreate) -> KeywordDiscoveryJobResponse:
        job = await self._job_repo.create(data)
        await self._db.commit()
        return KeywordDiscoveryJobResponse.model_validate(job)

    async def run_job(self, job_id: int) -> KeywordDiscoveryJobDetailResponse:
        job = await self._job_repo.get_by_id(job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="Discovery job not found")

        await self._job_repo.mark_running(job_id)
        await self._db.commit()

        try:
            discovered = await self._agent.discover(
                seed_keywords=job.seed_keywords,
                language=job.language,
                country=job.country,
                max_keywords=job.max_keywords,
            )

            expanded_keywords = self._expansion_engine.expand(job.seed_keywords, job.language)
            expansion_items = [
                DiscoveredKeywordItem(
                    keyword=kw,
                    intent="unknown",
                    relevance_score=0.4,
                    search_volume_estimate=None,
                    cpc_estimate=None,
                    difficulty_estimate=None,
                    notes="Expanded from seed keyword",
                )
                for kw in expanded_keywords
                if kw not in {d.keyword for d in discovered}
            ]

            all_items = discovered + expansion_items
            all_items = self._scoring_engine.deduplicate(all_items)
            all_items = self._scoring_engine.score(all_items)
            all_items = all_items[: job.max_keywords]

            keyword_creates = [
                KeywordCreate(
                    keyword=item.keyword,
                    search_volume=item.search_volume_estimate,
                    cpc=item.cpc_estimate,
                    difficulty=item.difficulty_estimate,
                    relevance_score=item.relevance_score,
                    intent=KeywordIntent(item.intent) if item.intent in KeywordIntent.__members__ else KeywordIntent.unknown,
                    source="agent_discovery",
                    notes=item.notes,
                    status=KeywordStatus.active,
                    project_id=job.project_id,
                    discovery_job_id=job_id,
                )
                for item in all_items
            ]

            saved_keywords = await self._keyword_repo.bulk_create(keyword_creates)

            result_summary = {
                "total_discovered": len(saved_keywords),
                "from_agent": len(discovered),
                "from_expansion": len(expansion_items),
                "intent_breakdown": self._compute_intent_breakdown(all_items),
            }
            await self._job_repo.mark_completed(job_id, result_summary)
            await self._db.commit()

        except Exception as exc:
            logger.error("Keyword discovery job %s failed: %s", job_id, exc)
            await self._db.rollback()
            await self._job_repo.mark_failed(job_id, str(exc))
            await self._db.commit()
            raise HTTPException(status_code=500, detail=f"Discovery job failed: {exc}") from exc

        job_with_keywords = await self._job_repo.get_with_keywords(job_id)
        return KeywordDiscoveryJobDetailResponse.model_validate(job_with_keywords)

    async def get_job(self, job_id: int) -> KeywordDiscoveryJobDetailResponse:
        job = await self._job_repo.get_with_keywords(job_id)
        if job is None:
            raise HTTPException(status_code=404, detail="Discovery job not found")
        return KeywordDiscoveryJobDetailResponse.model_validate(job)

    async def list_jobs(self, project_id: int) -> KeywordDiscoveryJobListResponse:
        jobs, total = await self._job_repo.get_by_project(project_id)
        return KeywordDiscoveryJobListResponse(
            items=[KeywordDiscoveryJobResponse.model_validate(j) for j in jobs],
            total=total,
        )

    def _compute_intent_breakdown(self, items: list[DiscoveredKeywordItem]) -> dict[str, int]:
        breakdown: dict[str, int] = {}
        for item in items:
            breakdown[item.intent] = breakdown.get(item.intent, 0) + 1
        return breakdown
