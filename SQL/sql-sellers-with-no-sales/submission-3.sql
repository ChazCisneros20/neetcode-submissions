-- Write your query below
-- check if a seller_id does not exist in the 2020s and does exist in !2020s 
-- that means its an existing seller never sold in 2020 
SELECT s.seller_name FROM seller s 
WHERE s.seller_id NOT IN (SELECT seller_id FROM orders 
                          WHERE EXTRACT(year from sale_date)=2020)
AND s.seller_id IN (SELECT seller_id FROM orders 
                    WHERE EXTRACT(year from sale_date)!=2020)
OR s.seller_id NOT IN (SELECT seller_id FROM orders)
ORDER BY s.seller_name ASC; 