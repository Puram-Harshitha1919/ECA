import mysql.connector

# ─────────────────────────────────────────────────
#  Update the credentials below to match your MySQL
# ─────────────────────────────────────────────────
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "1234",   # <-- change this
    "database": "ecommerce_eca"
}


def get_connection():
    """Return a live MySQL connection using DB_CONFIG."""
    conn = mysql.connector.connect(**DB_CONFIG)
    return conn