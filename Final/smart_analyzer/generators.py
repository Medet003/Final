from typing import Iterable, Dict

def lazy_scores(rows: Iterable[Dict]) -> Iterable[float]:
    """Generator yielding scores lazily."""
    for r in rows:
        yield float(r["score"])
