from __future__ import annotations


def choose_digest_mode(major_updates_count: int, learning_priority: bool = True) -> str:
    if major_updates_count >= 2:
        return "news-first"
    if major_updates_count == 1 and learning_priority:
        return "hybrid"
    if major_updates_count == 1:
        return "news-first"
    return "learning-first"
