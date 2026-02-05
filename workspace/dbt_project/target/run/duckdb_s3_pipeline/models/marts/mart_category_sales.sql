
  
    
    

    create  table
      "duckdb_s3"."main"."mart_category_sales__dbt_tmp"
  
    as (
      

-- カテゴリ別売上サマリ（cancelledを除外）
SELECT
    category,
    COUNT(*) AS order_count,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(quantity) AS total_quantity,
    SUM(total_amount) AS total_revenue,
    ROUND(AVG(total_amount), 0) AS avg_order_amount,
    ROUND(
        SUM(total_amount) * 100.0 / SUM(SUM(total_amount)) OVER (),
        1
    ) AS revenue_share_pct

FROM "duckdb_s3"."main"."fct_order_details"
WHERE status != 'cancelled'
GROUP BY category
ORDER BY total_revenue DESC
    );
  
  