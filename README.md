# Online Retail Sales Analysis Dashboard

A small data analysis + dashboard project for exploring the UCI Online Retail dataset.

## Overview
This project cleans and analyzes historical online retail transactions and serves the results through a simple local dashboard.

It includes:
- Python scripts for cleaning the raw Excel dataset and running exploratory analysis
- A FastAPI backend that exposes summary stats and chart data
- A basic HTML/CSS/JavaScript frontend that calls the API and displays KPIs and charts

## Features
- Load and clean the UCI Online Retail dataset (`.xlsx`)
- Remove cancelled invoices and invalid transactions
- Create a revenue column and basic time-based features (year, month, etc.)
- Run exploratory analysis scripts (EDA)
- Serve stats, charts, and transactions through a FastAPI API
- Local dashboard frontend (HTML/CSS/JS) that visualizes KPIs and charts

## Technologies Used
- Python
  - pandas, numpy
  - matplotlib, seaborn
  - openpyxl
  - FastAPI, uvicorn, pydantic
- Frontend: HTML, CSS, JavaScript, Chart.js

## Project Structure
- `data/`
  - `real/Online Retail.xlsx` — raw dataset file (you provide this locally)
  - `processed/online_retail_cleaned.csv` — cleaned dataset output
- `src_python/` — data cleaning and EDA scripts
- `backend/` — FastAPI app and data services
- `frontend/` — local dashboard (open `index.html`)
- `reports/` — saved figures/outputs
- `requirements.txt` — Python dependencies

## How to Run
1. Clone the repository and enter the folder:
   ```bash
   git clone https://github.com/Mhdhadi2/online-retail-sales-analysis.git
   cd online-retail-sales-analysis
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv .venv
   # Windows PowerShell
   .venv\Scripts\Activate.ps1
   # macOS/Linux
   # source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Add the dataset file:
   - Place the Excel file here:
     - `data/real/Online Retail.xlsx`

5. Clean the dataset:
   ```bash
   python src_python/data_cleaning.py
   ```

6. Run EDA (optional):
   ```bash
   python src_python/eda.py
   ```

7. Start the backend API:
   ```bash
   uvicorn backend.main:app --reload --port 8003
   ```

8. Open the dashboard:
   - Open `frontend/index.html` (for example using VS Code Live Server).

## What I Learned
- How to clean messy transactional data and handle edge cases (cancellations, invalid rows)
- How to compute simple KPIs and time-based features for analysis
- How to expose analysis results through a small FastAPI backend
- How to connect a frontend dashboard to an API and visualize data with Chart.js
