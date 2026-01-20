# def test_customer_email_should_be_unique(db):
#     query = """
#     SELECT email, COUNT(*)
#     FROM customer
#     GROUP BY email
#     HAVING COUNT(*) > 1;
#     """
#     rows = db.fetch_all(query)
#     assert len(rows) == 0, f"Duplicate emails found: {rows}"
