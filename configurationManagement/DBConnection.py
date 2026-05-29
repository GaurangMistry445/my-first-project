import pyodbc
from configurationManagement.logging_utilies import get_logger

# --------------------------------------------------
# Initialize Logger
# --------------------------------------------------
logger = get_logger(__name__)

def connect_to_db(db_config):
    """
    Creates and returns database connection
    """

    # Extract Config Values
    driver = db_config["driver"]
    server = db_config["server"]
    database = db_config["database"]
    trusted_connection = db_config["trusted_connection"]

    logger.info(
        f"Attempting database connection | "
        f"Server: {server} | "
        f"Database: {database}"
    )

    try:

        # Build Connection String
        connection_string = (
            f"DRIVER={{{driver}}};"
            f"SERVER={server};"
            f"DATABASE={database};"
            f"Trusted_Connection={trusted_connection};"
        )

        # Create Connection
        conn = pyodbc.connect(
            connection_string
        )

        logger.info(
            f"Database connection successful | "
            f"Database: {database}"
        )

        return conn

    except Exception:

        logger.exception(
            f"Database connection failed | "
            f"Database: {database}"
        )

        raise