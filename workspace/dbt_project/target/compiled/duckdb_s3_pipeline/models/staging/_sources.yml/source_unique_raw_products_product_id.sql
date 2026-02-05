
    
    

select
    product_id as unique_field,
    count(*) as n_records

from 's3://datalake/raw/products.parquet'
where product_id is not null
group by product_id
having count(*) > 1


