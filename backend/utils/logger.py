# backend/utils/logger.py
import logging
from pathlib import Path

logfile = Path(__file__).resolve().parent.parent.parent / "logs" / "app.log"
logfile.parent.mkdir(exist_ok=True, parents=True)

logging.basicConfig(
    filename=str(logfile),
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

def get_logger(name=__name__):
    return logging.getLogger(name)
