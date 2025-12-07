from typing import Iterable, Callable, List, Dict
from functools import reduce
import statistics

def average(scores: Iterable[float]) -> float:
    """Compute average from iterable of numbers."""
    return statistics.mean(list(scores)) if scores else 0.0

def filter_by_min_score(min_score: float) -> Callable[[Iterable[Dict]], Iterable[Dict]]:
    """Return a function that filters rows by minimal score."""
    def _fn(rows: Iterable[Dict]) -> Iterable[Dict]:
        return filter(lambda r: r["score"] >= min_score, rows)
    return _fn

def map_to_scores(rows: Iterable[Dict]) -> List[float]:
    return list(map(lambda r: float(r["score"]), rows))

def group_by(rows: Iterable[Dict], key_fn: Callable) -> dict:
    result = {}
    for r in rows:
        key = key_fn(r)
        result.setdefault(key, []).append(r)
    return result

def reduce_sum(values: Iterable[float]) -> float:
    return reduce(lambda a, b: a + b, values, 0.0)