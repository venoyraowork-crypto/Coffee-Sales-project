"""
ARIMA forecasting using pmdarima auto_arima + statsmodels fallback.
"""
import sqlite3, os
import pandas as pd
import pmdarima as pm
from statsmodels.tsa.statespace.sarimax import SARIMAX
import matplotlib.pyplot as plt

DB_PATH = "coffee_sales.db"
OUT_DIR = "outputs/forecasts_arima"
os.makedirs(OUT_DIR, exist_ok=True)

def load_daily():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT date, money FROM sales", conn, parse_dates=['date'])
    conn.close()
    daily = df.set_index('date').resample('D')['money'].sum()
    return daily

def auto_arima_forecast(series, n_periods=30):
    # Auto ARIMA (this can be slow)
    model = pm.auto_arima(series, seasonal=True, m=7, error_action='ignore', suppress_warnings=True)
    print("Auto ARIMA summary:", model.summary())
    f, confint = model.predict(n_periods=n_periods, return_conf_int=True)
    index = pd.date_range(series.index[-1] + pd.Timedelta(days=1), periods=n_periods, freq='D')
    forecast = pd.DataFrame({'yhat': f, 'yhat_lower': confint[:,0], 'yhat_upper': confint[:,1]}, index=index)
    forecast.to_csv(os.path.join(OUT_DIR, "arima_forecast.csv"))
    # Plot
    plt.figure(figsize=(10,5))
    plt.plot(series[-90:], label='history')
    plt.plot(forecast.index, forecast['yhat'], label='forecast')
    plt.fill_between(forecast.index, forecast['yhat_lower'], forecast['yhat_upper'], alpha=0.2)
    plt.legend(); plt.title("ARIMA Forecast")
    plt.savefig(os.path.join(OUT_DIR,"arima_forecast.png"))
    plt.close()
    return forecast

if __name__ == "__main__":
    series = load_daily()
    forecast = auto_arima_forecast(series, n_periods=30)
    print("ARIMA forecast saved to", OUT_DIR)
