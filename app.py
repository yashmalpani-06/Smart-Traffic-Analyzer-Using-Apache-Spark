import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page settings
st.set_page_config(page_title="Traffic Analyzer", layout="wide")

# Title
st.title("Traffic Analysis Dashboard")
st.write("This dashboard provides insights into traffic patterns, peak hours, congestion levels, and the impact of weather conditions.")

# Load data
df = pd.read_csv("Metro_Interstate_Traffic_Volume.csv")
df['date_time'] = pd.to_datetime(df['date_time'])

# Feature engineering
df['hour'] = df['date_time'].dt.hour
df['day'] = df['date_time'].dt.dayofweek

# Sidebar filters
st.sidebar.header("Filters")

weather = st.sidebar.selectbox("Weather Condition", df['weather_main'].unique())

traffic_range = st.sidebar.slider(
    "Traffic Volume Range",
    int(df['traffic_volume'].min()),
    int(df['traffic_volume'].max()),
    (0, 5000)
)

filtered_df = df[
    (df['weather_main'] == weather) &
    (df['traffic_volume'] >= traffic_range[0]) &
    (df['traffic_volume'] <= traffic_range[1])
]

# KPI Section
st.subheader("Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Records", len(filtered_df))
col2.metric("Average Traffic", int(filtered_df['traffic_volume'].mean()))
col3.metric("Maximum Traffic", int(filtered_df['traffic_volume'].max()))

st.markdown("---")

# -----------------------------
# Peak Hour Analysis
# -----------------------------
st.subheader("Peak Hour Analysis")

st.caption("This plot shows how traffic volume changes throughout the day. It helps identify peak traffic hours.")

peak_hour = filtered_df.groupby('hour')['traffic_volume'].mean()

fig1, ax1 = plt.subplots(figsize=(5, 3))
ax1.plot(peak_hour.index, peak_hour.values)
ax1.set_xlabel("Hour of Day")
ax1.set_ylabel("Average Traffic Volume")

st.pyplot(fig1)

# -----------------------------
# Day-wise Analysis
# -----------------------------
st.subheader("Day-wise Traffic")

st.caption("This chart compares traffic across different days of the week.")

day_traffic = filtered_df.groupby('day')['traffic_volume'].mean()

fig2, ax2 = plt.subplots(figsize=(5, 3))
ax2.bar(day_traffic.index, day_traffic.values)
ax2.set_xlabel("Day (0 = Monday)")
ax2.set_ylabel("Average Traffic")

st.pyplot(fig2)

# -----------------------------
# Weather Impact
# -----------------------------
st.subheader("Weather Impact")

st.caption("This visualization shows how traffic varies under different weather conditions.")

weather_impact = df.groupby('weather_main')['traffic_volume'].mean()

fig3, ax3 = plt.subplots(figsize=(5, 3))
ax3.bar(weather_impact.index, weather_impact.values)
ax3.set_xticklabels(weather_impact.index, rotation=45)
ax3.set_xlabel("Weather Condition")
ax3.set_ylabel("Average Traffic")

st.pyplot(fig3)

# -----------------------------
# Congestion Detection
# -----------------------------
st.subheader("Congestion Detection")

st.caption("Records where traffic volume is significantly high are highlighted below.")

congestion = filtered_df[filtered_df['traffic_volume'] > 4000]

st.write(f"Number of high traffic records: {len(congestion)}")

st.dataframe(congestion.head(10))

# -----------------------------
# Raw Data
# -----------------------------
st.subheader("Data Preview")

if st.checkbox("Show data"):
    st.dataframe(filtered_df.head(50))