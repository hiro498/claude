import re


class KeywordExpansionEngine:
    """Generates keyword variations from seed keywords without external API calls."""

    _QUESTION_PREFIXES_JA = ["とは", "方法", "やり方", "使い方", "比較", "おすすめ", "違い", "料金", "費用", "無料"]
    _QUESTION_PREFIXES_EN = ["how to", "what is", "best", "cheap", "free", "compare", "vs", "review", "guide", "tips"]
    _MODIFIER_SUFFIXES_JA = ["初心者", "上級者", "2024", "2025", "入門", "完全ガイド", "まとめ", "ランキング"]
    _MODIFIER_SUFFIXES_EN = ["for beginners", "tutorial", "2024", "2025", "examples", "best practices", "checklist"]

    def expand(self, seed_keywords: list[str], language: str = "ja") -> list[str]:
        expanded: list[str] = []
        for seed in seed_keywords:
            expanded.extend(self._expand_single(seed, language))
        return list(dict.fromkeys(expanded))

    def _expand_single(self, keyword: str, language: str) -> list[str]:
        results = [keyword]

        if language == "ja":
            prefixes = self._QUESTION_PREFIXES_JA
            suffixes = self._MODIFIER_SUFFIXES_JA
        else:
            prefixes = self._QUESTION_PREFIXES_EN
            suffixes = self._MODIFIER_SUFFIXES_EN

        for prefix in prefixes:
            if language == "ja":
                results.append(f"{keyword}{prefix}")
            else:
                results.append(f"{prefix} {keyword}")

        for suffix in suffixes:
            if language == "ja":
                results.append(f"{keyword} {suffix}")
            else:
                results.append(f"{keyword} {suffix}")

        words = self._tokenize(keyword, language)
        if len(words) > 1:
            for i in range(len(words)):
                partial = " ".join(words[:i + 1])
                if partial != keyword:
                    results.append(partial)

        return results

    def _tokenize(self, keyword: str, language: str) -> list[str]:
        if language == "ja":
            return list(keyword)
        return re.split(r"\s+", keyword.strip())
