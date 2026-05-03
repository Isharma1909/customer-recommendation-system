CREATE TABLE rfm_base AS
SELECT 
    customer_id,
    MAX(invoice_date) AS last_purchase,
    COUNT(DISTINCT invoice_no) AS frequency,
    SUM(total_price) AS monetary
FROM raw_transactions
GROUP BY customer_id;