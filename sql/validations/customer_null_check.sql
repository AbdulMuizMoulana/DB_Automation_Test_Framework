SELECT COUNT(*) AS null_email_count
FROM customer
WHERE email IS NULL;
