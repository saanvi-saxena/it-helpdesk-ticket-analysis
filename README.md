# IT Help-Desk Ticket Analysis – NexaTech Solutions

An end-to-end IT Help-Desk data analytics and business intelligence project analyzing **5,000 support tickets** across departments, regions, priorities, and issue categories using **Python, SQLite, Streamlit, and Microsoft Power BI Desktop**.

- **Student Name:** Saanvi Saxena
- **Roll Number:** 2500320100960
- **Admission Number:** 2025B01010686
- **Branch & Section:** B.Tech Computer Science and Engineering — Section 24 (2nd Year)
- **College:** ABES Engineering College (Academic Year: 2026–2027)
- **Organization Context:** NexaTech Solutions *(academic simulation using a synthetic dataset)*
- **GitHub Repository:** https://github.com/saanvi-saxena/it-helpdesk-ticket-analysis
- **Live Streamlit Dashboard:** https://it-ticket-analysis.streamlit.app *(publicly deployed on Streamlit Community Cloud)*
- **Final Project Report:** [`reports/IT_Helpdesk_Final_Report.docx`](reports/IT_Helpdesk_Final_Report.docx) | [`reports/IT_Helpdesk_Final_Report.pdf`](reports/IT_Helpdesk_Final_Report.pdf)

---

## Problem Statement

Internal IT support logs often contain data-quality anomalies (duplicate ticket IDs, missing department/region values, inconsistent category text, negative resolution durations, and out-of-range satisfaction ratings) as well as unresolved `Open` and `Pending` tickets. Without automated cleaning, relational validation, and interactive BI dashboards, management cannot accurately measure priority-tier SLA compliance or isolate category bottlenecks.

## Objectives

1. Clean and validate raw IT help-desk logs (`5,010` rows → `5,000` unique tickets) with a full data-quality audit trail.
2. Store cleaned records in a constrained SQLite database (`sql/helpdesk.db`) and execute analytical SQL queries.
3. Compute baseline KPIs and generate exploratory charts in Python.
4. Build an interactive Streamlit web dashboard (`app/streamlit_app.py`) with multi-dimensional filters and CSV export.
5. Build a four-page Power BI Desktop workbook (`powerbi/IT_Helpdesk_Dashboard.pbix`) with `DateTable` and 9 DAX measures.
6. Verify 100% numeric reconciliation across Python, SQLite, Streamlit, and Power BI.

---

## Verified Baseline Metrics

| Metric | Verified Value |
|---|---:|
| Raw Records (`data/raw/helpdesk_tickets.csv`) | 5,010 |
| Cleaned Records (`data/clean/helpdesk_tickets_cleaned.csv`) | 5,000 |
| Resolved Tickets | 3,711 (74.22%) |
| Pending Tickets | 779 (15.58%) |
| Open Tickets | 510 (10.20%) |
| SLA Met Tickets (Resolved) | 2,657 |
| SLA Breached Tickets (Resolved) | 1,054 |
| SLA Compliance % (`Met / Resolved`) | 71.60% |
| Average Resolution Time (Resolved) | 16.78 hours |
| Average Customer Satisfaction (Resolved) | 2.95 / 5 |

---

## Tools & Technologies Used

- **Python (`3.14`):** `pandas`, `numpy`, `matplotlib`, `plotly`
- **Relational Database:** SQLite (`sql/helpdesk.db`, `sql/schema.sql`, `sql/queries.sql`)
- **Web Dashboard:** Streamlit (`app/streamlit_app.py`, `.streamlit/config.toml`)
- **Business Intelligence:** Microsoft Power BI Desktop (`powerbi/IT_Helpdesk_Dashboard.pbix`), Power Query M, DAX (`powerbi/Measures.dax`)
- **Testing & QA:** Automated validation suite (`tests/test_pipeline.py`)

---

## Dataset Description & System Architecture

- **Source:** Synthetic IT help-desk ticket log covering `2026-01-01` to `2026-10-31` across 13 columns (`Ticket_ID`, `Created_At`, `Resolved_At`, `Department`, `Region`, `Priority`, `Issue_Category`, `Assigned_Team`, `Status`, `Resolution_Hours`, `SLA_Hours`, `SLA_Status`, `Satisfaction_Rating`).
- **Pipeline Flow:**
  `data/raw/helpdesk_tickets.csv` → `python/clean_data.py` → `data/clean/helpdesk_tickets_cleaned.csv` → `python/load_database.py` (`sql/helpdesk.db`) + `python/analysis.py` (`reports/kpis.json` & charts) + `tests/test_pipeline.py` (`6/6 PASS`) → `app/streamlit_app.py` & `powerbi/IT_Helpdesk_Dashboard.pbix`.

---

## Project Structure

```text
it-helpdesk-ticket-analysis/
├── .streamlit/
│   └── config.toml
├── app/
│   └── streamlit_app.py
├── data/
│   ├── clean/
│   │   └── helpdesk_tickets_cleaned.csv
│   └── raw/
│       └── helpdesk_tickets.csv
├── docs/
│   ├── PowerBI_Guide.md
│   └── PowerBI_Implementation.md
├── powerbi/
│   ├── IT_Helpdesk_Dashboard.pbix
│   ├── Measures.dax
│   └── README.md
├── python/
│   ├── analysis.py
│   ├── clean_data.py
│   ├── generate_data.py
│   └── load_database.py
├── reports/
│   ├── IT_Helpdesk_Final_Report.docx
│   ├── IT_Helpdesk_Final_Report.pdf
│   ├── kpis.json
│   ├── data_quality_log.csv
│   ├── test_results.csv
│   ├── sql_query_1.csv .. sql_query_7.csv
│   ├── by_category.png, by_region.png, monthly_trend.png, problem_area.png
│   └── screenshots/
│       ├── powerbi/
│       ├── streamlit/
│       └── vscode/
├── sql/
│   ├── helpdesk.db
│   ├── queries.sql
│   └── schema.sql
├── tests/
│   └── test_pipeline.py
├── .gitignore
├── README.md
└── requirements.txt
```

---

## Installation & Running Locally

```bash
git clone https://github.com/saanvi-saxena/it-helpdesk-ticket-analysis.git
cd it-helpdesk-ticket-analysis
pip install -r requirements.txt

# Run ETL, SQLite load, EDA, and automated validation
python python/clean_data.py
python python/load_database.py
python python/analysis.py
python tests/test_pipeline.py

# Launch interactive Streamlit dashboard
streamlit run app/streamlit_app.py
```

### Opening the Power BI Dashboard
1. Open [`powerbi/IT_Helpdesk_Dashboard.pbix`](powerbi/IT_Helpdesk_Dashboard.pbix) in **Microsoft Power BI Desktop**.
2. Click **Home → Refresh** if `data/clean/helpdesk_tickets_cleaned.csv` changes (update the CSV path under **Transform data → Data source settings** if moved to a different local directory).

---

## Dashboard Features & Screenshots

### Streamlit Web Dashboard (`app/streamlit_app.py`)
- **8 KPI Cards:** Total, Resolved, Open, Pending, SLA Compliance %, SLA Breached, Avg Resolution Hours, Avg Satisfaction.
- **6 Sidebar Filters:** Created Date Range, Department, Region, Priority, Issue Category, Status.
- **Interactive Charts & Export:** Monthly trend, status donut, priority/category/department/region breakdowns, SLA compliance & breach charts, searchable ticket table, and filtered CSV download.

![Streamlit Executive Overview](reports/screenshots/streamlit/01_overview_and_kpis.png)
![Streamlit Filtered Results (Priority = Critical)](reports/screenshots/streamlit/07_filtered_results_critical.png)

### Power BI Desktop Dashboard (`powerbi/IT_Helpdesk_Dashboard.pbix`)
- **4 Pages:** Overview, Ticket Analysis (with 5 slicers), SLA Analysis, and Customer Satisfaction & Resolution (with explicit Resolved-only scope note).

![Power BI Overview](reports/screenshots/powerbi/dashboard_overview.png)
![Power BI Ticket Analysis](reports/screenshots/powerbi/ticket_analysis.png)
![Power BI SLA Analysis](reports/screenshots/powerbi/sla_analysis.png)
![Power BI Satisfaction & Resolution](reports/screenshots/powerbi/satisfaction_analysis.png)

---

## Live Deployment (Streamlit Community Cloud)

- **Live Application URL:** https://it-ticket-analysis.streamlit.app
- **Platform:** Streamlit Community Cloud (connected to `saanvi-saxena/it-helpdesk-ticket-analysis`, branch `main`)
- **Entry Point:** `app/streamlit_app.py` (using dependencies in `requirements.txt` and theme configuration in `.streamlit/config.toml`)
- **Updating the Live App:** Any changes committed and pushed to `origin/main` on GitHub automatically trigger a redeployment on Streamlit Community Cloud. If deploying from a fork, sign in to [Streamlit Community Cloud](https://share.streamlit.io/), select the repository/branch and `app/streamlit_app.py`, and click **Deploy**.

---

## Limitations & Future Scope

- **Limitations:** Uses a synthetically generated academic dataset (`NexaTech Solutions` is a simulated organizational context); lacks analyst shift-capacity and cost-per-ticket fields; Power BI CSV refresh uses a local file path until updated under Data Source Settings.
- **Future Scope:** Connect directly to live ITSM REST APIs (Jira Service Management / ServiceNow), add ML-based SLA breach prediction at ticket intake, and schedule automated cloud refreshes.
