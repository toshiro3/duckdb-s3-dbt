
    select
      count(*) as failures,
      count(*) != 0 as should_warn,
      count(*) != 0 as should_error
    from (
      
    
  
    
    



select order_month
from "duckdb_s3"."main"."mart_monthly_sales"
where order_month is null



  
  
      
    ) dbt_internal_test