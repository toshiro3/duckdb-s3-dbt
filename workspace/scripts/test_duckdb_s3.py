"""
DuckDBからMinIO（S3互換）上のParquetファイルを直接クエリする検証スクリプト
- httpfs拡張のロードとS3設定
- 各テーブルのスキーマ確認・プレビュー
- テーブル結合クエリの実行
"""

import duckdb


def main():
    con = duckdb.connect()

    # --- 1. httpfs拡張のインストール・ロード & S3設定 ---
    print("=" * 60)
    print("1. DuckDB httpfs拡張の設定")
    print("=" * 60)

    con.execute("INSTALL httpfs;")
    con.execute("LOAD httpfs;")

    con.execute("""
        SET s3_region = 'us-east-1';
        SET s3_access_key_id = 'minioadmin';
        SET s3_secret_access_key = 'minioadmin';
        SET s3_endpoint = 'minio:9000';
        SET s3_use_ssl = false;
        SET s3_url_style = 'path';
    """)
    print("✅ httpfs拡張のロードとS3設定が完了しました\n")

    # --- 2. 各テーブルのスキーマ確認 ---
    print("=" * 60)
    print("2. スキーマ確認")
    print("=" * 60)

    tables = {
        "customers": "s3://datalake/raw/customers.parquet",
        "products": "s3://datalake/raw/products.parquet",
        "orders": "s3://datalake/raw/orders.parquet",
    }

    for name, path in tables.items():
        print(f"\n📋 {name}")
        result = con.execute(f"DESCRIBE SELECT * FROM '{path}'").fetchdf()
        print(result.to_string(index=False))

    # --- 3. 各テーブルのプレビュー（先頭5行） ---
    print("\n" + "=" * 60)
    print("3. データプレビュー（先頭5行）")
    print("=" * 60)

    for name, path in tables.items():
        print(f"\n📋 {name}")
        result = con.execute(f"SELECT * FROM '{path}' LIMIT 5").fetchdf()
        print(result.to_string(index=False))

    # --- 4. レコード数の確認 ---
    print("\n" + "=" * 60)
    print("4. レコード数の確認")
    print("=" * 60)

    for name, path in tables.items():
        count = con.execute(f"SELECT COUNT(*) as cnt FROM '{path}'").fetchone()[0]
        print(f"  {name}: {count:,} 行")

    # --- 5. テーブル結合クエリ ---
    print("\n" + "=" * 60)
    print("5. テーブル結合クエリ（注文 × 顧客 × 商品）")
    print("=" * 60)

    query = """
    SELECT
        o.order_id,
        c.customer_name,
        c.prefecture,
        p.product_name,
        p.category,
        o.quantity,
        p.unit_price,
        o.quantity * p.unit_price AS total_amount,
        o.status,
        o.order_date
    FROM 's3://datalake/raw/orders.parquet' AS o
    JOIN 's3://datalake/raw/customers.parquet' AS c
        ON o.customer_id = c.customer_id
    JOIN 's3://datalake/raw/products.parquet' AS p
        ON o.product_id = p.product_id
    ORDER BY o.order_date DESC
    LIMIT 10
    """
    result = con.execute(query).fetchdf()
    print(result.to_string(index=False))

    # --- 6. 集計クエリ（カテゴリ別売上） ---
    print("\n" + "=" * 60)
    print("6. 集計クエリ（カテゴリ別売上サマリ）")
    print("=" * 60)

    agg_query = """
    SELECT
        p.category,
        COUNT(*) AS order_count,
        SUM(o.quantity) AS total_quantity,
        SUM(o.quantity * p.unit_price) AS total_revenue,
        ROUND(AVG(o.quantity * p.unit_price), 0) AS avg_order_amount
    FROM 's3://datalake/raw/orders.parquet' AS o
    JOIN 's3://datalake/raw/products.parquet' AS p
        ON o.product_id = p.product_id
    WHERE o.status != 'cancelled'
    GROUP BY p.category
    ORDER BY total_revenue DESC
    """
    result = con.execute(agg_query).fetchdf()
    print(result.to_string(index=False))

    con.close()
    print("\n🎉 DuckDB → S3 直接クエリの検証が完了しました！")


if __name__ == "__main__":
    main()
