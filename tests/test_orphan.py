# def test_payment_should_not_have_orphan_customers(db):
#     query = """
#     SELECT COUNT(*)
#     FROM payment p
#     LEFT JOIN customer c ON p.customer_id = c.customer_id
#     WHERE c.customer_id IS NULL;
#     """
#     orphan_count = db.fetch_one(query)[0]
#     assert orphan_count == 0
