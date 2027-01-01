-- Write your query below
WITH match_info AS(
    SELECT *, 
    CASE 
        WHEN host_goals>guest_goals THEN 3 
        WHEN host_goals=guest_goals THEN 1
        WHEN host_goals<guest_goals THEN 0
    END AS host_points,
    CASE 
        WHEN guest_goals>host_goals THEN 3 
        WHEN guest_goals=host_goals THEN 1
        WHEN guest_goals<host_goals THEN 0
    END AS guest_points
    FROM matches 
),
host_sum AS (
    SELECT host_team, SUM(host_points) AS host_sum FROM match_info 
    GROUP BY host_team
),
guest_sum AS (
    SELECT guest_team, SUM(guest_points) AS guest_sum FROM match_info
    GROUP BY guest_team 
), 
res AS (
    SELECT 
    CASE WHEN hs.host_team IS NULL THEN gs.guest_team ELSE hs.host_team END AS host_team, 
    CASE WHEN hs.host_sum IS NULL THEN 0 ELSE hs.host_sum END AS host_sum,
    CASE WHEN gs.guest_team IS NULL THEN hs.host_team ELSE gs.guest_team END AS guest_team,
    CASE WHEN gs.guest_sum IS NULL THEN 0 ELSE gs.guest_sum END AS guest_sum
    FROM host_sum hs 
    FULL OUTER JOIN guest_sum gs 
    ON hs.host_team=gs.guest_team
)
SELECT t.team_id AS team_id, t.team_name AS team_name, 
    CASE 
        WHEN (res.host_sum IS NULL OR res.guest_sum IS NULL) THEN 0 
        ELSE res.host_sum + res.guest_sum 
    END AS num_points
FROM teams t 
LEFT JOIN res 
ON t.team_id = res.host_team
ORDER BY num_points DESC, team_id ASC; 

