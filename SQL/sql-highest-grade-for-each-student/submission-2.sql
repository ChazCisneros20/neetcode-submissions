-- for repeated values of `student_id` take the topmost of that grouping 
-- unique to PostgreSQL
SELECT DISTINCT ON (student_id) 
student_id, exam_id, score 
FROM exam_results
-- choose smallest student_id, if multiple have same value, 
-- find the largest score. if multiple have same value, 
-- find the smallest exam_id 
ORDER BY student_id ASC, score DESC, exam_id ASC;
