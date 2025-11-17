import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = os.getenv('LOG_DIR', 'logs')
os.makedirs(LOG_DIR, exist_ok=True)

logger = logging.getLogger('capstone')
logger.setLevel(logging.DEBUG)

file_handler = RotatingFileHandler(os.path.join(LOG_DIR, 'app.log'), maxBytes=1_000_000, backupCount=3)
file_handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

console = logging.StreamHandler()
console.setLevel(logging.DEBUG)
console.setFormatter(formatter)

if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console)
