# def test_customer_email_should_not_be_null(db):
#     query = """
#     SELECT COUNT(*)
#     FROM customer
#     WHERE email IS NULL;
#     """
#     null_count = db.fetch_one(query)[0]
#     assert null_count == 0
