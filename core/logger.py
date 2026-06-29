import logging
from pathlib import Path

from config import LOG_DIR

LOG_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIR / "analyzer.log", encoding="utf8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("DeyeAnalyzer")
