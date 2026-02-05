
    
    

with all_values as (

    select
        status as value_field,
        count(*) as n_records

    from 's3://datalake/raw/orders.parquet'
    group by status

)

select *
from all_values
where value_field not in (
    'completed','shipped','pending','cancelled'
)


