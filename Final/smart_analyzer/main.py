import sys
import logging
from .logging_config import setup_logging
from .data_loader import load_csv
from .db import init_db, get_session, create_student

logger = logging.getLogger(__name__)

def main(csv_path: str) -> None:
    setup_logging()
    logger.info("Initializing DB...")
    init_db()

    logger.info("Loading data from %s", csv_path)
    rows = load_csv(csv_path)

    with get_session() as session:
        for r in rows:
            s = create_student(session, name=r["name"], group=r["group"], score=r["score"])
            logger.info("Inserted student id=%s name=%s score=%s", s.id, s.name, s.score)

    logger.info("Done")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python -m smart_analyzer.main path/to/data.csv")
        sys.exit(1)
    main(sys.argv[1])
