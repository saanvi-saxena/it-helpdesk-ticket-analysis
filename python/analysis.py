
import pandas as pd
import matplotlib.pyplot as plt
import json
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/clean/helpdesk_tickets_cleaned.csv")
df["Created_At"] = pd.to_datetime(df["Created_At"])

# Output folder
Path("reports").mkdir(exist_ok=True)

# Calculate KPIs
resolved = df[df["Status"] == "Resolved"]
total = len(df)

kpis = {
    "total_tickets": int(total),
    "resolved_tickets": int(len(resolved)),
    "open_tickets": int((df["Status"] == "Open").sum()),
    "pending_tickets": int((df["Status"] == "Pending").sum()),
    "sla_compliance_percent": round(
        (resolved["SLA_Status"] == "Met").mean() * 100, 2
    ),
    "sla_breached_tickets": int(
        (resolved["SLA_Status"] == "Breached").sum()
    ),
    "average_resolution_hours": round(
        resolved["Resolution_Hours"].mean(), 2
    ),
    "average_satisfaction": round(
        resolved["Satisfaction_Rating"].mean(), 2
    )
}

with open("reports/kpis.json", "w") as f:
    json.dump(kpis, f, indent=4)

print("PROJECT KPIs")
for key, value in kpis.items():
    print(key, ":", value)

# Chart 1: Monthly ticket trend
monthly = df.groupby(
    df["Created_At"].dt.to_period("M")
).size()

monthly.index = monthly.index.astype(str)

monthly.plot(kind="line", marker="o")
plt.title("Monthly Help-Desk Ticket Trend")
plt.xlabel("Month")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("reports/monthly_trend.png")
plt.close()

# Chart 2: Tickets by region
df["Region"].value_counts().plot(kind="bar")
plt.title("Tickets by Region")
plt.xlabel("Region")
plt.ylabel("Number of Tickets")
plt.tight_layout()
plt.savefig("reports/by_region.png")
plt.close()

# Chart 3: Tickets by category
df["Issue_Category"].value_counts().plot(kind="bar")
plt.title("Tickets by Issue Category")
plt.xlabel("Issue Category")
plt.ylabel("Number of Tickets")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig("reports/by_category.png")
plt.close()

# Chart 4: SLA problem area by category
resolved.groupby("Issue_Category")["SLA_Status"].apply(
    lambda x: (x == "Breached").mean() * 100
).sort_values(ascending=False).plot(kind="bar")

plt.title("SLA Breach Rate by Issue Category")
plt.xlabel("Issue Category")
plt.ylabel("SLA Breach Rate (%)")
plt.tight_layout()
plt.savefig("reports/problem_area.png")
plt.close()

print("\nAnalysis completed. Four charts and kpis.json saved.")
