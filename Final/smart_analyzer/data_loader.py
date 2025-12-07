from typing import Iterable, Dict, Any
import pandas as pd
from .utils import parse_row
import logging

logger = logging.getLogger(__name__)

def load_csv(path: str) -> Iterable[Dict[str, Any]]:
    """Load CSV using pandas and yield cleaned dict rows (generator)."""
    df = pd.read_csv(path)
    for _, row in df.iterrows():
        parsed = parse_row(row)
        if parsed:
            yield parsed
        else:
            logger.warning("Skipping invalid row: %s", row.to_dict())
