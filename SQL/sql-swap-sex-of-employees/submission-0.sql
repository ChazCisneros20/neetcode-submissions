-- Write your query below
UPDATE salary 
SET sex=CASE -- apparantly this is NOT a helper table
            WHEN sex='f' THEN 'm'
            ELSE 'f'
        END;
SELECT * FROM salary;