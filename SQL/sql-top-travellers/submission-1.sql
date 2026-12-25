-- Write your query below
WITH user_distances AS (SELECT r.user_id, SUM(r.distance) AS travelled_distance
                        FROM rides r GROUP BY r.user_id)

SELECT u.name, CASE 
    WHEN ud.travelled_distance IS NULL THEN 0 
    ELSE ud.travelled_distance 
    END AS travelled_distance
FROM users u 
LEFT JOIN user_distances ud ON u.id=ud.user_id 
ORDER BY travelled_distance DESC, u.name ASC; 
-- SELECT u.name AS name,
--     CASE 
--         WHEN ud.travelled_distance IS NULL THEN 0 
--         ELSE ud.travelled_distance 
--     END as travelled_distance
-- FROM users u 
-- INNER JOIN user_distances ud ON u.id=ud.user_id
-- ORDER BY travelled_distance DESC, name ASC;
