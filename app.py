import streamlit as st # type: ignore
import pandas as pd
import matplotlib.pyplot as plt

# --- Page Configuration ---
st.set_page_config(page_title="School Attendance", page_icon="🏫", layout="wide")

st.title("🏫 School Attendance Dashboard")
st.markdown("Monitor daily attendance across all classes.")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("attendance.csv")
    df["date"] = pd.to_datetime(df["date"])
    # Calculate the attendance rate per row
    df["rate"] = df["students_present"] / df["students_total"]
    return df

df = load_data()

# --- Sidebar: Date Range Slider ---
st.sidebar.header("Filters")
min_date = df["date"].min()
max_date = df["date"].max()

date_range = st.sidebar.slider(
    "Select Date Range",
    min_value=min_date.to_pydatetime(),
    max_value=max_date.to_pydatetime(),
    value=(min_date.to_pydatetime(), max_date.to_pydatetime()),
    format="YYYY-MM-DD"
)

# Filter the dataframe based on the slider
start_date, end_date = date_range
filtered_df = df[(df["date"] >= start_date) & (df["date"] <= end_date)]

# --- Top Metrics ---
if filtered_df.empty:
    st.warning("No data available for the selected date range.")
else:
    # Calculate overall rate
    total_present = filtered_df["students_present"].sum()
    total_students = filtered_df["students_total"].sum()
    overall_rate = total_present / total_students
    
    # Calculate best and worst classes
    class_rates = filtered_df.groupby("class_name").apply(
        lambda x: x["students_present"].sum() / x["students_total"].sum()
    )
    best_class = class_rates.idxmax()
    worst_class = class_rates.idxmin()
    
    # Display metrics in 3 columns
    col1, col2, col3 = st.columns(3)
    col1.metric("Overall Attendance Rate", f"{overall_rate:.1%}")
    col2.metric("Best Attending Class", f"{best_class} ({class_rates.max():.1%})")
    col3.metric("Worst Attending Class", f"{worst_class} ({class_rates.min():.1%})")
    
    st.markdown("---")
    
    # --- Line Chart: Attendance Over Time per Class ---
    st.subheader("📈 Attendance Trend by Class")
    
    # Group by date and class, then calculate the rate
    trend_df = filtered_df.groupby(["date", "class_name"]).apply(
        lambda x: x["students_present"].sum() / x["students_total"].sum()
    ).reset_index(name="rate")
    
    # Pivot so each class is a separate line
    pivot_df = trend_df.pivot(index="date", columns="class_name", values="rate")
    
    # Plot using Streamlit's native line_chart
    st.line_chart(pivot_df)
    
    # Optional: Show the raw data in an expander
    with st.expander("View Raw Data"):
        st.dataframe(filtered_df)