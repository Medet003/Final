from typing import Any, Dict

def parse_row(row) -> Dict[str, Any] | None:
    """Parse pandas row into dict with validation.
    Expected columns: name, group, score
    """
    try:
        name = str(row["name"]).strip()
        group = str(row.get("group", "")).strip()
        score = float(row["score"])
        return {"name": name, "group": group, "score": score}
    except Exception:
        return None
