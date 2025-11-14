"""Generate synthetic e-commerce CSV datasets using Faker."""
import csv
import os
import random
from datetime import datetime

from faker import Faker

DATA_DIR = "data"
USER_COUNT = 200
PRODUCT_COUNT = 150
ORDER_COUNT = 300
MIN_ORDER_ITEMS = 1
MAX_ORDER_ITEMS = 5
REVIEW_COUNT = 400

CATEGORIES = [
    "Electronics",
    "Home & Kitchen",
    "Books",
    "Clothing",
    "Sports",
    "Beauty",
    "Toys",
    "Automotive",
    "Garden",
    "Grocery",
]


fake = Faker()


def ensure_data_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def generate_users(count: int):
    users = []
    fake.unique.clear()
    for i in range(1, count + 1):
        signup_dt = fake.date_time_between(start_date="-5y", end_date="-30d")
        users.append(
            {
                "user_id": f"U{i:05d}",
                "name": fake.name(),
                "email": fake.unique.email(),
                "signup_datetime": signup_dt,
                "signup_date": signup_dt.date().isoformat(),
            }
        )
    return users


def generate_products(count: int):
    products = []
    for i in range(1, count + 1):
        products.append(
            {
                "product_id": f"P{i:05d}",
                "name": fake.catch_phrase(),
                "category": random.choice(CATEGORIES),
                "price": round(random.uniform(5.0, 500.0), 2),
            }
        )
    return products


def generate_orders(count: int, users):
    orders = []
    totals = {}
    for i in range(1, count + 1):
        order_id = f"O{i:05d}"
        user = random.choice(users)
        order_dt = fake.date_time_between(start_date=user["signup_datetime"], end_date="now")
        orders.append(
            {
                "order_id": order_id,
                "user_id": user["user_id"],
                "order_date": order_dt.isoformat(),
                "total_amount": 0.0,
            }
        )
        totals[order_id] = 0.0
    return orders, totals


def generate_order_items(orders, products, totals):
    order_items = []
    counter = 1
    for order in orders:
        items_in_order = random.randint(MIN_ORDER_ITEMS, MAX_ORDER_ITEMS)
        for _ in range(items_in_order):
            product = random.choice(products)
            quantity = random.randint(1, 5)
            line_total = product["price"] * quantity
            totals[order["order_id"]] += line_total
            order_items.append(
                {
                    "order_item_id": f"OI{counter:06d}",
                    "order_id": order["order_id"],
                    "product_id": product["product_id"],
                    "quantity": quantity,
                }
            )
            counter += 1
    return order_items


def finalize_order_totals(orders, totals):
    for order in orders:
        order["total_amount"] = round(totals[order["order_id"]], 2)


def generate_reviews(count: int, users, products):
    reviews = []
    for i in range(1, count + 1):
        user = random.choice(users)
        product = random.choice(products)
        review_dt = fake.date_time_between(start_date=user["signup_datetime"], end_date="now")
        reviews.append(
            {
                "review_id": f"R{i:05d}",
                "user_id": user["user_id"],
                "product_id": product["product_id"],
                "rating": random.randint(1, 5),
                "review_text": fake.sentence(nb_words=14),
                "review_date": review_dt.isoformat(),
            }
        )
    return reviews


def write_csv(filename: str, fieldnames, rows):
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, "w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    ensure_data_dir(DATA_DIR)

    users = generate_users(USER_COUNT)
    products = generate_products(PRODUCT_COUNT)
    orders, order_totals = generate_orders(ORDER_COUNT, users)
    order_items = generate_order_items(orders, products, order_totals)
    finalize_order_totals(orders, order_totals)
    reviews = generate_reviews(REVIEW_COUNT, users, products)

    user_rows = [
        {"user_id": u["user_id"], "name": u["name"], "email": u["email"], "signup_date": u["signup_date"]}
        for u in users
    ]
    product_rows = [
        {
            "product_id": p["product_id"],
            "name": p["name"],
            "category": p["category"],
            "price": f"{p['price']:.2f}",
        }
        for p in products
    ]
    order_rows = [
        {
            "order_id": o["order_id"],
            "user_id": o["user_id"],
            "order_date": o["order_date"],
            "total_amount": f"{o['total_amount']:.2f}",
        }
        for o in orders
    ]
    order_item_rows = [
        {
            "order_item_id": oi["order_item_id"],
            "order_id": oi["order_id"],
            "product_id": oi["product_id"],
            "quantity": oi["quantity"],
        }
        for oi in order_items
    ]
    review_rows = [
        {
            "review_id": r["review_id"],
            "user_id": r["user_id"],
            "product_id": r["product_id"],
            "rating": r["rating"],
            "review_text": r["review_text"],
            "review_date": r["review_date"],
        }
        for r in reviews
    ]

    write_csv("users.csv", ["user_id", "name", "email", "signup_date"], user_rows)
    write_csv("products.csv", ["product_id", "name", "category", "price"], product_rows)
    write_csv("orders.csv", ["order_id", "user_id", "order_date", "total_amount"], order_rows)
    write_csv(
        "order_items.csv",
        ["order_item_id", "order_id", "product_id", "quantity"],
        order_item_rows,
    )
    write_csv(
        "reviews.csv",
        ["review_id", "user_id", "product_id", "rating", "review_text", "review_date"],
        review_rows,
    )

    print(f"Generated CSV files in '{DATA_DIR}' directory.")


if __name__ == "__main__":
    main()
