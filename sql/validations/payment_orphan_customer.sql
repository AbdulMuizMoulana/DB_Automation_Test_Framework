SELECT p.customer_id
FROM payment p
LEFT JOIN customer c ON c.customer_id = p.customer_id
WHERE c.customer_id IS NULL;
