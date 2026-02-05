

SELECT
    order_id,
    customer_id,
    product_id,
    quantity,
    status,
    CAST(order_date AS DATE) AS order_date
FROM 's3://datalake/raw/orders.parquet'