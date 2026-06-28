import math

from app.schemas.keyword_discovery import DiscoveredKeywordItem


class KeywordScoringEngine:
    """Scores and ranks discovered keywords based on multiple signals."""

    _INTENT_WEIGHTS = {
        "transactional": 1.0,
        "commercial": 0.9,
        "navigational": 0.6,
        "informational": 0.5,
        "unknown": 0.3,
    }

    def score(self, items: list[DiscoveredKeywordItem]) -> list[DiscoveredKeywordItem]:
        scored = [self._score_item(item) for item in items]
        scored.sort(key=lambda x: x.relevance_score, reverse=True)
        return scored

    def _score_item(self, item: DiscoveredKeywordItem) -> DiscoveredKeywordItem:
        intent_weight = self._INTENT_WEIGHTS.get(item.intent, 0.3)

        volume_score = 0.0
        if item.search_volume_estimate and item.search_volume_estimate > 0:
            volume_score = min(math.log10(item.search_volume_estimate) / 6.0, 1.0)

        difficulty_score = 0.0
        if item.difficulty_estimate is not None:
            difficulty_score = 1.0 - (item.difficulty_estimate / 100.0)

        base_relevance = item.relevance_score if item.relevance_score > 0 else 0.5
        final_score = (
            base_relevance * 0.4
            + intent_weight * 0.3
            + volume_score * 0.2
            + difficulty_score * 0.1
        )

        return item.model_copy(update={"relevance_score": round(min(final_score, 1.0), 4)})

    def deduplicate(self, items: list[DiscoveredKeywordItem]) -> list[DiscoveredKeywordItem]:
        seen: set[str] = set()
        result: list[DiscoveredKeywordItem] = []
        for item in items:
            normalized = item.keyword.strip().lower()
            if normalized not in seen:
                seen.add(normalized)
                result.append(item)
        return result

    def filter_by_relevance(
        self, items: list[DiscoveredKeywordItem], min_score: float = 0.2
    ) -> list[DiscoveredKeywordItem]:
        return [item for item in items if item.relevance_score >= min_score]
