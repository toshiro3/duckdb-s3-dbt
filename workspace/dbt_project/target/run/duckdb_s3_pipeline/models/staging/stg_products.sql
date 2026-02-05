
  
  create view "duckdb_s3"."main"."stg_products__dbt_tmp" as (
    

SELECT
    product_id,
    product_name,
    category,
    unit_price
FROM 's3://datalake/raw/products.parquet'
  );
