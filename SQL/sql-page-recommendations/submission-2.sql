-- Write your query below
WITH currFriends AS (
    SELECT CASE
            WHEN user1_id=1 THEN user2_id 
            WHEN user2_id=1 THEN user1_id
           END AS user_id FROM friendship
),
-- don't use WITH twice. If you are defining multiple CTE's use it once, then next 
-- ones seperate by commas but exclude the 'WITH'
friendsPages AS (
    SELECT user_id, page_id FROM likes 
    WHERE page_id NOT IN (SELECT page_id FROM likes WHERE user_id=1)
    AND user_id!=1
)
SELECT DISTINCT fp.page_id AS recommended_page FROM friendsPages fp
INNER JOIN currFriends cf
ON fp.user_id = cf.user_id; 

-- shaves off the likes from `likes` table that user_id=1 liked. 
-- SELECT l.user_id, l.page_id FROM likes l 
-- INNER JOIN (SELECT l2.page_id FROM likes l2 WHERE user_id=1) l2
-- ON l.page_id != l2.page_id;