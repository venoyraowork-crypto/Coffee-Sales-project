"""
Coffee Sales Dashboard
Run: streamlit run streamlit_app.py
"""

import streamlit as st
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import os

DB_PATH = "coffee_sales.db"

# --- Helpers ---
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM sales", conn, parse_dates=['date','datetime'])
    conn.close()
    return df

def load_customers():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM customers", conn, parse_dates=['first_purchase','last_purchase'])
    conn.close()
    return df

# --- App ---
st.set_page_config(page_title="Coffee Sales Dashboard", layout="wide")
st.title("☕ Coffee Sales Dashboard")

df = load_data()
customers = load_customers()

# Sidebar filters
st.sidebar.header("Filters")
min_date = st.sidebar.date_input("Start date", df['date'].min().date())
max_date = st.sidebar.date_input("End date", df['date'].max().date())
mask = (df['date'] >= pd.to_datetime(min_date)) & (df['date'] <= pd.to_datetime(max_date))
dff = df[mask]

# --- KPIs ---
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${dff['money'].sum():,.2f}")
col2.metric("Transactions", int(dff.shape[0]))
col3.metric("Unique Customers", dff['customer_id'].nunique())

# --- Daily Sales ---
st.subheader("Daily Sales")
daily = dff.set_index('date').resample('D')['money'].sum().reset_index()
fig, ax = plt.subplots(figsize=(10,4))
ax.plot(daily['date'], daily['money'], label="Daily Sales")
ax.plot(daily['date'], daily['money'].rolling(7).mean(), label="7-day MA", linestyle="--")
ax.set_ylabel("Revenue")
ax.legend()
st.pyplot(fig)

# --- Top Coffee Types ---
st.subheader("Top Coffee Types")
coffee_rev = dff.groupby('coffee_name')['money'].sum().sort_values(ascending=False).head(10)
st.bar_chart(coffee_rev)

# --- Sales by Weekday ---
st.subheader("Sales by Weekday")
dff['weekday'] = dff['date'].dt.day_name()
weekday_rev = dff.groupby('weekday')['money'].sum().reindex(
    ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
)
st.bar_chart(weekday_rev)

# --- Customer Explorer ---
st.subheader("Customer Explorer")
cid = st.text_input("Enter Customer ID (or type CASH for cash customers):")
if cid:
    cust_df = dff[dff['customer_id'] == cid].sort_values('date', ascending=False)
    if cust_df.empty:
        st.warning("No purchases found for this customer in the selected date range.")
    else:
        st.success(f"{len(cust_df)} purchases found for {cid}.")
        st.dataframe(cust_df[['date','datetime','coffee_name','money','cash_type']])

# --- Customers Table ---
st.subheader("Top Customers (All Time)")
st.dataframe(customers.sort_values('total_spent', ascending=False).head(10))
