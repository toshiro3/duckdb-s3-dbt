

SELECT
    customer_id,
    customer_name,
    prefecture,
    age,
    gender,
    CAST(registered_at AS DATE) AS registered_at
FROM 's3://datalake/raw/customers.parquet'