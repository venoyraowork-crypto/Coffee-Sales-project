"""
Forecast Daily / Weekly / Monthly sales with Prophet.
Produces CSVs with predictions and saves basic plots.
"""
import pandas as pd
import sqlite3
import os
from prophet import Prophet
import matplotlib.pyplot as plt

DB_PATH = "coffee_sales.db"
OUT_DIR = "outputs/forecasts_prophet"
os.makedirs(OUT_DIR, exist_ok=True)

def load_daily(db_path=DB_PATH):
    conn = sqlite3.connect(db_path)
    df = pd.read_sql("SELECT date, money FROM sales", conn, parse_dates=['date'])
    conn.close()
    daily = df.set_index('date').resample('D')['money'].sum().reset_index()
    daily.columns = ['ds','y']
    return daily

def fit_and_forecast(daily, periods=30, freq='D', model_name="daily"):
    m = Prophet(yearly_seasonality=True, weekly_seasonality=True, daily_seasonality=False)
    m.add_country_holidays(country_name='US')  # optional: adjust country if needed
    m.fit(daily)
    future = m.make_future_dataframe(periods=periods, freq=freq)
    forecast = m.predict(future)
    # Save forecast CSV
    forecast[['ds','yhat','yhat_lower','yhat_upper']].to_csv(os.path.join(OUT_DIR,f"{model_name}_forecast.csv"), index=False)
    # Plot
    fig = m.plot(forecast)
    fig.savefig(os.path.join(OUT_DIR,f"{model_name}_forecast.png"))
    plt.close(fig)
    # Component plot
    fig2 = m.plot_components(forecast)
    fig2.savefig(os.path.join(OUT_DIR,f"{model_name}_components.png"))
    plt.close(fig2)
    return forecast

if __name__ == "__main__":
    daily = load_daily()
    # Next day (1), next week (7), next month (30)
    fit_and_forecast(daily, periods=7, model_name="next_7_days")
    fit_and_forecast(daily, periods=30, model_name="next_30_days")
    print("Prophet forecasts saved to outputs/forecasts_prophet/")
