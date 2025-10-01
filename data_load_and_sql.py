"""
Load Coffee_Sales.csv, do minimal cleaning, create SQLite DB with 'sales' and derived 'customers' table.
"""
import pandas as pd
import sqlite3
import os

CSV_PATH = "Coffee_Sales.csv"
DB_PATH = "coffee_sales.db"

def load_and_create_db(csv_path=CSV_PATH, db_path=DB_PATH):
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"{csv_path} not found. Put your CSV in the same folder.")
    # Read CSV
    df = pd.read_csv(csv_path)
    # Parse dates
    df['date'] = pd.to_datetime(df['date'])
    df['datetime'] = pd.to_datetime(df['datetime'])
    # Normalize customer id: use 'card' when present, otherwise 'CASH'
    df['customer_id'] = df['card'].fillna('CASH')
    # Add transaction id
    df = df.reset_index().rename(columns={'index':'transaction_id'})
    df['transaction_id'] = df['transaction_id'] + 1

    # Ensure money is numeric
    df['money'] = pd.to_numeric(df['money'], errors='coerce').fillna(0.0)

    # Write to sqlite
    conn = sqlite3.connect(db_path)
    df.to_sql('sales', conn, if_exists='replace', index=False)

    # Create customers aggregate table
    customers = df.groupby('customer_id').agg(
        purchases=('transaction_id','count'),
        total_spent=('money','sum'),
        first_purchase=('date','min'),
        last_purchase=('date','max')
    ).reset_index()
    customers.to_sql('customers', conn, if_exists='replace', index=False)

    conn.close()
    print(f"DB created at {db_path} with tables: sales, customers")
    return df

if __name__ == "__main__":
    load_and_create_db()
