
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="IT Help-Desk Analysis",
    page_icon="🎫",
    layout="wide"
)

st.title("IT Help-Desk Ticket Analysis")
st.caption("Data source: Synthetic IT help-desk dataset generated using Python.")

df = pd.read_csv("data/clean/helpdesk_tickets_cleaned.csv")
df["Created_At"] = pd.to_datetime(df["Created_At"])

# Sidebar filters
st.sidebar.header("Filter Tickets")

regions = st.sidebar.multiselect(
    "Region",
    sorted(df["Region"].dropna().unique()),
    default=sorted(df["Region"].dropna().unique())
)

priorities = st.sidebar.multiselect(
    "Priority",
    sorted(df["Priority"].dropna().unique()),
    default=sorted(df["Priority"].dropna().unique())
)

departments = st.sidebar.multiselect(
    "Department",
    sorted(df["Department"].dropna().unique()),
    default=sorted(df["Department"].dropna().unique())
)

filtered = df[
    df["Region"].isin(regions)
    & df["Priority"].isin(priorities)
    & df["Department"].isin(departments)
]

resolved = filtered[filtered["Status"] == "Resolved"]

# KPI calculations
total = len(filtered)
sla_rate = (
    (resolved["SLA_Status"] == "Met").mean() * 100
    if len(resolved) else 0
)
avg_resolution = resolved["Resolution_Hours"].mean()
avg_satisfaction = resolved["Satisfaction_Rating"].mean()

# Four KPI tiles
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Tickets", f"{total:,}")
c2.metric("SLA Compliance", f"{sla_rate:.2f}%")
c3.metric(
    "Avg Resolution Hours",
    f"{avg_resolution:.2f}" if pd.notna(avg_resolution) else "N/A"
)
c4.metric(
    "Avg Satisfaction",
    f"{avg_satisfaction:.2f}/5" if pd.notna(avg_satisfaction) else "N/A"
)

st.divider()

# Chart 1: Monthly trend
st.subheader("Monthly Ticket Trend")
monthly = filtered.groupby(
    filtered["Created_At"].dt.to_period("M").astype(str)
).size()
st.line_chart(monthly)

# Chart 2: Tickets by category
st.subheader("Tickets by Issue Category")
category = filtered["Issue_Category"].value_counts()
st.bar_chart(category)

# Chart 3: Tickets by priority
st.subheader("Tickets by Priority")
priority = filtered["Priority"].value_counts()
st.bar_chart(priority)

st.subheader("Ticket Records")
st.dataframe(filtered, use_container_width=True)

st.caption("This dashboard uses synthetic data for academic analysis.")
