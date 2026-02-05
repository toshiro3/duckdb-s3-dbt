
  
    
    

    create  table
      "duckdb_s3"."main"."mart_customer_summary__dbt_tmp"
  
    as (
      

-- 顧客別購買サマリ（cancelledを除外）
SELECT
    customer_id,
    customer_name,
    prefecture,
    age,
    gender,
    COUNT(*) AS order_count,
    SUM(total_amount) AS lifetime_revenue,
    ROUND(AVG(total_amount), 0) AS avg_order_amount,
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date,
    DATEDIFF('day', MIN(order_date), MAX(order_date)) AS active_days

FROM "duckdb_s3"."main"."fct_order_details"
WHERE status != 'cancelled'
GROUP BY
    customer_id,
    customer_name,
    prefecture,
    age,
    gender
ORDER BY lifetime_revenue DESC
    );
  
  