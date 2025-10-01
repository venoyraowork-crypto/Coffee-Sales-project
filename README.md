# Coffee-Sales-project
A data analytics and machine learning project built with Python, SQL, and Streamlit, using a real coffee shop sales dataset.
The project explores sales trends, customer insights, and future sales forecasting (daily/weekly/monthly).

Features

1. Data Engineering & SQL
Load raw CSV into a SQLite database (coffee_sales.db).
Create sales and customers tables for querying.
Example queries:
Monthly revenue trends.
Top 10 customers by spending.
Product popularity.

2. Exploratory Data Analysis (EDA)
Time-series analysis of daily sales.
Seasonal/weekly patterns.
Revenue by coffee type and weekday.
Automated plots saved in outputs/.

3. Sales Forecasting (ML/Stats)
Prophet → easy, robust forecasts with holiday/seasonality support.
ARIMA/SARIMA → classical time-series modeling.
(Optional) LSTM deep learning model with TensorFlow.
Predictions for next day / next week / next month sales.

4. Customer Insights
Query purchases for a specific customer (by card ID).
Segment customers by spending.
Track lifetime value and visit frequency.

5. Interactive Dashboard (Streamlit)
Visualize KPIs (revenue, transactions, customers).
Explore daily trends and top products.
Filter by date ranges.

Tech Stack

Python (Pandas, NumPy, Matplotlib, Seaborn)
SQL (SQLite) for structured storage and queries
Machine Learning: Prophet, ARIMA, LSTM
Dashboard: Streamlit
Other: scikit-learn, statsmodels, joblib

Run Dashboard
streamlit run streamlit_app.py
Search purchases by customer ID.

View top customers by revenue.
