"""
Functions to query specific customer purchases and produce summaries.
"""
import sqlite3
import pandas as pd

DB_PATH = "coffee_sales.db"

def get_customer_purchases(customer_id, db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    q = """
    SELECT date, datetime, coffee_name, money, cash_type
    FROM sales
    WHERE customer_id = ?
    ORDER BY date DESC;
    """
    df = pd.read_sql(q, conn, params=(customer_id,), parse_dates=['date','datetime'])
    conn.close()
    return df

def top_customers(limit=10, db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    q = """
    SELECT customer_id, SUM(money) as revenue, COUNT(*) as purchases
    FROM sales
    GROUP BY customer_id
    ORDER BY revenue DESC
    LIMIT ?;
    """
    df = pd.read_sql(q, conn, params=(limit,))
    conn.close()
    return df

if __name__ == "__main__":
    print(top_customers(5))
    # Example: show purchases for a card id
    example = "ANON-0000-0000-0001"
    print(get_customer_purchases(example).head())
