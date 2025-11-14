"""Ingest CSV datasets into a SQLite database using pandas."""
import os
import sqlite3
from contextlib import closing

import pandas as pd

DATA_DIR = "data"
DB_DIR = "db"
DB_PATH = os.path.join(DB_DIR, "ecommerce.db")

TABLE_SCHEMAS = {
    "users": """
        CREATE TABLE users (
            user_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            signup_date TEXT NOT NULL
        );
    """,
    "products": """
        CREATE TABLE products (
            product_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            price REAL NOT NULL
        );
    """,
    "orders": """
        CREATE TABLE orders (
            order_id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            order_date TEXT NOT NULL,
            total_amount REAL NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id)
        );
    """,
    "order_items": """
        CREATE TABLE order_items (
            order_item_id TEXT PRIMARY KEY,
            order_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            FOREIGN KEY (order_id) REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );
    """,
    "reviews": """
        CREATE TABLE reviews (
            review_id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            product_id TEXT NOT NULL,
            rating INTEGER NOT NULL CHECK (rating BETWEEN 1 AND 5),
            review_text TEXT NOT NULL,
            review_date TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );
    """,
}

CSV_CONFIG = {
    "users": os.path.join(DATA_DIR, "users.csv"),
    "products": os.path.join(DATA_DIR, "products.csv"),
    "orders": os.path.join(DATA_DIR, "orders.csv"),
    "order_items": os.path.join(DATA_DIR, "order_items.csv"),
    "reviews": os.path.join(DATA_DIR, "reviews.csv"),
}


def ensure_directories():
    if not os.path.isdir(DATA_DIR):
        raise FileNotFoundError(f"Data directory '{DATA_DIR}' does not exist")
    os.makedirs(DB_DIR, exist_ok=True)


def drop_tables(conn: sqlite3.Connection):
    with conn:
        for table in TABLE_SCHEMAS:
            conn.execute(f"DROP TABLE IF EXISTS {table};")


def create_tables(conn: sqlite3.Connection):
    with conn:
        for ddl in TABLE_SCHEMAS.values():
            conn.execute(ddl)


def load_csv_to_db(conn: sqlite3.Connection, table: str, csv_path: str):
    if not os.path.isfile(csv_path):
        raise FileNotFoundError(f"CSV file '{csv_path}' not found")
    df = pd.read_csv(csv_path)
    df.to_sql(table, conn, if_exists="append", index=False)


def ingest():
    ensure_directories()

    with closing(sqlite3.connect(DB_PATH)) as conn:
        drop_tables(conn)
        create_tables(conn)

        for table, csv_path in CSV_CONFIG.items():
            load_csv_to_db(conn, table, csv_path)
            print(f"Loaded {table} from {csv_path}")

    print(f"Data successfully ingested into '{DB_PATH}'.")


if __name__ == "__main__":
    try:
        ingest()
    except Exception as exc:
        print(f"Ingestion failed: {exc}")
        raise
