import pytest
from src.utils.config_reader import load_config
from src.db.db_connections import DBClient


@pytest.fixture(scope="session")
def db():
    cfg = load_config()

    client = DBClient(
        host=cfg["host"],
        port=cfg["port"],
        database=cfg["database"],   # ✅ now matches config_reader output
        user=cfg["user"],
        password=cfg["password"],
    )

    # If your DBClient needs explicit connect() call:
    # client.connect()

    yield client

    client.close()
