# Write your MySQL query statement below
WITH efficiency AS (
    SELECT
        driver_id,
        AVG(CASE WHEN MONTH(trip_date)<=6
            THEN distance_km/fuel_consumed END) AS first_half_avg,
        AVG(CASE WHEN MONTH(trip_date)>6
            THEN distance_km/fuel_consumed END) AS second_half_avg
    FROM trips
    GROUP BY driver_id
    HAVING COUNT(CASE WHEN MONTH(trip_date)<=6 THEN 1 END)>0
    AND COUNT(CASE WHEN MONTH(trip_date)>6 THEN 1 END)>0
)
SELECT
    d.driver_id,
    d.driver_name,
    ROUND(e.first_half_avg,2) AS first_half_avg,
    ROUND(e.second_half_avg,2) AS second_half_avg,
    ROUND(e.second_half_avg-e.first_half_avg,2) AS efficiency_improvement
FROM drivers d
JOIN efficiency e
ON d.driver_id=e.driver_id
WHERE e.second_half_avg>e.first_half_avg
ORDER BY efficiency_improvement DESC,d.driver_name ASC;