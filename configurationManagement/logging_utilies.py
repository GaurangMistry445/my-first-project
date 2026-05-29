import logging
import os
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parent.parent
LOG_DIR = BASE_DIR / "logs"
BASE_LOG_NAME = "etl_execution"
MAX_LOG_FILES = 10
TODAY = datetime.now().strftime("%Y_%m_%d")

# If logs folder is missing then will have to create a logs folder.
LOG_DIR.mkdir(exist_ok=True)

# Now what should the file_name under the logs folder.
LOG_FILE = LOG_DIR / "Execution.log"

def get_logger(logger_name):
    logger=logging.getLogger(logger_name)
    logger.setLevel(logging.DEBUG)

    # Now will become the formatter of the log file.
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Now want to display the log result to the file and console.
    log_file = LOG_DIR / f"{BASE_LOG_NAME}_{TODAY}.log"
    file_handler = logging.FileHandler(log_file, mode="a")
    #file_handler =logging.FileHandler(LOG_DIR, mode="a")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    console_handler =logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
