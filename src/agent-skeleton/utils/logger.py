import logging
import os
from pathlib import Path

OUTPUT_DIR = Path(__file__).parent.parent / "logs"

os.makedirs(OUTPUT_DIR, exist_ok=True)


logger = logging.getLogger(__name__)
formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
file_handler = logging.FileHandler(OUTPUT_DIR / "agent.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)
logger.setLevel(logging.DEBUG)
