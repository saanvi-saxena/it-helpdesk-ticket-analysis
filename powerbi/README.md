# Power BI Dashboard — IT Help-Desk Ticket Analysis (NexaTech Solutions)

**Prepared by:** Saanvi Saxena  
**Roll Number:** 2500320100960  
**Admission Number:** 2025B01010686  
**Branch / Section:** Computer Science and Engineering — Section 24  

---

## Files in This Folder

- `IT_Helpdesk_Dashboard.pbix`: Complete, functional Power BI Desktop report with imported cleaned dataset (`5,000` records), `DateTable`, star-schema relationship, 9 DAX measures, custom dark-navy executive theme, and 4 interactive report pages.
- `Measures.dax`: Complete reference of all DAX measures and the `DateTable` calculated table expression.
- `README.md`: Quick guide to the model, pages, and data refresh workflow.

## Data Model Overview

- **Fact Table:** `Tickets` — imported from `../data/clean/helpdesk_tickets_cleaned.csv` via Power Query M (`Csv.Document`, UTF-8, `en-US` culture).
  - Helper column `Created_Date` (`DateTime.Date([Created_At])`) ensures an exact midnight-aligned join to `DateTable[Date]` while preserving full date/time precision in `Created_At`.
  - Helper column `Priority_Sort` (hidden) orders `Priority` cleanly as `Critical → High → Medium → Low`.
- **Dimension Table:** `DateTable` — DAX calculated calendar covering `2026-01-01` through `2026-10-31`, marked as a Date Table on `DateTable[Date]`.
- **Relationship:** `DateTable[Date]` (One) → `Tickets[Created_Date]` (Many), single-direction cross-filtering.

## Report Pages

1. **Overview (`Page 1`):** Seven KPI cards (`Total Tickets`, `Resolved Tickets`, `Open Tickets`, `Pending Tickets`, `SLA Compliance %`, `Average Resolution Hours`, `Average Customer Satisfaction`), Monthly Ticket Volume Trend, Ticket Status Distribution donut chart, Tickets by Priority, and Tickets by Issue Category.
2. **Ticket Analysis (`Page 2`):** Five interactive slicers (`Department`, `Region`, `Priority`, `Issue_Category`, and `Date` range) paired with Department, Region, Issue Category, Priority, and Monthly Volume charts.
3. **SLA Analysis (`Page 3`):** SLA Met (`2,657`), SLA Breached (`1,054`), and SLA Compliance (`71.60%`) KPI cards, SLA Compliance % by Priority, SLA Breached Tickets by Issue Category, Average Resolution Time by Priority, and SLA Status Distribution.
4. **Satisfaction & Resolution (`Page 4`):** Average Customer Satisfaction (`2.95/5`), Average Resolution Hours (`16.78`), explicit scope note confirming metrics apply to resolved tickets only (`3,711`), Satisfaction by Department & Category, and Resolution Time by Category & Priority.

## Baseline Validation Summary

| Metric | Expected (Python / CSV) | Observed in Power BI |
|---|---:|---:|
| Total Tickets | 5,000 | 5,000 |
| Resolved Tickets | 3,711 | 3,711 |
| Open Tickets | 510 | 510 |
| Pending Tickets | 779 | 779 |
| SLA Met Tickets | 2,657 | 2,657 |
| SLA Breached Tickets | 1,054 | 1,054 |
| SLA Compliance % | 71.60% | 71.60% |
| Average Resolution Hours | 16.78 | 16.78 |
| Average Customer Satisfaction | 2.95 / 5 | 2.95 / 5 |

## How to Open & Refresh

1. Open `powerbi/IT_Helpdesk_Dashboard.pbix` in **Microsoft Power BI Desktop**.
2. If `data/clean/helpdesk_tickets_cleaned.csv` is updated by running `python python/clean_data.py`, click **Home → Refresh** in Power BI Desktop.
3. If the project folder has moved to a different disk path, open **Transform data → Data source settings** (or **Advanced Editor** on the `Tickets` query) and update the file path to point to `data/clean/helpdesk_tickets_cleaned.csv`, then click **Close & Apply**.
