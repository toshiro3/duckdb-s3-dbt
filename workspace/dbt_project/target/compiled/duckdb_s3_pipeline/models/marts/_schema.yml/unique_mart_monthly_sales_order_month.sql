
    
    

select
    order_month as unique_field,
    count(*) as n_records

from "duckdb_s3"."main"."mart_monthly_sales"
where order_month is not null
group by order_month
having count(*) > 1


