import logging
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE_PATH = LOG_DIR / "project.log"

logging.basicConfig(
    filename=str(LOG_FILE_PATH),
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def get_logger(name=__name__):
    return logging.getLogger(name)
