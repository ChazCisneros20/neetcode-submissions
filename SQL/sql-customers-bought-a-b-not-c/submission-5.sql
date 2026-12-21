-- Write your query below
SELECT DISTINCT c.customer_id, c.customer_name 
FROM customers c 
INNER JOIN (SELECT customer_id FROM orders WHERE product_name='A') o1
ON c.customer_id = o1.customer_id 
-- intersect rows with A and rows with B (those who have both)
INNER JOIN (SELECT customer_id FROM orders WHERE product_name='B') o2
ON o1.customer_id = o2.customer_id
-- interesct the interesction of A rows and B rows with those of !C rows
WHERE c.customer_id NOT IN (SELECT customer_id FROM orders WHERE product_name='C')
ORDER BY c.customer_name;