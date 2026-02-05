
  
    
    

    create  table
      "duckdb_s3"."main"."mart_monthly_sales__dbt_tmp"
  
    as (
      

-- 月別売上サマリ（cancelledを除外）
SELECT
    DATE_TRUNC('month', order_date) AS order_month,
    COUNT(*) AS order_count,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue,
    ROUND(AVG(total_amount), 0) AS avg_order_amount

FROM "duckdb_s3"."main"."fct_order_details"
WHERE status != 'cancelled'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY order_month
    );
  
  