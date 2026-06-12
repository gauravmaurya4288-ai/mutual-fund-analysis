# Bluestock Mutual Fund Analytics Capstone

## Project Overview

This project develops an end-to-end analytics solution for the Indian mutual fund industry using Python, SQLite, and Power BI.

The objective is to analyze mutual fund performance, investor behavior, SIP trends, benchmark performance, and risk-adjusted returns while providing actionable insights through interactive dashboards.

---

## Technologies Used

* Python
* Pandas
* NumPy
* SQLite
* Jupyter Notebook
* Power BI
* Git & GitHub

---

## Project Structure

data/
├── raw/
├── processed/

scripts/
├── data_ingestion.py
├── clean_data.py
├── load_sqlite.py
├── live_nav_fetch.py
├── recommender.py
├── run_pipeline.py

notebooks/
├── EDA_analysis.ipynb
├── fund_analysis.ipynb
├── Advanced_Analytics.ipynb

dashboard/
├── bluestock_mf_dashboard.pbix

reports/
├── Final_Report.pdf
├── var_cvar_report.csv
├── cagr_comparison.csv

---

## How to Run

### Step 1

Install dependencies

pip install pandas numpy matplotlib seaborn sqlite3 requests

### Step 2

Run ETL Pipeline

python scripts/run_pipeline.py

### Step 3

Run Analytics Notebooks

EDA_analysis.ipynb

fund_analysis.ipynb

Advanced_Analytics.ipynb

### Step 4

Open Dashboard

dashboard/bluestock_mf_dashboard.pbix

using Power BI Desktop.

---

## Key Features

* Industry AUM Analysis
* Fund Performance Evaluation
* Sharpe Ratio & Risk Analytics
* VaR and CVaR Analysis
* Investor Cohort Analytics
* SIP Continuity Tracking
* Fund Recommendation Engine
* Interactive Power BI Dashboard

---

## Author

Gaurav Maurya

Bluestock Mutual Fund Analytics Capstone
