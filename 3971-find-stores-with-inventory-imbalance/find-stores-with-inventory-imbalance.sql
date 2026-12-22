WITH ranked AS (
    SELECT
        store_id,
        product_name,
        quantity,
        ROW_NUMBER() OVER(
            PARTITION BY store_id
            ORDER BY price DESC
        ) AS expensive_rn,
        ROW_NUMBER() OVER(
            PARTITION BY store_id
            ORDER BY price ASC
        ) AS cheap_rn,
        COUNT(*) OVER(
            PARTITION BY store_id
        ) AS product_count
    FROM inventory
),
store_data AS (
    SELECT
        store_id,
        MAX(CASE WHEN expensive_rn=1 THEN product_name END) AS most_exp_product,
        MAX(CASE WHEN cheap_rn=1 THEN product_name END) AS cheapest_product,
        MAX(CASE WHEN expensive_rn=1 THEN quantity END) AS expensive_qty,
        MAX(CASE WHEN cheap_rn=1 THEN quantity END) AS cheapest_qty
    FROM ranked
    WHERE product_count>=3
    GROUP BY store_id
)
SELECT
    s.store_id,
    s.store_name,
    s.location,
    d.most_exp_product,
    d.cheapest_product,
    ROUND(d.cheapest_qty/d.expensive_qty,2) AS imbalance_ratio
FROM store_data d
JOIN stores s
ON d.store_id=s.store_id
WHERE d.expensive_qty<d.cheapest_qty
ORDER BY imbalance_ratio DESC,s.store_name ASC;