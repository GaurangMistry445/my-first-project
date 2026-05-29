# This is an actual phase where pytest framework started.
import yaml
import pytest
from pathlib import Path
from configurationManagement.config_loader import load_config


def test_config_loaded():
    config = load_config()
    assert config is not None

'''
PyTest kya kar raha hai?
1. config_loader ko call
2. YAML read
3. config load
4. assertion validate

'''

def test_environment(config):

    assert config['environment'] == "QA"

def test_source_type(config):

    assert config['data_sources']['source']['type'] == "csv"

def test_target_database(config):

    assert config['data_sources']['target'] == "TARGET_DB_CONFIG"

'''
Benefit
Now:
def test_environment(config):
PyTest automatically config inject karega.
'''