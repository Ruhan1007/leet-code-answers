WITH ranked AS (
    SELECT *,
    ROW_NUMBER() OVER(PARTITION BY student_id,subject ORDER BY exam_date) AS rn1,
    ROW_NUMBER() OVER(PARTITION BY student_id,subject ORDER BY exam_date DESC) AS rn2,
    COUNT(*) OVER(PARTITION BY student_id,subject) AS cnt
    FROM Scores
)
SELECT student_id,subject,
MAX(CASE WHEN rn1=1 THEN score END) AS first_score,
MAX(CASE WHEN rn2=1 THEN score END) AS latest_score
FROM ranked
WHERE cnt>=2
GROUP BY student_id,subject
HAVING latest_score>first_score
ORDER BY student_id,subject;