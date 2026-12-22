WITH RECURSIVE
numbered AS (
    SELECT *,
        ROW_NUMBER() OVER(PARTITION BY student_id ORDER BY session_date,session_id) rn,
        LAG(session_date) OVER(PARTITION BY student_id ORDER BY session_date,session_id) prev_date,
        COUNT(*) OVER(PARTITION BY student_id) cnt
    FROM study_sessions
),
eligible AS (
    SELECT student_id
    FROM numbered
    GROUP BY student_id
    HAVING COUNT(*)>=6
    AND MAX(CASE WHEN prev_date IS NOT NULL
        THEN DATEDIFF(session_date,prev_date) ELSE 0 END)<=2
),
nums AS (
    SELECT 3 AS n
    UNION ALL
    SELECT n+1 FROM nums WHERE n<100
),
candidates AS (
    SELECT DISTINCT r.student_id,n.n
    FROM numbered r
    JOIN eligible e ON r.student_id=e.student_id
    JOIN nums n ON n.n<=FLOOR(r.cnt/2)
),
valid AS (
    SELECT
        c.student_id,
        c.n AS cycle_length,
        SUM(a.hours_studied) AS total_study_hours
    FROM candidates c
    JOIN numbered a ON a.student_id=c.student_id
    LEFT JOIN numbered b
        ON b.student_id=a.student_id
        AND b.rn=a.rn+c.n
    GROUP BY c.student_id,c.n
    HAVING COUNT(DISTINCT CASE
        WHEN a.rn<=c.n THEN a.subject
    END)=c.n
    AND SUM(CASE
        WHEN a.rn<=a.cnt-c.n AND a.subject<>b.subject
        THEN 1 ELSE 0
    END)=0
),
ranked AS (
    SELECT *,
        ROW_NUMBER() OVER(
            PARTITION BY student_id
            ORDER BY cycle_length
        ) rn
    FROM valid
)
SELECT
    s.student_id,
    s.student_name,
    s.major,
    r.cycle_length,
    r.total_study_hours
FROM ranked r
JOIN students s ON s.student_id=r.student_id
WHERE r.rn=1
ORDER BY cycle_length DESC,total_study_hours DESC;