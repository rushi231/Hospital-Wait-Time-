CREATE TABLE fact_wait_times (
    patient_id INT,
    hospital TEXT,
    department TEXT,
    visit_date TIMESTAMP,
    wait_time_minutes INT,
    priority_level TEXT,
    status TEXT
);
