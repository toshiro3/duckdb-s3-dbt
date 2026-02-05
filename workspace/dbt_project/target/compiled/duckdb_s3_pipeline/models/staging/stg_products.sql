

SELECT
    product_id,
    product_name,
    category,
    unit_price
FROM 's3://datalake/raw/products.parquet'