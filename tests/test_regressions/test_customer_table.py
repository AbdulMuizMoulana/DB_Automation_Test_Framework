import pytest
from src.db.query_runner import fetch_one, fetch_all, read_sql_file
from src.utils.assertions import assert_equals, assert_greater_than

@pytest.mark.regression
def test_customer_count_should_be_greater_than_0(db):
    query = read_sql_file("sql/validations/customer_count.sql")
    res = fetch_one(db, query)

    assert_greater_than(res["total_customers"], 0, "Customer table is empty!")


@pytest.mark.regression
def test_customer_email_should_not_be_null(db):
    query = read_sql_file("sql/validations/customer_null_check.sql")
    res = fetch_one(db, query)

    assert_equals(res["null_email_count"], 0, "Found customers with NULL email!")


@pytest.mark.regression
def test_customer_email_should_not_have_duplicates(db):
    query = read_sql_file("sql/validations/customer_duplicate_email.sql")
    rows = fetch_all(db, query)

    assert len(rows) == 0, f"Duplicate emails found: {rows}"
