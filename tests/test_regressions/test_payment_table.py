import pytest
from src.db.query_runner import fetch_all, read_sql_file

@pytest.mark.regression
def test_payment_should_not_have_orphan_customer_ids(db):
    query = read_sql_file("sql/validations/payment_orphan_customer.sql")
    rows = fetch_all(db, query)

    assert len(rows) == 0, f"Orphan customer_id found in payment: {rows}"
