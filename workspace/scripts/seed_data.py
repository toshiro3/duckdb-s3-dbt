"""
MinIOにサンプルデータ（Parquet）を投入するスクリプト
- customers: 顧客マスタ（100件）
- products: 商品マスタ（20件）
- orders: 注文トランザクション（1,000件）
"""

import random
from datetime import datetime, timedelta

import boto3
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq

# --- MinIO接続設定 ---
ENDPOINT_URL = "http://minio:9000"
ACCESS_KEY = "minioadmin"
SECRET_KEY = "minioadmin"
BUCKET_NAME = "datalake"
REGION = "us-east-1"

random.seed(42)


def generate_customers(n: int = 100) -> pd.DataFrame:
    """顧客マスタを生成"""
    prefectures = [
        "東京都", "大阪府", "神奈川県", "愛知県", "福岡県",
        "北海道", "京都府", "兵庫県", "埼玉県", "千葉県",
    ]
    last_names = [
        "田中", "鈴木", "佐藤", "高橋", "伊藤",
        "渡辺", "山本", "中村", "小林", "加藤",
        "吉田", "山田", "松本", "井上", "木村",
    ]
    first_names = [
        "太郎", "花子", "一郎", "美咲", "健太",
        "さくら", "大輔", "陽子", "翔太", "真由美",
    ]

    customers = []
    for i in range(1, n + 1):
        registered_at = datetime(2023, 1, 1) + timedelta(days=random.randint(0, 730))
        customers.append({
            "customer_id": i,
            "customer_name": f"{random.choice(last_names)} {random.choice(first_names)}",
            "prefecture": random.choice(prefectures),
            "age": random.randint(18, 70),
            "gender": random.choice(["M", "F"]),
            "registered_at": registered_at.strftime("%Y-%m-%d"),
        })
    return pd.DataFrame(customers)


def generate_products(n: int = 20) -> pd.DataFrame:
    """商品マスタを生成"""
    product_list = [
        ("ワイヤレスイヤホン", "家電", 4980),
        ("USBケーブル Type-C", "家電", 890),
        ("モバイルバッテリー", "家電", 3480),
        ("スマホケース", "アクセサリー", 1280),
        ("画面保護フィルム", "アクセサリー", 980),
        ("Bluetoothスピーカー", "家電", 6980),
        ("ノートPC スタンド", "PC周辺", 3980),
        ("マウスパッド", "PC周辺", 1480),
        ("Webカメラ", "PC周辺", 4980),
        ("メカニカルキーボード", "PC周辺", 12800),
        ("コーヒーメーカー", "キッチン", 8980),
        ("タンブラー 500ml", "キッチン", 2480),
        ("フライパン 26cm", "キッチン", 3280),
        ("トートバッグ", "ファッション", 2980),
        ("スニーカー", "ファッション", 7980),
        ("リュックサック", "ファッション", 5480),
        ("デスクライト LED", "インテリア", 4280),
        ("クッション", "インテリア", 1980),
        ("アロマディフューザー", "インテリア", 3680),
        ("ヨガマット", "スポーツ", 2480),
    ]

    products = []
    for i, (name, category, price) in enumerate(product_list[:n], 1):
        products.append({
            "product_id": i,
            "product_name": name,
            "category": category,
            "unit_price": price,
        })
    return pd.DataFrame(products)


def generate_orders(n: int = 1000, n_customers: int = 100, n_products: int = 20) -> pd.DataFrame:
    """注文トランザクションを生成"""
    statuses = ["completed", "completed", "completed", "completed",
                "shipped", "shipped", "pending", "cancelled"]

    orders = []
    for i in range(1, n + 1):
        order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 364))
        orders.append({
            "order_id": i,
            "customer_id": random.randint(1, n_customers),
            "product_id": random.randint(1, n_products),
            "quantity": random.randint(1, 5),
            "status": random.choice(statuses),
            "order_date": order_date.strftime("%Y-%m-%d"),
        })
    return pd.DataFrame(orders)


def upload_parquet_to_minio(df: pd.DataFrame, key: str, s3_client) -> None:
    """DataFrameをParquet形式でMinIOにアップロード"""
    table = pa.Table.from_pandas(df)
    buf = pa.BufferOutputStream()
    pq.write_table(table, buf)

    s3_client.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=buf.getvalue().to_pybytes(),
        ContentType="application/octet-stream",
    )
    print(f"  ✅ s3://{BUCKET_NAME}/{key} ({len(df)} rows)")


def main():
    # MinIO S3クライアント作成
    s3 = boto3.client(
        "s3",
        endpoint_url=ENDPOINT_URL,
        aws_access_key_id=ACCESS_KEY,
        aws_secret_access_key=SECRET_KEY,
        region_name=REGION,
    )

    # バケット作成（存在しない場合）
    existing_buckets = [b["Name"] for b in s3.list_buckets()["Buckets"]]
    if BUCKET_NAME not in existing_buckets:
        s3.create_bucket(Bucket=BUCKET_NAME)
        print(f"🪣 バケット '{BUCKET_NAME}' を作成しました")
    else:
        print(f"🪣 バケット '{BUCKET_NAME}' は既に存在します")

    # データ生成 & アップロード
    print("\n📦 サンプルデータを生成・アップロード中...")

    customers_df = generate_customers()
    upload_parquet_to_minio(customers_df, "raw/customers.parquet", s3)

    products_df = generate_products()
    upload_parquet_to_minio(products_df, "raw/products.parquet", s3)

    orders_df = generate_orders()
    upload_parquet_to_minio(orders_df, "raw/orders.parquet", s3)

    print("\n🎉 データ投入が完了しました！")
    print(f"\nデータ概要:")
    print(f"  - customers: {len(customers_df)} 行")
    print(f"  - products:  {len(products_df)} 行")
    print(f"  - orders:    {len(orders_df)} 行")


if __name__ == "__main__":
    main()
