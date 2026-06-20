import pandas as pd
# pyrefly: ignore [missing-import]
from prophet import Prophet

def forecast_sales(df):
    forecast_df = df[["Date", "Revenue"]].copy()
    forecast_df.columns = ["ds", "y"]

    # Ensure ds is a proper datetime and drop invalid rows
    forecast_df['ds'] = pd.to_datetime(forecast_df['ds'], errors='coerce')
    forecast_df = forecast_df.dropna(subset=['ds', 'y'])

    # Prophet requires at least 2 unique dates to fit a trend safely
    if forecast_df['ds'].nunique() < 2:
        return pd.DataFrame({'ds': [], 'yhat': []})

    try:
        model = Prophet()
        model.fit(forecast_df)
        future = model.make_future_dataframe(periods=30)
        forecast = model.predict(future)
        return forecast
    except Exception as e:
        # If Prophet fails for any internal mathematical reason (e.g. broadcast shape errors)
        return pd.DataFrame({'ds': [], 'yhat': []})