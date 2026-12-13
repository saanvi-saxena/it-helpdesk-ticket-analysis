
-- QUERY 1: Total tickets and ticket status
SELECT
    COUNT(*) AS Total_Tickets,
    SUM(CASE WHEN Status = 'Resolved' THEN 1 ELSE 0 END) AS Resolved_Tickets,
    SUM(CASE WHEN Status = 'Open' THEN 1 ELSE 0 END) AS Open_Tickets,
    SUM(CASE WHEN Status = 'Pending' THEN 1 ELSE 0 END) AS Pending_Tickets
FROM Tickets;

-- QUERY 2: Monthly ticket volume
SELECT
    strftime('%Y-%m', Created_At) AS Ticket_Month,
    COUNT(*) AS Total_Tickets
FROM Tickets
GROUP BY Ticket_Month
ORDER BY Ticket_Month;

-- QUERY 3: Tickets by department
SELECT
    Department,
    COUNT(*) AS Total_Tickets
FROM Tickets
GROUP BY Department
ORDER BY Total_Tickets DESC;

-- QUERY 4: Tickets by region
SELECT
    Region,
    COUNT(*) AS Total_Tickets
FROM Tickets
GROUP BY Region
ORDER BY Total_Tickets DESC;

-- QUERY 5: SLA compliance
SELECT
    COUNT(*) AS Resolved_Tickets,
    SUM(CASE WHEN SLA_Status = 'Met' THEN 1 ELSE 0 END) AS SLA_Met,
    SUM(CASE WHEN SLA_Status = 'Breached' THEN 1 ELSE 0 END) AS SLA_Breached,
    ROUND(
        100.0 * SUM(CASE WHEN SLA_Status = 'Met' THEN 1 ELSE 0 END)
        / NULLIF(COUNT(*), 0), 2
    ) AS SLA_Compliance_Percent
FROM Tickets
WHERE Status = 'Resolved'
  AND SLA_Status IN ('Met', 'Breached');

-- QUERY 6: Average resolution time by category
SELECT
    Issue_Category,
    ROUND(AVG(Resolution_Hours), 2) AS Average_Resolution_Hours,
    COUNT(*) AS Ticket_Count
FROM Tickets
WHERE Status = 'Resolved'
GROUP BY Issue_Category
ORDER BY Average_Resolution_Hours DESC;

-- QUERY 7: Monthly ticket trend using LAG
WITH MonthlyData AS (
    SELECT
        strftime('%Y-%m', Created_At) AS Ticket_Month,
        COUNT(*) AS Total_Tickets
    FROM Tickets
    GROUP BY Ticket_Month
)
SELECT
    Ticket_Month,
    Total_Tickets,
    LAG(Total_Tickets) OVER (ORDER BY Ticket_Month) AS Previous_Month,
    Total_Tickets -
        LAG(Total_Tickets) OVER (ORDER BY Ticket_Month) AS Monthly_Change
FROM MonthlyData
ORDER BY Ticket_Month;
