
import sqlite3
import json
import pandas as pd

from pathlib import Path
from contextlib import closing
from datetime import datetime
from uuid import uuid4


# ============================================================
# 1. DATABASE CONFIGURATION
# ============================================================

DB_PATH = Path(__file__).resolve().parent / "fairlane.db"


def get_connection():

    connection = sqlite3.connect(
        DB_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row

    return connection


# ============================================================
# 2. CREATE DATABASE TABLES
# ============================================================

def initialize_database():

    with closing(get_connection()) as conn:

        with conn:

            conn.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    order_id TEXT PRIMARY KEY,
                    order_date TEXT NOT NULL,
                    order_data TEXT NOT NULL
                )
            """)

            conn.execute("""
                CREATE TABLE IF NOT EXISTS reviews (
                    customer_id TEXT PRIMARY KEY,
                    review_date TEXT NOT NULL,
                    rating INTEGER NOT NULL
                        CHECK(rating BETWEEN 1 AND 5),
                    review_text TEXT NOT NULL
                )
            """)


# ============================================================
# 3. SAVE CUSTOMER ORDERS
# ============================================================

def save_order(order):

    initialize_database()

    with closing(get_connection()) as conn:

        with conn:

            conn.execute(
                """
                INSERT OR IGNORE INTO orders (
                    order_id,
                    order_date,
                    order_data
                )
                VALUES (?, ?, ?)
                """,
                (
                    order["Order ID"],
                    order["Date"],
                    json.dumps(order)
                )
            )


# ============================================================
# 4. LOAD SAVED ORDERS
# ============================================================

def load_orders():

    initialize_database()

    with closing(get_connection()) as conn:

        rows = conn.execute("""
            SELECT order_data
            FROM orders
            ORDER BY order_date, order_id
        """).fetchall()

    return [
        json.loads(row["order_data"])
        for row in rows
    ]


# ============================================================
# 5. SAVE ORIGINAL MOCK REVIEWS
# ============================================================

def seed_reviews(reviews_df):

    initialize_database()

    with closing(get_connection()) as conn:

        with conn:

            for _, review in reviews_df.iterrows():

                conn.execute(
                    """
                    INSERT OR IGNORE INTO reviews (
                        customer_id,
                        review_date,
                        rating,
                        review_text
                    )
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        str(review["Customer ID"]),
                        pd.Timestamp(
                            review["Date"]
                        ).strftime("%Y-%m-%d"),
                        int(review["Rating"]),
                        str(review["Review"])
                    )
                )


# ============================================================
# 6. ADD NEW CUSTOMER REVIEWS
# ============================================================

def save_review(rating, review_text):

    review_text = review_text.strip()

    if not review_text:
        raise ValueError("Review cannot be empty.")

    if len(review_text) > 1500:
        raise ValueError("Review is too long.")

    if rating not in [1, 2, 3, 4, 5]:
        raise ValueError("Rating must be between 1 and 5.")

    initialize_database()

    customer_id = (
        "DEMO-" + uuid4().hex[:10].upper()
    )

    review_date = datetime.now().strftime(
        "%Y-%m-%d"
    )

    with closing(get_connection()) as conn:

        with conn:

            conn.execute(
                """
                INSERT INTO reviews (
                    customer_id,
                    review_date,
                    rating,
                    review_text
                )
                VALUES (?, ?, ?, ?)
                """,
                (
                    customer_id,
                    review_date,
                    int(rating),
                    review_text
                )
            )

    return customer_id


# ============================================================
# 7. LOAD CUSTOMER REVIEWS
# ============================================================

def load_reviews():

    initialize_database()

    with closing(get_connection()) as conn:

        reviews_df = pd.read_sql_query(
            """
            SELECT
                customer_id AS "Customer ID",
                review_date AS "Date",
                rating AS "Rating",
                review_text AS "Review"
            FROM reviews
            ORDER BY review_date, customer_id
            """,
            conn
        )

    reviews_df["Date"] = pd.to_datetime(
        reviews_df["Date"]
    )

    return reviews_df


# ============================================================
# 8. DATABASE STATISTICS
# ============================================================

def get_database_statistics():

    initialize_database()

    with closing(get_connection()) as conn:

        order_count = conn.execute(
            "SELECT COUNT(*) FROM orders"
        ).fetchone()[0]

        review_count = conn.execute(
            "SELECT COUNT(*) FROM reviews"
        ).fetchone()[0]

    return {
        "Saved Orders": order_count,
        "Saved Reviews": review_count,
        "Database Location": str(DB_PATH)
    }
