-- Negative Electricity Price Analysis
-- Requires df_merged from the completed Python notebook.

SELECT
    year,
    CASE
        WHEN day_ahead_price < 0 THEN 'Negative'
        ELSE 'Non-negative'
    END AS price_category,
    COUNT(*) AS total_hours,
    ROUND(AVG(renewable_share_of_load), 2) AS avg_renewable_share,
    ROUND(AVG(residual_load), 2) AS avg_residual_load
FROM df_merged
GROUP BY year, price_category
ORDER BY year, price_category;
