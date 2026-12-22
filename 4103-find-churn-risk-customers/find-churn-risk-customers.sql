WITH ranked AS (
    SELECT *,
           ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY event_date DESC, event_id DESC) AS rn
    FROM subscription_events
),
user_stats AS (
    SELECT
        user_id,
        MIN(event_date) AS first_date,
        MAX(event_date) AS last_date,
        MAX(monthly_amount) AS max_historical_amount,
        MAX(event_type = 'downgrade') AS has_downgrade
    FROM subscription_events
    GROUP BY user_id
)
SELECT
    r.user_id,
    r.plan_name AS current_plan,
    r.monthly_amount AS current_monthly_amount,
    s.max_historical_amount,
    DATEDIFF(s.last_date, s.first_date) AS days_as_subscriber
FROM ranked r
JOIN user_stats s ON r.user_id = s.user_id
WHERE r.rn = 1
AND r.event_type <> 'cancel'
AND s.has_downgrade = 1
AND r.monthly_amount < s.max_historical_amount * 0.5
AND DATEDIFF(s.last_date, s.first_date) >= 60
ORDER BY days_as_subscriber DESC, r.user_id ASC;