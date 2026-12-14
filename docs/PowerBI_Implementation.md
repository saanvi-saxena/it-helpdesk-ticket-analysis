# Power BI Implementation Documentation
## IT Help-Desk Ticket Analysis – NexaTech Solutions

**Student Name:** Saanvi Saxena  
**Roll Number:** 2500320100960  
**Admission Number:** 2025B01010686  
**Branch / Section:** Computer Science and Engineering — Section 24  
**GitHub:** https://github.com/saanvi-saxena/it-helpdesk-ticket-analysis  

---

## 1. Purpose of Power BI Integration

While Python (`pandas`, `matplotlib`) and SQLite provide reproducible ETL, statistical KPI verification, and query outputs, **Power BI Desktop** delivers an executive-ready, interactive business intelligence layer. Stakeholders at NexaTech Solutions can slice ticket volumes, SLA compliance, resolution speed, and employee satisfaction across departments, regions, priorities, issue categories, and time windows in real time without writing code.

## 2. Dataset Import & Power Query M Pipeline

The cleaned dataset `data/clean/helpdesk_tickets_cleaned.csv` (`5,000` unique ticket records, `13` columns) is imported into a table named **`Tickets`** via Power Query M:

- **Encoding & Delimiter:** UTF-8 (`Encoding=65001`), comma-delimited CSV, headers promoted.
- **Explicit Column Data Types:**
  - `Ticket_ID`, `Department`, `Region`, `Priority`, `Issue_Category`, `Assigned_Team`, `Status`, `SLA_Status` → **Text**
  - `Created_At`, `Resolved_At` → **Date/Time** (`en-US` culture; 1,289 unresolved tickets retain `null` in `Resolved_At`)
  - `Resolution_Hours` → **Decimal Number** (`#,0.00`; 1,290 nulls for unresolved + 1 cleaned negative value)
  - `SLA_Hours`, `Satisfaction_Rating` → **Whole Number** (parsed safely from decimal-formatted strings such as `"5.0"` via `Int64.From(Number.FromText(..., "en-US"))`; 1,290 nulls for unresolved + 1 cleaned out-of-range rating)
- **Model Helper Columns:**
  - `Created_Date` = `DateTime.Date([Created_At])` (**Date**) — provides a clean midnight-aligned date key for the relationship with `DateTable[Date]` while preserving timestamp precision in `Created_At`.
  - `Priority_Sort` (hidden **Whole Number**) — sorts `Priority` as `Critical (1) → High (2) → Medium (3) → Low (4)`.

## 3. Data Model & Relationships

- **Tables:** `Tickets` (Fact, `5,000` rows) and `DateTable` (Calculated Date Dimension, `304` days from `2026-01-01` to `2026-10-31`).
- **`DateTable` Columns:** `Date` (Key), `Year`, `Month Number`, `Month` (sorted chronologically by hidden `YearMonthSort`), and `Quarter`.
- **Relationship:** `DateTable[Date]` (1) → `Tickets[Created_Date]` (*), active single-direction relationship.

## 4. DAX Measures

All nine measures are defined in the `Tickets` table (also exported in `powerbi/Measures.dax`):

1. `Total Tickets = COUNTROWS(Tickets)`
2. `Resolved Tickets = CALCULATE([Total Tickets], Tickets[Status] = "Resolved")`
3. `Open Tickets = CALCULATE([Total Tickets], Tickets[Status] = "Open")`
4. `Pending Tickets = CALCULATE([Total Tickets], Tickets[Status] = "Pending")`
5. `SLA Met Tickets = CALCULATE([Total Tickets], Tickets[Status] = "Resolved", Tickets[SLA_Status] = "Met")`
6. `SLA Breached Tickets = CALCULATE([Total Tickets], Tickets[Status] = "Resolved", Tickets[SLA_Status] = "Breached")`
7. `SLA Compliance % = DIVIDE([SLA Met Tickets], [SLA Met Tickets] + [SLA Breached Tickets], 0)`
8. `Average Resolution Hours = CALCULATE(AVERAGE(Tickets[Resolution_Hours]), Tickets[Status] = "Resolved")`
9. `Average Customer Satisfaction = CALCULATE(AVERAGE(Tickets[Satisfaction_Rating]), Tickets[Status] = "Resolved")`

## 5. Dashboard Architecture (4 Pages)

| Page | Title | Key Visuals & Controls |
|---|---|---|
| Page 1 | **Overview** | 7 KPI cards (`5,000` Total, `3,711` Resolved, `510` Open, `779` Pending, `71.60%` SLA, `16.78` Avg Hrs, `2.95` Avg Sat), Monthly Ticket Trend line chart, Ticket Status Distribution donut chart, Tickets by Priority, Tickets by Issue Category. |
| Page 2 | **Ticket Analysis** | 5 Slicers (`Department`, `Region`, `Priority`, `Issue_Category`, `Date` range) + Tickets by Department, Region, Issue Category, Priority, and Monthly Volume column chart. |
| Page 3 | **SLA Analysis** | 3 SLA KPI cards (`2,657` Met, `1,054` Breached, `71.60%`), SLA Compliance % by Priority, SLA Breached Tickets by Issue Category, Average Resolution Time by Priority, and SLA Status Distribution donut chart. |
| Page 4 | **Satisfaction & Resolution** | Average Customer Satisfaction & Average Resolution Hours cards, explicit **Resolved Tickets Only** scope notice, Average Satisfaction by Department & Issue Category, Average Resolution Time by Issue Category & Priority. |

## 6. Design System

- **Canvas:** 1280 × 720 (16:9), deep navy background (`#0B192C`), crisp white rounded visual cards (`#FFFFFF`, `#CBD5E1` border), teal (`#0E7490`) & royal blue (`#2563EB`) accents, emerald (`#059669`) for SLA Met, amber (`#D97706`) for Pending, and crimson (`#DC2626`) for SLA Breached.
- **Branding:** Header `"NexaTech Solutions | IT Help-Desk Analytics"` and footer `"Prepared by Saanvi Saxena | B.Tech CSE | Section 24 • Roll No: 2500320100960 • Dataset: NexaTech Help-Desk Tickets (n = 5,000)"` on every page.

## 7. Validation & Slicer Testing Results

### Baseline (No Slicers Selected)
All 9 KPI cards in Power BI Desktop matched `reports/kpis.json` and the cleaned CSV exactly:
- Total Tickets: `5,000` | Resolved: `3,711` | Open: `510` | Pending: `779`
- SLA Met: `2,657` | SLA Breached: `1,054` | SLA Compliance: `71.60%`
- Average Resolution Hours: `16.78` | Average Customer Satisfaction: `2.95/5`

### Interactive Slicer Tests (Page 2 & CSV Cross-Check)
- **Department Filter (`Engineering`):** `723` Total (`535` Resolved, `73` Open, `115` Pending), `400` Met, `135` Breached, `74.77%` SLA Compliance, `16.77` Avg Hrs, `2.92` Avg Satisfaction.
- **Priority Filter (`Critical`):** Verified directly in Power BI Desktop UI — Monthly Volume updated to `[132, 109, 144, 118, 144, 141, 134, 130, 131, 130]` summing to `1,313` tickets (`978` Resolved, `69.94%` SLA Compliance, `3.18` Avg Hrs).
- **Region Filter (`West`):** Verified dynamically across visuals — `1,284` Total tickets (`950` Resolved, `72.11%` SLA Compliance, `16.56` Avg Hrs).
- **Date Range Filter (`2026-06-01` to `2026-08-31`):** Verified directly in Power BI Desktop UI — Region totals updated to `[349, 394, 406, 363, 1]` summing to `1,513` tickets (`1,140` Resolved, `72.72%` SLA Compliance, `16.09` Avg Hrs).

## 8. Refreshing the Dashboard When CSV Changes

1. Run `python python/clean_data.py` to regenerate `data/clean/helpdesk_tickets_cleaned.csv`.
2. Open `powerbi/IT_Helpdesk_Dashboard.pbix` in Power BI Desktop.
3. Click **Home → Refresh** to reload the CSV and recalculate `DateTable` and all DAX measures.
4. Save the updated `.pbix` file (`Ctrl+S`).
