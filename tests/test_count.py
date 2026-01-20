# def test_actor_count_should_be_positive(db):
#     query = "SELECT COUNT(*) FROM actor;"
#     count = db.fetch_one(query)[0]
#     assert count > 0


import pytest
from src.db.query_runner import fetch_one

@pytest.mark.smoke
def test_db_connection(db):
    result = fetch_one(db, "SELECT 1 AS ok;")
    assert result["ok"] == 1
