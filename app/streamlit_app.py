from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="IT Help-Desk Ticket Analysis | NexaTech Solutions",
    page_icon="🎫",
    layout="wide",
)

DATA_PATH = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "clean"
    / "helpdesk_tickets_cleaned.csv"
)


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df_loaded = pd.read_csv(path)
    df_loaded["Created_At"] = pd.to_datetime(df_loaded["Created_At"])
    df_loaded["Resolved_At"] = pd.to_datetime(df_loaded["Resolved_At"], errors="coerce")
    df_loaded["Created_Date"] = df_loaded["Created_At"].dt.date
    return df_loaded


df = load_data(DATA_PATH)

st.title("🎫 IT Help-Desk Ticket Analysis — NexaTech Solutions")
st.caption(
    "Academic Analytics Dashboard • Source: data/clean/helpdesk_tickets_cleaned.csv "
    "(Synthetic dataset, n = 5,000; NexaTech Solutions project context)"
)

# Sidebar Filters
st.sidebar.header("Filter Tickets")

min_date = df["Created_Date"].min()
max_date = df["Created_Date"].max()
date_range = st.sidebar.date_input(
    "Created Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date,
)
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

all_departments = sorted(df["Department"].dropna().unique())
all_regions = sorted(df["Region"].dropna().unique())
priority_order = ["Critical", "High", "Medium", "Low"]
all_priorities = [p for p in priority_order if p in df["Priority"].unique()]
all_categories = sorted(df["Issue_Category"].dropna().unique())
all_statuses = sorted(df["Status"].dropna().unique())

departments = st.sidebar.multiselect("Department", all_departments, default=all_departments)
regions = st.sidebar.multiselect("Region", all_regions, default=all_regions)
priorities = st.sidebar.multiselect("Priority", all_priorities, default=all_priorities)
categories = st.sidebar.multiselect("Issue Category", all_categories, default=all_categories)
statuses = st.sidebar.multiselect("Status", all_statuses, default=all_statuses)

filtered = df[
    (df["Created_Date"] >= start_date)
    & (df["Created_Date"] <= end_date)
    & df["Department"].isin(departments)
    & df["Region"].isin(regions)
    & df["Priority"].isin(priorities)
    & df["Issue_Category"].isin(categories)
    & df["Status"].isin(statuses)
]

resolved = filtered[filtered["Status"] == "Resolved"]
sla_met = int((resolved["SLA_Status"] == "Met").sum())
sla_breached = int((resolved["SLA_Status"] == "Breached").sum())
sla_denom = sla_met + sla_breached
sla_rate = (sla_met / sla_denom * 100) if sla_denom else 0.0
avg_resolution = resolved["Resolution_Hours"].mean() if len(resolved) else float("nan")
avg_satisfaction = resolved["Satisfaction_Rating"].mean() if len(resolved) else float("nan")

# KPI Cards (2 rows of 4)
st.subheader("Executive KPI Overview")
r1c1, r1c2, r1c3, r1c4 = st.columns(4)
r1c1.metric("Total Tickets", f"{len(filtered):,}")
r1c2.metric("Resolved Tickets", f"{len(resolved):,}")
r1c3.metric("Open Tickets", f"{int((filtered['Status'] == 'Open').sum()):,}")
r1c4.metric("Pending Tickets", f"{int((filtered['Status'] == 'Pending').sum()):,}")

r2c1, r2c2, r2c3, r2c4 = st.columns(4)
r2c1.metric("SLA Compliance %", f"{sla_rate:.2f}%", help=f"SLA Met: {sla_met:,} | Breached: {sla_breached:,}")
r2c2.metric("SLA Breached Tickets", f"{sla_breached:,}")
r2c3.metric("Avg Resolution Hours", f"{avg_resolution:.2f}" if pd.notna(avg_resolution) else "N/A")
r2c4.metric("Avg Satisfaction (/5)", f"{avg_satisfaction:.2f}/5" if pd.notna(avg_satisfaction) else "N/A")

st.divider()

if filtered.empty:
    st.warning("No tickets match the selected filters. Adjust sidebar filters to view charts.")
else:
    # Row 1: Monthly Trend & Status Distribution
    col_a, col_b = st.columns([2, 1])
    with col_a:
        st.subheader("Monthly Ticket Trend")
        monthly = (
            filtered.assign(Month=filtered["Created_At"].dt.to_period("M").astype(str))
            .groupby("Month", as_index=False)["Ticket_ID"]
            .count()
            .rename(columns={"Ticket_ID": "Tickets"})
        )
        fig_month = px.line(
            monthly,
            x="Month",
            y="Tickets",
            markers=True,
            text="Tickets",
            color_discrete_sequence=["#0E7490"],
        )
        fig_month.update_traces(textposition="top center")
        fig_month.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_month, width="stretch")

    with col_b:
        st.subheader("Ticket Status Distribution")
        status_df = (
            filtered["Status"]
            .value_counts()
            .reset_index()
        )
        status_df.columns = ["Status", "Tickets"]
        fig_status = px.pie(
            status_df,
            names="Status",
            values="Tickets",
            hole=0.5,
            color="Status",
            color_discrete_map={"Resolved": "#059669", "Pending": "#D97706", "Open": "#2563EB"},
        )
        fig_status.update_traces(textinfo="label+percent")
        fig_status.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_status, width="stretch")

    # Row 2: Priority-Wise & Issue-Category Analysis
    col_c, col_d = st.columns(2)
    with col_c:
        st.subheader("Priority-Wise Ticket Analysis")
        prio_df = filtered["Priority"].value_counts().reindex(all_priorities, fill_value=0).reset_index()
        prio_df.columns = ["Priority", "Tickets"]
        fig_prio = px.bar(
            prio_df,
            x="Priority",
            y="Tickets",
            text="Tickets",
            color="Priority",
            color_discrete_map={
                "Critical": "#DC2626",
                "High": "#D97706",
                "Medium": "#2563EB",
                "Low": "#0E7490",
            },
        )
        fig_prio.update_traces(textposition="outside")
        fig_prio.update_layout(showlegend=False, margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_prio, width="stretch")

    with col_d:
        st.subheader("Issue-Category Analysis")
        cat_df = filtered["Issue_Category"].value_counts().reset_index()
        cat_df.columns = ["Issue_Category", "Tickets"]
        fig_cat = px.bar(
            cat_df.sort_values("Tickets"),
            x="Tickets",
            y="Issue_Category",
            orientation="h",
            text="Tickets",
            color_discrete_sequence=["#0E7490"],
        )
        fig_cat.update_traces(textposition="outside")
        fig_cat.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_cat, width="stretch")

    # Row 3: Department-Wise & Regional Analysis
    col_e, col_f = st.columns(2)
    with col_e:
        st.subheader("Department-Wise Analysis")
        dept_df = filtered["Department"].value_counts().reset_index()
        dept_df.columns = ["Department", "Tickets"]
        fig_dept = px.bar(
            dept_df.sort_values("Tickets"),
            x="Tickets",
            y="Department",
            orientation="h",
            text="Tickets",
            color_discrete_sequence=["#2563EB"],
        )
        fig_dept.update_traces(textposition="outside")
        fig_dept.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_dept, width="stretch")

    with col_f:
        st.subheader("Region-Wise Analysis")
        reg_df = filtered["Region"].value_counts().reset_index()
        reg_df.columns = ["Region", "Tickets"]
        fig_reg = px.bar(
            reg_df,
            x="Region",
            y="Tickets",
            text="Tickets",
            color_discrete_sequence=["#0F766E"],
        )
        fig_reg.update_traces(textposition="outside")
        fig_reg.update_layout(margin=dict(l=10, r=10, t=20, b=10), height=340)
        st.plotly_chart(fig_reg, width="stretch")

    # Row 4: SLA Compliance & Breach Analysis (Resolved Tickets Only)
    st.subheader("SLA Compliance & Breach Analysis (Resolved Tickets Only)")
    if resolved.empty:
        st.info("No resolved tickets in current selection for SLA and satisfaction breakdown.")
    else:
        col_g, col_h = st.columns(2)
        with col_g:
            sla_prio = (
                resolved.groupby("Priority", as_index=False)
                .agg(
                    SLA_Met=("SLA_Status", lambda s: int((s == "Met").sum())),
                    SLA_Breached=("SLA_Status", lambda s: int((s == "Breached").sum())),
                    Avg_Res_Hrs=("Resolution_Hours", "mean"),
                )
            )
            sla_prio["SLA_Compliance_Pct"] = (
                sla_prio["SLA_Met"] / (sla_prio["SLA_Met"] + sla_prio["SLA_Breached"]) * 100
            ).round(2)
            sla_prio["Priority"] = pd.Categorical(
                sla_prio["Priority"], categories=all_priorities, ordered=True
            )
            sla_prio = sla_prio.sort_values("Priority")
            fig_sla_p = px.bar(
                sla_prio,
                x="Priority",
                y="SLA_Compliance_Pct",
                text="SLA_Compliance_Pct",
                title="SLA Compliance % by Priority",
                color_discrete_sequence=["#0E7490"],
            )
            fig_sla_p.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
            fig_sla_p.update_layout(yaxis_range=[0, 100], margin=dict(l=10, r=10, t=40, b=10), height=340)
            st.plotly_chart(fig_sla_p, width="stretch")

        with col_h:
            breach_cat = (
                resolved[resolved["SLA_Status"] == "Breached"]
                .groupby("Issue_Category", as_index=False)["Ticket_ID"]
                .count()
                .rename(columns={"Ticket_ID": "Breached_Tickets"})
                .sort_values("Breached_Tickets")
            )
            fig_br_c = px.bar(
                breach_cat,
                x="Breached_Tickets",
                y="Issue_Category",
                orientation="h",
                text="Breached_Tickets",
                title="SLA Breached Tickets by Issue Category",
                color_discrete_sequence=["#DC2626"],
            )
            fig_br_c.update_traces(textposition="outside")
            fig_br_c.update_layout(margin=dict(l=10, r=10, t=40, b=10), height=340)
            st.plotly_chart(fig_br_c, width="stretch")

    st.divider()
    st.subheader("Ticket Data Preview & Export")
    st.caption(f"Showing {len(filtered):,} filtered ticket records (satisfaction ratings apply to resolved tickets only).")
    st.dataframe(filtered.drop(columns=["Created_Date"]), width="stretch", height=320)

    csv_bytes = filtered.drop(columns=["Created_Date"]).to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Tickets (CSV)",
        data=csv_bytes,
        file_name="filtered_helpdesk_tickets.csv",
        mime="text/csv",
    )

st.caption("Prepared by Saanvi Saxena | B.Tech CSE Section 24 | Roll No: 2500320100960 • Synthetic Academic Dataset")
