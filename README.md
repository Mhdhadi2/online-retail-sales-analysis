# Online Retail Sales Analysis Dashboard

## Overview

This project analyzes online retail sales data to provide business insights through data cleaning, exploratory data analysis, and an interactive dashboard. It processes the UCI Online Retail dataset and visualizes key metrics like revenue trends, product performance, customer behavior, and geographic analysis.

## Dataset

This project uses the UCI Online Retail dataset. The dataset file should be placed at:

```
data/real/Online Retail.xlsx
```

## Tools Used

- Python
- Pandas
- Matplotlib
- Seaborn
- FastAPI
- HTML
- CSS
- JavaScript
- Chart.js

## Features

- Cleans the Online Retail dataset
- Removes cancelled and invalid transactions
- Calculates revenue
- Shows sales KPIs
- Shows product, country, customer type, and monthly revenue analysis
- Provides a FastAPI backend
- Provides a simple HTML/CSS/JS dashboard

## How to Run

1. **Activate virtual environment:**
   ```bash
   .venv\Scripts\Activate.ps1
   ```

2. **Install requirements:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Clean the data:**
   ```bash
   python src_python/data_cleaning.py
   ```

4. **Run EDA:**
   ```bash
   python src_python/eda.py
   ```

5. **Start backend:**
   ```bash
   uvicorn backend.main:app --reload --port 8003
   ```

6. **Open frontend:**
   Open `frontend/index.html` using VS Code Live Server

## Project Structure

```
online-retail-sales-analysis/
├── data/
│   ├── real/
│   │   └── Online Retail.xlsx
│   └── processed/
│       └── online_retail_cleaned.csv
├── src_python/
│   ├── data_cleaning.py
│   └── eda.py
├── backend/
│   ├── main.py
│   ├── data_service.py
│   └── schemas.py
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
├── reports/
│   └── figures/
├── requirements.txt
└── .gitignore
```

## Limitations

- Dataset is historical data from 2010–2011.
- It may not reflect current retail behavior.
- Missing CustomerID values limit customer-level analysis.
- Cancelled and invalid transactions are removed from the main analysis.
- The dashboard runs locally.

## Future Improvements

- Deploy the dashboard online
- Add database storage
- Add customer segmentation
- Add more advanced product analysis
