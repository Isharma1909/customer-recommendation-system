SELECT
    ROUND(
        SUM(TotalPrice) / COUNT(DISTINCT Invoice),
        2
    ) AS AverageOrderValue
FROM online_retail;