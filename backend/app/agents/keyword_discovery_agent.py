import json
import logging

import anthropic

from app.core.config import settings
from app.schemas.keyword_discovery import DiscoveredKeywordItem

logger = logging.getLogger(__name__)

_SYSTEM_PROMPT = """You are an expert SEO keyword researcher. Given seed keywords, you discover
related high-value keywords with intent classification and metrics estimates.

Always respond with valid JSON only — no markdown fences, no explanation text outside JSON.
"""

_USER_PROMPT_TEMPLATE = """Discover {max_keywords} SEO keywords related to these seed keywords: {seeds}

Language: {language}, Country: {country}

For each keyword return a JSON array where each element has these fields:
- keyword: string
- intent: one of "informational" | "navigational" | "transactional" | "commercial" | "unknown"
- relevance_score: float 0.0-1.0 (how relevant to the seed keywords)
- search_volume_estimate: integer or null (monthly searches estimate)
- cpc_estimate: float or null (cost per click in USD estimate)
- difficulty_estimate: float 0-100 or null (SEO difficulty)
- notes: string or null (brief insight about this keyword)

Return ONLY the JSON array. No other text.
"""


class KeywordDiscoveryAgent:
    def __init__(self) -> None:
        self._client = anthropic.Anthropic(api_key=settings.ANTHROPIC_API_KEY)

    async def discover(
        self,
        seed_keywords: list[str],
        language: str,
        country: str,
        max_keywords: int,
    ) -> list[DiscoveredKeywordItem]:
        seeds_str = ", ".join(seed_keywords)
        user_prompt = _USER_PROMPT_TEMPLATE.format(
            max_keywords=max_keywords,
            seeds=seeds_str,
            language=language,
            country=country,
        )

        try:
            message = self._client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=8192,
                system=_SYSTEM_PROMPT,
                messages=[{"role": "user", "content": user_prompt}],
            )
        except anthropic.APIError as exc:
            logger.error("Anthropic API error during keyword discovery: %s", exc)
            raise RuntimeError(f"Keyword discovery agent failed: {exc}") from exc

        raw_text = message.content[0].text.strip()
        return self._parse_response(raw_text)

    def _parse_response(self, raw_text: str) -> list[DiscoveredKeywordItem]:
        try:
            data = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            logger.error("Failed to parse agent JSON response: %s", exc)
            logger.debug("Raw response: %s", raw_text)
            raise RuntimeError("Agent returned invalid JSON") from exc

        if not isinstance(data, list):
            raise RuntimeError("Agent response is not a JSON array")

        items: list[DiscoveredKeywordItem] = []
        for entry in data:
            try:
                item = DiscoveredKeywordItem(
                    keyword=str(entry.get("keyword", "")).strip(),
                    intent=entry.get("intent", "unknown"),
                    relevance_score=float(entry.get("relevance_score", 0.5)),
                    search_volume_estimate=entry.get("search_volume_estimate"),
                    cpc_estimate=entry.get("cpc_estimate"),
                    difficulty_estimate=entry.get("difficulty_estimate"),
                    notes=entry.get("notes"),
                )
                if item.keyword:
                    items.append(item)
            except (ValueError, TypeError) as exc:
                logger.warning("Skipping malformed keyword entry %s: %s", entry, exc)

        return items
