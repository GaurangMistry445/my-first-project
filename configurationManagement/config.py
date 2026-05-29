from config_loader import load_config
from logging_utilies import get_logger   # aapka reusable logger
import yaml

# Load config() - We have a created Load config() function used for load config file.
config = load_config()
print("Checking the config", config)

# Setup logger
logger = get_logger(config['logging']['log_file'])

# Example: Access values
environment = config['environment']
logger.info(f"Environment: {environment}")

csv_path = config['data_sources']['csv']['path']
logger.info(f"CSV Path: {csv_path}")

TARGET_DB_CONFIG = config['data_sources']['target']
logger.info(f"Database Name: {TARGET_DB_CONFIG}")
print("Target system connection details",TARGET_DB_CONFIG)

retry_count = config['execution']['retry_count']
logger.info(f"Retry Count: {retry_count}")

