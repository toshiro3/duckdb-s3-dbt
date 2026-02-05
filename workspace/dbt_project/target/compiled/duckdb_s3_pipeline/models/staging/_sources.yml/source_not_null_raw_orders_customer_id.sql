
    
    



select customer_id
from 's3://datalake/raw/orders.parquet'
where customer_id is null


