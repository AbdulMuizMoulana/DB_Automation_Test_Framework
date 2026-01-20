SELECT email, COUNT(*) AS email_count
FROM customer
GROUP BY email
HAVING COUNT(*) > 1;
