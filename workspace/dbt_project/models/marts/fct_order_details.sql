{{
    config(
        materialized='table'
    )
}}

-- 注文明細（顧客・商品情報を結合した非正規化テーブル）
SELECT
    o.order_id,
    o.order_date,
    o.status,

    -- 顧客情報
    o.customer_id,
    c.customer_name,
    c.prefecture,
    c.age,
    c.gender,

    -- 商品情報
    o.product_id,
    p.product_name,
    p.category,
    p.unit_price,

    -- 計算カラム
    o.quantity,
    o.quantity * p.unit_price AS total_amount

FROM {{ ref('stg_orders') }} AS o
INNER JOIN {{ ref('stg_customers') }} AS c
    ON o.customer_id = c.customer_id
INNER JOIN {{ ref('stg_products') }} AS p
    ON o.product_id = p.product_id
