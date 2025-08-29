
import os
import pandas as pd
import streamlit as st

from src.data_utils import load_data, clean_data, CSV_PATH
from src.plots import line_over_time

st.set_page_config(page_title="COVID-19 Global Data Tracker", layout="wide")

st.title("COVID-19 Global Data Tracker")
st.markdown("Interactive exploration of OWID COVID-19 data.")

if not os.path.exists(CSV_PATH):
    st.info("Data file not found. Click the button below to download the latest OWID dataset.")
    if st.button("⬇️ Download Data"):
        from src.data_utils import download_data
        download_data()

df = load_data()
df = clean_data(df)

countries = sorted(df["location"].unique().tolist())
default_countries = ["Kenya", "United States", "India"]
default_countries = [c for c in default_countries if c in countries]

selected_countries = st.sidebar.multiselect("Select countries", countries, default=default_countries)
y_metric = st.sidebar.selectbox("Metric", ["total_cases", "total_deaths", "new_cases", "new_deaths", "total_vaccinations"])
st.sidebar.caption("Tip: Use total_* for cumulative trends, new_* for daily changes.")

st.subheader(f"{y_metric.replace('_',' ').title()} over time")

st.pyplot(line_over_time(df, selected_countries, y_metric, title=None))
