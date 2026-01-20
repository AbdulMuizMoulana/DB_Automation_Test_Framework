import pytest
from src.db.db_connections import DBClient
# from configurations.config import get_db_config
from src.utils.config_reader import load_config


@pytest.fixture(scope="session")
def db():
    """
    Creates one DB connection per test session.
    This will be shared across all tests.
    """
    db_cfg = load_config()

    client = DBClient(
        host=db_cfg["host"],
        port=db_cfg["port"],
        database=db_cfg["database"],
        user=db_cfg["user"],
        password=db_cfg["password"],
    )

    yield client

    # teardown (runs after all tests complete)
    client.close()
