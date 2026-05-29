import yaml
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE_DIR / "config.yaml"

def load_config(config_path=CONFIG_FILE):
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
    return config



