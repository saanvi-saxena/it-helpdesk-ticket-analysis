
CREATE TABLE IF NOT EXISTS Tickets (
    Ticket_ID TEXT PRIMARY KEY,
    Created_At TEXT NOT NULL,
    Resolved_At TEXT,
    Department TEXT NOT NULL,
    Region TEXT NOT NULL,
    Priority TEXT NOT NULL
        CHECK (Priority IN ('Low', 'Medium', 'High', 'Critical')),
    Issue_Category TEXT NOT NULL,
    Assigned_Team TEXT NOT NULL,
    Status TEXT NOT NULL
        CHECK (Status IN ('Resolved', 'Pending', 'Open')),
    Resolution_Hours REAL
        CHECK (Resolution_Hours IS NULL OR Resolution_Hours >= 0),
    SLA_Hours INTEGER NOT NULL,
    SLA_Status TEXT NOT NULL,
    Satisfaction_Rating INTEGER
        CHECK (
            Satisfaction_Rating IS NULL
            OR Satisfaction_Rating BETWEEN 1 AND 5
        )
);
