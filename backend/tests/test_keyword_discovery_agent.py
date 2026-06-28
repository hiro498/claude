import json

import pytest

from app.agents.keyword_discovery_agent import KeywordDiscoveryAgent
from app.schemas.keyword_discovery import DiscoveredKeywordItem


def _make_agent() -> KeywordDiscoveryAgent:
    return KeywordDiscoveryAgent()


def test_parse_valid_response():
    agent = _make_agent()
    payload = [
        {
            "keyword": "SEOツール",
            "intent": "commercial",
            "relevance_score": 0.9,
            "search_volume_estimate": 5000,
            "cpc_estimate": 2.5,
            "difficulty_estimate": 45.0,
            "notes": "High intent keyword",
        },
        {
            "keyword": "SEO方法",
            "intent": "informational",
            "relevance_score": 0.7,
            "search_volume_estimate": 8000,
            "cpc_estimate": 1.2,
            "difficulty_estimate": 30.0,
            "notes": None,
        },
    ]
    items = agent._parse_response(json.dumps(payload))
    assert len(items) == 2
    assert items[0].keyword == "SEOツール"
    assert items[0].intent == "commercial"
    assert items[0].relevance_score == 0.9
    assert items[0].search_volume_estimate == 5000


def test_parse_skips_empty_keywords():
    agent = _make_agent()
    payload = [
        {"keyword": "", "intent": "unknown", "relevance_score": 0.5},
        {"keyword": "valid keyword", "intent": "informational", "relevance_score": 0.8},
    ]
    items = agent._parse_response(json.dumps(payload))
    assert len(items) == 1
    assert items[0].keyword == "valid keyword"


def test_parse_invalid_json_raises():
    agent = _make_agent()
    with pytest.raises(RuntimeError, match="invalid JSON"):
        agent._parse_response("this is not json")


def test_parse_non_array_raises():
    agent = _make_agent()
    with pytest.raises(RuntimeError, match="not a JSON array"):
        agent._parse_response(json.dumps({"keyword": "test"}))


def test_parse_malformed_entry_is_skipped():
    agent = _make_agent()
    payload = [
        {"keyword": "valid", "intent": "informational", "relevance_score": 0.8},
        {"keyword": "bad score", "intent": "informational", "relevance_score": "not_a_float"},
    ]
    items = agent._parse_response(json.dumps(payload))
    assert len(items) == 1
    assert items[0].keyword == "valid"


def test_parse_optional_fields_are_none():
    agent = _make_agent()
    payload = [
        {"keyword": "minimal", "intent": "unknown", "relevance_score": 0.5}
    ]
    items = agent._parse_response(json.dumps(payload))
    assert len(items) == 1
    assert items[0].search_volume_estimate is None
    assert items[0].cpc_estimate is None
    assert items[0].difficulty_estimate is None
    assert items[0].notes is None
