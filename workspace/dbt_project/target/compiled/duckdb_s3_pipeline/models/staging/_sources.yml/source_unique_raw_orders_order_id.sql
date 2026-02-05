
    
    

select
    order_id as unique_field,
    count(*) as n_records

from 's3://datalake/raw/orders.parquet'
where order_id is not null
group by order_id
having count(*) > 1


