
    
    

select
    category as unique_field,
    count(*) as n_records

from "duckdb_s3"."main"."mart_category_sales"
where category is not null
group by category
having count(*) > 1


