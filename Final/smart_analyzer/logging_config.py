import logging
from logging.handlers import RotatingFileHandler

LOG_FILE = "smart_analyzer.log"

def setup_logging(level=logging.INFO) -> None:
    """Configure root logger."""
    logger = logging.getLogger()
    logger.setLevel(level)
    fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    logger.addHandler(sh)

    rh = RotatingFileHandler(LOG_FILE, maxBytes=10*1024*1024, backupCount=3)
    rh.setFormatter(fmt)
    logger.addHandler(rh)


if __name__ == "__main__":
    setup_logging()
    logging.getLogger(__name__).info("Logging configured")
