WITH RECURSIVE org AS (
    SELECT employee_id,employee_name,manager_id,salary,1 AS level
    FROM Employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT e.employee_id,e.employee_name,e.manager_id,e.salary,o.level+1
    FROM Employees e
    JOIN org o ON e.manager_id=o.employee_id
),
team AS (
    SELECT employee_id AS manager_id,employee_id AS emp_id,salary,0 AS depth
    FROM Employees

    UNION ALL

    SELECT t.manager_id,e.employee_id,e.salary,t.depth+1
    FROM team t
    JOIN Employees e ON e.manager_id=t.emp_id
)
SELECT
o.employee_id,
o.employee_name,
o.level,
COUNT(CASE WHEN t.depth>0 THEN 1 END) AS team_size,
SUM(t.salary) AS budget
FROM org o
JOIN team t ON o.employee_id=t.manager_id
GROUP BY o.employee_id,o.employee_name,o.level
ORDER BY o.level ASC,budget DESC,o.employee_name ASC;