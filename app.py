import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
st.set_page_config(page_title="Air Quality Dashboard", layout="wide")
@st.cache_data
def load_data():
    df = pd.read_csv("data/city_day_clean.csv", parse_dates=["Date"])
    return df.sort_values(["City", "Date"])
df = load_data()
st.title("Air Quality Dashboard")

all_cities = sorted(df["City"].unique())
default_cities = [c for c in ["Delhi", "Mumbai"] if c in all_cities]
selected = st.sidebar.multiselect("Cities", all_cities, default=default_cities)

min_date = df["Date"].min().date()
max_date = df["Date"].max().date()
date_range = st.sidebar.date_input(
    "Date range", (min_date, max_date), min_value=min_date, max_value=max_date
)

# ---------- Handle bad selections ----------
if not selected:
    st.warning("Pick at least one city in the sidebar.")
    st.stop()

if len(date_range) != 2:
    st.info("Select both a start date and an end date.")
    st.stop()

start, end = date_range
data = df[
    df["City"].isin(selected)
    & (df["Date"] >= pd.Timestamp(start))
    & (df["Date"] <= pd.Timestamp(end))
]

if data.empty:
    st.warning("No data for this selection.")
    st.stop()

# ---------- Tabs ----------
tab1, tab2, tab3, tab4, tab5 = st.tabs(["AQI over time", "Compare cities", "PM2.5 and PM10", "High days", "Patterns"])

with tab1:
    smooth = st.checkbox("Show 30-day average", value=True)
    fig, ax = plt.subplots(figsize=(12, 5))
    for city in selected:
        c = data[data["City"] == city]
        y = c["AQI"].rolling(30, min_periods=10).mean() if smooth else c["AQI"]
        ax.plot(c["Date"], y, label=city, linewidth=1.2)
    ax.set_title("AQI over time")
    ax.set_xlabel("Date")
    ax.set_ylabel("AQI")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    st.pyplot(fig)

with tab2:
    avg = data.groupby("City")["AQI"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(avg.index, avg.values, color="steelblue")
    ax.set_title("Average AQI in selected period")
    ax.set_xlabel("Average AQI")
    ax.grid(True, axis="x", alpha=0.3)
    fig.tight_layout()
    st.pyplot(fig)

with tab3:
    city = st.selectbox("City for PM charts", selected)
    c = data[data["City"] == city]
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(c["Date"], c["PM2.5"], label="PM2.5", color="tab:red", linewidth=0.8)
    ax.plot(c["Date"], c["PM10"], label="PM10", color="tab:blue", linewidth=0.8)
    ax.set_title(f"PM2.5 and PM10 in {city}")
    ax.set_xlabel("Date")
    ax.set_ylabel("Concentration (ug/m3)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    st.pyplot(fig)
with tab4:
    city= st.selectbox("City", selected, key="high_city")
    c= data[data["City"] == city].dropna(subset=['AQI'])
    if len(c)<2:
        st.info("Not enough data for this city in the selected dates.")
    else:
        #A day is unusually high if AQI is greater than mean + k standard deviations
        k= st.slider("Standard deviations about the mean",1.0,3.0,0.2,0.5)
        threshold= c["AQI"].mean() + k*c["AQI"].std()
        high = c[c["AQI"]>threshold]

        col1, col2, col3 = st.columns(3)
        col1.metrics("Threshold AQI", f"{threshold:.0f}")
        col2.metrics("High days", len(high))
        col3.metrics("Share of days", f"{100 *len(high)/len(c):.1f}%")
        fig, ax = plt.subplots(figsize=(12,5))
        ax.plot(c["Date"], c["AQI"], linewidth=0.8, label="Daily AQI")
        ax.axhline(threshold, color="orange", linestyle="--", label="Threshold")
        ax.scatter(high["Date"], high["AQI"], color="red", s=15, label="Unusually high", zorder=3)
        ax.set_title(f"Unusually high AQI days in {city}")
        ax.set_xlabel("Date")
        ax.set_ylabel("AQI")
        ax.grid(True, alpha=0.3)
        ax.legend()
        fig.tight_layout()
        st.pyplot(fig)

        st.subheader("Highest days")
        top = high.sort_values("AQI", ascending=False).head(10)
        st.dataframe(top[["Date", "AQI", "PM2.5", "PM10"]])

with tab5:
    city = st.selectbox("City", selected, key="pattern_city")
    c = data[data["City"] == city].dropna(subset=["AQI"]).copy()

    if c.empty:
        st.info("No AQI data for this city in the selected dates.")
    else:
        view = st.radio("Pattern", ["By month", "By weekday"], horizontal=True)
        fig, ax = plt.subplots(figsize=(10, 5))

        if view == "By month":
            c["Month"] = c["Date"].dt.month
            monthly = c.groupby("Month")["AQI"].mean().reindex(range(1, 13))
            names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                     "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
            ax.bar(names, monthly.values, color="tab:orange")
            ax.set_xlabel("Month")
            ax.set_title(f"Average AQI by month in {city}")
        else:
            c["Weekday"] = c["Date"].dt.day_name()
            order = ["Monday", "Tuesday", "Wednesday", "Thursday",
                     "Friday", "Saturday", "Sunday"]
            weekly = c.groupby("Weekday")["AQI"].mean().reindex(order)
            ax.bar(order, weekly.values, color="tab:green")
            ax.set_xlabel("Weekday")
            ax.set_title(f"Average AQI by weekday in {city}")
            st.caption("Weekday differences are usually small. Seasonal differences are stronger.")

        ax.set_ylabel("Average AQI")
        ax.grid(True, axis="y", alpha=0.3)
        plt.setp(ax.get_xticklabels(), rotation=30)
        fig.tight_layout()
        st.pyplot(fig)