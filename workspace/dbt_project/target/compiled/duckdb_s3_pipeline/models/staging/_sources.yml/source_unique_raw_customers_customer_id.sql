
    
    

select
    customer_id as unique_field,
    count(*) as n_records

from 's3://datalake/raw/customers.parquet'
where customer_id is not null
group by customer_id
having count(*) > 1


