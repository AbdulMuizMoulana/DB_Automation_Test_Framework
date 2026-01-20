# def test_payment_amount_should_be_positive(db):
#     query = """
#     SELECT COUNT(*)
#     FROM payment
#     WHERE amount <= 0;
#     """
#     bad_rows = db.fetch_one(query)[0]
#     assert bad_rows == 0
