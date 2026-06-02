CREATE TABLE dim_fund (
amfi_code INTEGER PRIMARY KEY,
fund_house TEXT,
scheme_name TEXT,
category TEXT,
sub_category TEXT,
risk_category TEXT
);

CREATE TABLE dim_date (
date_id INTEGER PRIMARY KEY,
full_date DATE
);

CREATE TABLE fact_nav (
nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
date_id INTEGER,
nav REAL,
FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code),
FOREIGN KEY(date_id) REFERENCES dim_date(date_id)
);

CREATE TABLE fact_transactions (
txn_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
date_id INTEGER,
amount REAL,
transaction_type TEXT,
FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_performance (
perf_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
return_1y REAL,
return_3y REAL,
return_5y REAL,
expense_ratio REAL,
FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_aum (
aum_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
aum REAL,
FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code)
);
