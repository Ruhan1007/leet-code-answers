WITH RECURSIVE
-- Step 1: split content_text into words with order
nums AS (
    SELECT 1 AS n
    UNION ALL
    SELECT n + 1 FROM nums WHERE n < 100
),
words AS (
    SELECT
        u.content_id,
        u.content_text,
        n AS ord,
        SUBSTRING_INDEX(SUBSTRING_INDEX(u.content_text, ' ', n), ' ', -1) AS word
    FROM user_content u
    JOIN nums ON n <= LENGTH(u.content_text) - LENGTH(REPLACE(u.content_text, ' ', '')) + 1
),
-- Step 2: transform each word
tw AS (
    SELECT
        content_id,
        content_text,
        ord,
        word,
        CASE
            -- Rule 1: starts with non-English letter -> unchanged
            WHEN word NOT REGEXP '^[A-Za-z]' THEN word

            -- Rule 2: 2+ non-empty English-letter parts joined by hyphens
            WHEN word REGEXP '^[A-Za-z]+(-[A-Za-z]+)+$' THEN
                (
                    SELECT GROUP_CONCAT(
                        CONCAT(UPPER(LEFT(p, 1)), LOWER(SUBSTRING(p, 2)))
                        ORDER BY idx SEPARATOR '-'
                    )
                    FROM (
                        SELECT
                            SUBSTRING_INDEX(SUBSTRING_INDEX(word, '-', n), '-', -1) AS p,
                            n AS idx
                        FROM nums
                        WHERE n <= LENGTH(word) - LENGTH(REPLACE(word, '-', '')) + 1
                    ) parts
                )

            -- Rule 3: normal word
            ELSE
                CONCAT(
                    UPPER(LEFT(word, 1)),
                    LOWER(SUBSTRING(word, 2))
                )
        END AS transformed
    FROM words
)
-- Step 3: reassemble
SELECT
    content_id,
    content_text AS original_text,
    GROUP_CONCAT(transformed ORDER BY ord SEPARATOR ' ') AS converted_text
FROM tw
GROUP BY content_id, content_text
ORDER BY content_id;