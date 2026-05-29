import pandas as pd
import numpy as np

def transform_data(df):
    df = df.drop_duplicates()
    df["wait_time_minutes"] = df["wait_time_minutes"].fillna(0)
    df["visit_date"] = pd.to_datetime(df["visit_date"])
    df["hospital"] = df["hospital"].str.strip()
    df["department"] = df["department"].str.strip()

    df["visit_hour"] = df["visit_date"].dt.hour
    df["visit_day"] = df["visit_date"].dt.day_name()

    conditions = [
        (df["wait_time_minutes"] < 30),
        (df["wait_time_minutes"] >= 30) & (df["wait_time_minutes"] < 60),
        (df["wait_time_minutes"] >= 60)
    ]

    values = ["Low", "Medium", "High"]
    df["wait_category"] = np.select(conditions, values, default="Unknown")

    return df
