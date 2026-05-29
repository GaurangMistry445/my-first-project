import pytest
import pandas as pd

# get_logger inside the logging_utilies and woh configurationManagement folder ke under hai.
from configurationManagement.logging_utilies import get_logger
from configurationManagement.DBConnection import connect_to_db
from configurationManagement.config_loader \
    import load_config


@pytest.fixture
def config():
    return load_config()

@pytest.fixture(scope="session")
def db_connection(load_config):
    cfg = load_config["database"]
    conn = connect_to_db(cfg["server"], cfg["db"], cfg["user"], cfg["password"])
    yield conn
    conn.close()

@pytest.fixture(scope="session")
def logger(load_config):
    cfg = load_config["logging"]
    return get_logger(cfg["log_name"])

@pytest.fixture
def source_data(config):
    return pd.read_csv(config["source"]["file_path"])


import pytest
import pandas as pd

@pytest.fixture
def target_data(db_connection, config, logger):
    """
    Fetch target table data from database using pyodbc
    and return as Pandas DataFrame
    """
    table_name = config["target"]["table_name"]
    logger.info(f"Fetching data from target table: {table_name}")

    try:
        # Use Pandas read_sql instead of cursor
        query = f"SELECT * FROM {table_name}"
        df = pd.read_sql(query, db_connection)

        logger.info(f"Fetched {len(df)} rows from target table {table_name}")
        return df
    except Exception:
        logger.exception("Failed to fetch target data")
        raise



