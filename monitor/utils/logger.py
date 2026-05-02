from modules.base import BaseModule
import logging
import os

LOG_DIR = os.getenv("XDG_DATA_HOME", os.path.expanduser("~/.local/share/monitoring-agent"))
LOG_FILE = os.path.join(LOG_DIR, "agent.log")

os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] [%(module)s] %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("agent")
