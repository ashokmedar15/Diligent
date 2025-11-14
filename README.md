📦 E-Commerce Data Pipeline (A-SDLC Exercise)

This project was built as part of the A-SDLC (AI-Driven Software Development Lifecycle) activity.
It demonstrates how to use AI tools (like Cursor) to develop a complete mini data engineering pipeline — from synthetic data generation to database ingestion and SQL analysis.

🚀 Project Overview

This project simulates a real e-commerce environment by:

Generating synthetic e-commerce datasets (users, products, orders, order items, reviews)

Storing the generated data in CSV files

Ingesting the CSV data into an SQLite database

Performing SQL joins to produce analytical insights

The pipeline is fully automated using Python scripts.

📂 Folder Structure
project-root/
│
├── data/                # Synthetic CSV files
│   ├── users.csv
│   ├── products.csv
│   ├── orders.csv
│   ├── order_items.csv
│   └── reviews.csv
│
├── db/
│   └── ecommerce.db     # SQLite database
│
├── scripts/
│   ├── generate_data.py     # Generates synthetic CSV files
│   └── ingest_to_sqlite.py  # Loads CSVs into SQLite
│
├── queries/
│   └── query_data.py        # Executes SQL joins and prints results
│
└── README.md

🛠️ Scripts & Their Purpose
1️⃣ generate_data.py

Creates 5 synthetic datasets using the Faker library:

Users

Products

Orders

Order Items

Reviews

Each dataset contains at least 100 clean, relationally consistent records.

2️⃣ ingest_to_sqlite.py

Creates an SQLite database (ecommerce.db) and loads all CSV files into tables:

users

products

orders

order_items

reviews

Includes:

Schema creation

Data insertion

Automatic table recreation

3️⃣ query_data.py

Runs an SQL JOIN to generate a full analytical report including:

user_id	user_name	order_id	product_name	quantity	price	total_line_amount	rating	review_text

Uses LEFT JOIN to ensure orders with no reviews are included.

📊 Final Output

The final query joins:

Users

Orders

Order Items

Products

Reviews

And provides a consolidated e-commerce transaction report.

🧰 Tech Stack

Python 3

Faker — for synthetic data

Pandas — for CSV handling

SQLite3 — database engine

SQL — analysis queries

📌 How to Run the Project
1. Generate data
python scripts/generate_data.py

2. Ingest data into SQLite
python scripts/ingest_to_sqlite.py

3. Run SQL analytical query
python queries/query_data.py

📜 License

This project is for educational purposes as part of the A-SDLC workshop.
