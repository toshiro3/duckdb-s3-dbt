
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    

select
    order_month as unique_field,
    count(*) as n_records

from "duckdb_s3"."main"."mart_monthly_sales"
where order_month is not null
group by order_month
having count(*) > 1



  
  
      
    ) dbt_internal_test