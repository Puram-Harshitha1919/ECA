"""
db_setup.py
-----------
Run this ONCE to:
  1. Create the `ecommerce_eca` database (if it doesn't exist).
  2. Create all tables.
  3. Insert realistic seed data.

Usage:
    python db_setup.py
"""

import mysql.connector
from db_config import DB_CONFIG

# ── helpers ───────────────────────────────────────────────────────────────────

def get_root_connection():
    """Connect without specifying a database (used to CREATE DATABASE)."""
    cfg = {k: v for k, v in DB_CONFIG.items() if k != "database"}
    return mysql.connector.connect(**cfg)


def run_script(cursor, sql_block):
    for stmt in sql_block.strip().split(";"):
        stmt = stmt.strip()
        if stmt:
            cursor.execute(stmt)


# ── DDL ───────────────────────────────────────────────────────────────────────

CREATE_CUSTOMERS = """
CREATE TABLE IF NOT EXISTS customers (
    customer_id  INT AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(100) NOT NULL,
    email        VARCHAR(150) UNIQUE,
    city         VARCHAR(80),
    state        VARCHAR(80),
    joined_date  DATE
)
"""

CREATE_PRODUCTS = """
CREATE TABLE IF NOT EXISTS products (
    product_id   INT AUTO_INCREMENT PRIMARY KEY,
    name         VARCHAR(150) NOT NULL,
    category     VARCHAR(80),
    price        DECIMAL(10,2) NOT NULL,
    stock        INT DEFAULT 0
)
"""

CREATE_ORDERS = """
CREATE TABLE IF NOT EXISTS orders (
    order_id     INT AUTO_INCREMENT PRIMARY KEY,
    customer_id  INT,
    order_date   DATE NOT NULL,
    status       ENUM('Pending','Shipped','Delivered','Cancelled') DEFAULT 'Pending',
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
)
"""

CREATE_ORDER_ITEMS = """
CREATE TABLE IF NOT EXISTS order_items (
    item_id      INT AUTO_INCREMENT PRIMARY KEY,
    order_id     INT,
    product_id   INT,
    quantity     INT NOT NULL,
    unit_price   DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (order_id)   REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
)
"""

# ── Seed data ─────────────────────────────────────────────────────────────────

CUSTOMERS = [
    ("Aarav Sharma",    "aarav@mail.com",    "Mumbai",     "Maharashtra", "2023-01-15"),
    ("Priya Patel",     "priya@mail.com",    "Ahmedabad",  "Gujarat",     "2023-02-20"),
    ("Rohit Verma",     "rohit@mail.com",    "Delhi",      "Delhi",       "2023-03-05"),
    ("Sneha Gupta",     "sneha@mail.com",    "Bangalore",  "Karnataka",   "2023-04-10"),
    ("Karan Mehta",     "karan@mail.com",    "Hyderabad",  "Telangana",   "2023-05-18"),
    ("Anjali Singh",    "anjali@mail.com",   "Chennai",    "Tamil Nadu",  "2023-06-22"),
    ("Vikram Rao",      "vikram@mail.com",   "Pune",       "Maharashtra", "2023-07-30"),
    ("Divya Nair",      "divya@mail.com",    "Kochi",      "Kerala",      "2023-08-14"),
    ("Arjun Joshi",     "arjun@mail.com",    "Jaipur",     "Rajasthan",   "2023-09-09"),
    ("Meera Iyer",      "meera@mail.com",    "Kolkata",    "West Bengal", "2023-10-03"),
]

PRODUCTS = [
    ("Wireless Headphones",    "Electronics",    2499.00, 150),
    ("Smart Watch",            "Electronics",    4999.00,  80),
    ("Running Shoes",          "Footwear",       1799.00, 200),
    ("Yoga Mat",               "Sports",          899.00, 300),
    ("Cotton T-Shirt",         "Clothing",        499.00, 500),
    ("Stainless Steel Bottle", "Accessories",     649.00, 250),
    ("Laptop Backpack",        "Accessories",    1499.00, 120),
    ("Bluetooth Speaker",      "Electronics",    1999.00,  90),
    ("Fiction Novel",          "Books",           399.00, 400),
    ("Cookware Set",           "Kitchen",        3499.00,  60),
]

ORDERS = [
    # (customer_id, order_date, status)
    (1,  "2024-01-05", "Delivered"),
    (2,  "2024-01-12", "Delivered"),
    (3,  "2024-01-20", "Shipped"),
    (4,  "2024-02-03", "Delivered"),
    (5,  "2024-02-14", "Delivered"),
    (6,  "2024-02-25", "Cancelled"),
    (7,  "2024-03-07", "Delivered"),
    (8,  "2024-03-18", "Delivered"),
    (9,  "2024-04-01", "Pending"),
    (10, "2024-04-15", "Delivered"),
    (1,  "2024-04-22", "Delivered"),
    (3,  "2024-05-05", "Shipped"),
    (5,  "2024-05-19", "Delivered"),
    (2,  "2024-06-02", "Delivered"),
    (4,  "2024-06-20", "Delivered"),
    (7,  "2024-07-08", "Delivered"),
    (6,  "2024-07-25", "Cancelled"),
    (8,  "2024-08-10", "Delivered"),
    (9,  "2024-08-28", "Delivered"),
    (10, "2024-09-05", "Delivered"),
    (1,  "2024-09-22", "Delivered"),
    (2,  "2024-10-10", "Shipped"),
    (3,  "2024-10-28", "Delivered"),
    (5,  "2024-11-11", "Delivered"),
    (7,  "2024-11-29", "Delivered"),
    (4,  "2024-12-05", "Delivered"),
    (6,  "2024-12-18", "Delivered"),
    (8,  "2024-12-26", "Delivered"),
]

ORDER_ITEMS = [
    # (order_id, product_id, quantity, unit_price)
    (1,  1, 1, 2499.00),
    (1,  5, 3,  499.00),
    (2,  3, 2, 1799.00),
    (2,  4, 1,  899.00),
    (3,  2, 1, 4999.00),
    (4,  6, 2,  649.00),
    (4,  9, 3,  399.00),
    (5,  8, 1, 1999.00),
    (5,  7, 1, 1499.00),
    (6,  5, 5,  499.00),
    (7,  10,1, 3499.00),
    (7,  6, 2,  649.00),
    (8,  1, 2, 2499.00),
    (9,  3, 1, 1799.00),
    (10, 2, 1, 4999.00),
    (11, 4, 3,  899.00),
    (11, 5, 2,  499.00),
    (12, 7, 1, 1499.00),
    (12, 8, 2, 1999.00),
    (13, 9, 4,  399.00),
    (13, 1, 1, 2499.00),
    (14, 10,1, 3499.00),
    (14, 6, 1,  649.00),
    (15, 3, 2, 1799.00),
    (15, 4, 2,  899.00),
    (16, 2, 1, 4999.00),
    (17, 5, 3,  499.00),
    (18, 1, 1, 2499.00),
    (18, 7, 2, 1499.00),
    (19, 8, 1, 1999.00),
    (20, 9, 5,  399.00),
    (21, 10,1, 3499.00),
    (21, 6, 3,  649.00),
    (22, 3, 1, 1799.00),
    (23, 2, 1, 4999.00),
    (23, 5, 4,  499.00),
    (24, 1, 2, 2499.00),
    (24, 4, 1,  899.00),
    (25, 7, 1, 1499.00),
    (25, 8, 2, 1999.00),
    (26, 10,1, 3499.00),
    (26, 9, 2,  399.00),
    (27, 6, 4,  649.00),
    (27, 5, 5,  499.00),
    (28, 2, 1, 4999.00),
    (28, 3, 1, 1799.00),
]


def main():
    print("🔌 Connecting to MySQL server ...")
    root_conn = get_root_connection()
    root_cur  = root_conn.cursor()

    db_name = DB_CONFIG["database"]
    print(f"📦 Creating database `{db_name}` if it doesn't exist ...")
    root_cur.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")
    root_cur.execute(f"USE `{db_name}`")

    print("🏗️  Creating tables ...")
    for ddl in [CREATE_CUSTOMERS, CREATE_PRODUCTS, CREATE_ORDERS, CREATE_ORDER_ITEMS]:
        root_cur.execute(ddl)

    # --- Insert seed data only if tables are empty ---
    root_cur.execute("SELECT COUNT(*) FROM customers")
    if root_cur.fetchone()[0] == 0:
        print("🌱 Seeding customers ...")
        root_cur.executemany(
            "INSERT INTO customers (name,email,city,state,joined_date) VALUES (%s,%s,%s,%s,%s)",
            CUSTOMERS
        )

        print("🌱 Seeding products ...")
        root_cur.executemany(
            "INSERT INTO products (name,category,price,stock) VALUES (%s,%s,%s,%s)",
            PRODUCTS
        )

        print("🌱 Seeding orders ...")
        root_cur.executemany(
            "INSERT INTO orders (customer_id,order_date,status) VALUES (%s,%s,%s)",
            ORDERS
        )

        print("🌱 Seeding order_items ...")
        root_cur.executemany(
            "INSERT INTO order_items (order_id,product_id,quantity,unit_price) VALUES (%s,%s,%s,%s)",
            ORDER_ITEMS
        )

        root_conn.commit()
        print("✅ Seed data inserted successfully!")
    else:
        print("ℹ️  Tables already contain data — skipping seed.")

    root_cur.close()
    root_conn.close()
    print("🎉 Database setup complete! You can now run:  python app.py")


if __name__ == "__main__":
    main()
