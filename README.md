# DuckDB + S3 + dbt ローカルデータパイプライン

DuckDB + S3互換ストレージ（MinIO）+ dbt で構築する、ローカル完結のデータパイプラインの検証リポジトリです。

## 記事

https://zenn.dev/toshiro3/articles/duckdb-s3-dbt-local-pipeline

## 技術スタック

| ツール | バージョン | 役割 |
|--------|-----------|------|
| DuckDB | 1.4.4 | 分析エンジン |
| dbt-core | 1.11.2 | データ変換フレームワーク |
| dbt-duckdb | 1.10.0 | dbt ↔ DuckDB アダプター |
| MinIO | latest | S3互換オブジェクトストレージ |
| Python | 3.13 | 実行環境 |

## セットアップ

```bash
# ビルド & 起動
docker compose up -d --build

# サンプルデータ投入
docker compose exec workspace python scripts/seed_data.py

# dbt 実行
docker compose exec workspace bash -c "cd /workspace/dbt_project && dbt run"

# テスト実行
docker compose exec workspace bash -c "cd /workspace/dbt_project && dbt test"

# ドキュメント生成 & 閲覧
docker compose exec workspace bash -c "cd /workspace/dbt_project && dbt docs generate"
docker compose exec workspace bash -c "cd /workspace/dbt_project && dbt docs serve --port 8080 --host 0.0.0.0"
```

## アクセス先

| サービス | URL | 認証情報 |
|---------|-----|---------|
| MinIO WebUI | http://localhost:9001 | minioadmin / minioadmin |
| dbt docs | http://localhost:8080 | - |

## ディレクトリ構成

```
.
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
└── workspace/
    ├── scripts/
    │   ├── seed_data.py          # サンプルデータ生成・投入
    │   └── test_duckdb_s3.py     # DuckDB → S3 直接クエリの検証
    └── dbt_project/
        ├── dbt_project.yml
        ├── profiles.yml
        └── models/
            ├── staging/
            │   ├── _sources.yml  # S3 Parquet のソース定義
            │   ├── _schema.yml
            │   ├── stg_customers.sql
            │   ├── stg_products.sql
            │   └── stg_orders.sql
            └── marts/
                ├── _schema.yml
                ├── fct_order_details.sql
                ├── mart_monthly_sales.sql
                ├── mart_category_sales.sql
                └── mart_customer_summary.sql
```

## パイプラインのDAG

```
S3 Parquet (source)
  → stg_customers / stg_products / stg_orders (view)
    → fct_order_details (table)
      → mart_monthly_sales (table)
      → mart_category_sales (table)
      → mart_customer_summary (table)
```
