-- Write your query below
WITH df AS(
    SELECT e.left_operand, e.operator, e.right_operand, v1.value AS val1, v2.value AS val2 FROM expressions e 
    INNER JOIN variables v1 
    ON e.left_operand = v1.name
    INNER JOIN variables v2
    ON e.right_operand = v2.name 
)
SELECT left_operand, operator, right_operand, 
    CASE
        WHEN (operator='<' AND val1<val2) THEN true
        WHEN (operator='>' AND val1>val2) THEN true
        WHEN (operator='=' AND val1=val2) THEN true 
        ELSE false 
    END as value 
FROM df;

