"""Query joined ecommerce data from SQLite and print as a table."""
import os
import sqlite3

import pandas as pd

DB_PATH = os.path.join("db", "ecommerce.db")

SQL_QUERY = """
SELECT
    u.user_id,
    u.name AS user_name,
    o.order_id,
    p.name AS product_name,
    oi.quantity,
    p.price,
    ROUND(oi.quantity * p.price, 2) AS total_line_amount,
    r.rating,
    r.review_text
FROM orders o
LEFT JOIN users u ON u.user_id = o.user_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
LEFT JOIN products p ON p.product_id = oi.product_id
LEFT JOIN reviews r
    ON r.user_id = u.user_id
    AND r.product_id = p.product_id;
"""


def fetch_dataframe(db_path: str, sql: str) -> pd.DataFrame:
    if not os.path.isfile(db_path):
        raise FileNotFoundError(f"Database '{db_path}' not found")

    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query(sql, conn)

    return df


def main():
    df = fetch_dataframe(DB_PATH, SQL_QUERY)

    if df.empty:
        print("No data returned.")
        return

    print(df.to_string(index=False))


if __name__ == "__main__":
    try:
        main()
    except Exception as err:
        print(f"Query failed: {err}")
        raise
