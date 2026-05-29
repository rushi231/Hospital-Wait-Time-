import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px
import os

DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD", "change_me")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME", "healthcare_analytics")

DB_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(DB_URL)

st.title("Healthcare Wait Time Dashboard")

df = pd.read_sql("SELECT * FROM fact_wait_times", engine)

st.metric("Average Wait Time", round(df["wait_time_minutes"].mean(),2))
st.metric("Total Records", len(df))

fig = px.bar(
    df.groupby("hospital")["wait_time_minutes"].mean().reset_index(),
    x="hospital",
    y="wait_time_minutes",
    title="Avg Wait Time by Hospital"
)

st.plotly_chart(fig)
