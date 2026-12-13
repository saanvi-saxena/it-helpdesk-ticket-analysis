
# Power BI Dashboard Guide
## IT Help-Desk Ticket Analysis

### 1. Import the dataset

1. Open Power BI Desktop.
2. Select Home → Get Data → Text/CSV.
3. Select `data/clean/helpdesk_tickets_cleaned.csv`.
4. Click Transform Data.
5. Check column data types:
   - Created_At: Date/Time
   - Resolved_At: Date/Time
   - Resolution_Hours: Decimal Number
   - SLA_Hours: Whole Number
   - Satisfaction_Rating: Whole Number
6. Click Close & Apply.

### 2. Create a date table

Select Modeling → New Table and enter:

```DAX
DateTable =
CALENDAR(
    MIN(Tickets[Created_At]),
    MAX(Tickets[Created_At])
)
```

Create a relationship:
- DateTable[Date] → Tickets[Created_At]
- One-to-many relationship.
- Mark DateTable as the date table using DateTable[Date].

### 3. Create DAX measures

```DAX
Total Tickets =
COUNTROWS(Tickets)

Resolved Tickets =
CALCULATE(
    COUNTROWS(Tickets),
    Tickets[Status] = "Resolved"
)

Open Tickets =
CALCULATE(
    COUNTROWS(Tickets),
    Tickets[Status] = "Open"
)

SLA Met Tickets =
CALCULATE(
    COUNTROWS(Tickets),
    Tickets[SLA_Status] = "Met"
)

SLA Compliance =
DIVIDE(
    [SLA Met Tickets],
    CALCULATE(
        COUNTROWS(Tickets),
        Tickets[Status] = "Resolved"
    ),
    0
)

Average Resolution Hours =
AVERAGE(Tickets[Resolution_Hours])

Average Satisfaction =
AVERAGE(Tickets[Satisfaction_Rating])

SLA Breached Tickets =
CALCULATE(
    COUNTROWS(Tickets),
    Tickets[SLA_Status] = "Breached"
)
```

Format SLA Compliance as Percentage.

### 4. Suggested three-page report

#### Page 1: Overview
- Card: Total Tickets
- Card: Resolved Tickets
- Card: SLA Compliance
- Card: Average Satisfaction
- Line chart: Monthly Ticket Trend
- Donut chart: Tickets by Status

#### Page 2: Department and Region
- Bar chart: Tickets by Department
- Column chart: Tickets by Region
- Bar chart: Tickets by Issue Category
- Slicers: Department, Region

#### Page 3: SLA and Performance
- Bar chart: SLA Breaches by Priority
- Column chart: Average Resolution Hours by Team
- Bar chart: Satisfaction by Issue Category
- Slicers: Priority, Issue Category, Assigned Team

### 5. Formatting tips
- Use a dark navy or white background.
- Use blue for primary charts.
- Use orange for SLA warnings.
- Use green for SLA compliance.
- Keep titles clear and consistent.
- Avoid overcrowding the pages.

### Important modelling note
The current dataset has one flat Tickets table. This guide adds a separate date table, but it is not a full department/region/team star schema. A full star schema would require separate dimension tables.
