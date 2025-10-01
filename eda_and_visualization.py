"""
Exploratory Data Analysis (Time series + categorical)
Generates several PNG plots saved in outputs/
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sqlite3
import os
from statsmodels.tsa.seasonal import seasonal_decompose

DB_PATH = "coffee_sales.db"
OUT_DIR = "outputs"

def ensure_outdir():
    os.makedirs(OUT_DIR, exist_ok=True)

def load_sales(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT * FROM sales", conn, parse_dates=['date','datetime'])
    conn.close()
    return df

def time_series_plots(df):
    ensure_outdir()
    # aggregate daily
    daily = df.set_index('date').resample('D')['money'].sum().rename('sales').reset_index()
    daily.to_csv(os.path.join(OUT_DIR,"daily_sales.csv"), index=False)

    # plot daily sales and 7-day rolling mean
    plt.figure(figsize=(12,5))
    plt.plot(daily['date'], daily['sales'], label='daily sales')
    plt.plot(daily['date'], daily['sales'].rolling(7).mean(), label='7-day MA')
    plt.title("Daily Sales (money)")
    plt.xlabel("Date"); plt.ylabel("Sales")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR,"daily_sales.png"))
    plt.close()

    # Seasonal decomposition (weekly period ~7)
    try:
        decomp = seasonal_decompose(daily.set_index('date')['sales'].fillna(0), model='additive', period=7)
        decomp.plot().suptitle("Seasonal Decompose (weekly period=7)")
        plt.tight_layout()
        plt.savefig(os.path.join(OUT_DIR,"seasonal_decompose.png"))
        plt.close()
    except Exception as e:
        print("Seasonal decomposition failed:", e)

def categorical_plots(df):
    ensure_outdir()
    # Top coffee items by revenue and by count
    agg = df.groupby('coffee_name').agg(revenue=('money','sum'), count=('transaction_id','count')).sort_values('revenue', ascending=False)
    agg.to_csv(os.path.join(OUT_DIR,"coffee_agg.csv"))

    plt.figure(figsize=(10,5))
    agg['revenue'].plot(kind='bar')
    plt.title("Revenue by Coffee Type")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR,"revenue_by_coffee.png"))
    plt.close()

    plt.figure(figsize=(10,5))
    agg['count'].plot(kind='bar')
    plt.title("Count by Coffee Type")
    plt.ylabel("Transactions")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR,"count_by_coffee.png"))
    plt.close()

def weekday_hour_patterns(df):
    ensure_outdir()
    df['weekday'] = df['date'].dt.day_name()
    dow = df.groupby('weekday')['money'].sum().reindex(['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'])
    plt.figure(figsize=(8,4))
    dow.plot(kind='bar')
    plt.title("Sales by Weekday")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR,"sales_by_weekday.png"))
    plt.close()

if __name__ == "__main__":
    df = load_sales()
    time_series_plots(df)
    categorical_plots(df)
    weekday_hour_patterns(df)
    print("EDA outputs saved to outputs/ (daily_sales.png, revenue_by_coffee.png, etc.)")
