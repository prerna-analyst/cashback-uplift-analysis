CREATE TABLE campaign (
    recency INT, history_segment TEXT, history NUMERIC,
    mens INT, womens INT, zip_code TEXT, newbie INT, channel TEXT,
    segment TEXT, visit INT, conversion INT, spend NUMERIC
);
-- Now import hillstrom.csv once (pgAdmin: Import/Export Data, Header on)

-- 1. Row count (expect 64000)
SELECT COUNT(*) AS total_rows FROM campaign;

-- 2. Missing or impossible values (expect 0)
SELECT COUNT(*) AS bad_rows FROM campaign
WHERE spend IS NULL OR segment IS NULL OR spend < 0 OR (conversion = 0 AND spend > 0);

-- 3. Group sizes (window function)
SELECT segment, COUNT(*) AS customers,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS percent
FROM campaign GROUP BY segment;

-- 4. Balance before the e-mail
SELECT segment, ROUND(AVG(recency), 2) AS avg_recency,
       ROUND(AVG(history), 2) AS avg_past_spend,
       ROUND(AVG(newbie), 3) AS share_new
FROM campaign GROUP BY segment;

-- 5. Effect of the e-mail (CTE)
WITH summary AS (
    SELECT segment, AVG(conversion) AS conversion_rate, AVG(spend) AS revenue_per_user
    FROM campaign GROUP BY segment
)
SELECT segment, ROUND(100 * conversion_rate, 2) AS conversion_percent,
       ROUND(revenue_per_user, 2) AS revenue_per_user
FROM summary;
