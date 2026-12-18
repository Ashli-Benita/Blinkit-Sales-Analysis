# Blinkit Grocery Sales Analysis

An end-to-end retail data analytics, business intelligence, and academic portfolio project built with **Python, Pandas, NumPy, Matplotlib, Seaborn, Plotly, Jupyter Notebook, OpenPyXL, ReportLab, and Streamlit**.

---

## Project Introduction

Quick-commerce grocery platforms rely on localized dark stores and neighborhood supermarkets to deliver daily essentials rapidly while maintaining healthy basket values. This project performs a full-cycle analytics workflow — from project auditing and transparent data cleaning to statistical Exploratory Data Analysis (EDA), KPI engineering, formula-driven Excel BI reporting, academic PDF reporting, and an interactive Streamlit web dashboard — across **8,523 product-outlet listings**, **1,559 unique SKUs**, **16 categories**, and **10 outlets**.

> **Dataset & Affiliation Disclaimer:** This project uses a publicly available **educational retail benchmark dataset** modeled on Blinkit quick-commerce operations (`jitenderkumardas/Blinkit-Retail-Performance-Analysis` on GitHub). It does **not** contain confidential internal company data and claims **no affiliation** with Blinkit.

---

## Problem Statement

Multi-outlet grocery operations commonly face three analytical challenges:
1. **Metadata Quality Gaps:** Missing product weights, zero-visibility records, and inconsistent category labels distort inventory and merchandising analytics.
2. **Assortment vs. Demand Uncertainty:** Store-level revenue differences are often mistaken for weak demand rather than smaller SKU catalogs.
3. **Fragmented Reporting:** Insights are rarely cross-verified identically across Python notebooks, Excel BI workbooks, and interactive dashboards.

---

## Objectives

1. **Preserve & Clean Data Transparently:** Keep raw records untouched while resolving missing weights, zero-visibility entries, and label typos with zero row deletion (`data/blinkit_sales_cleaned.csv`).
2. **Conduct Comprehensive EDA:** Perform univariate, bivariate, multivariate, and correlation analyses across products, outlets, sizes, city tiers, and establishment years.
3. **Standardize & Cross-Verify KPIs:** Compute 13 retail KPIs identically across Python, Jupyter Notebook, Streamlit, and Excel (`docs/KPI_FORMULAS_AND_ANALYSIS.md`).
4. **Deliver Executive BI Tools:** Build an interactive 4-page Streamlit dashboard (`app.py`), a 10-sheet formula-driven Excel BI workbook (`deliverables/Blinkit_Sales_Analysis.xlsx`), and a 19-section academic PDF report (`deliverables/Blinkit_Sales_Analysis_Project_Report.pdf`).
5. **Formulate Evidence-Backed Strategy:** Produce 10 structured business insights and actionable recommendations (`reports/Business_Insights.md`).

---

## Dataset Source

- **Raw File:** `data/blinkit_sales.csv` (8,523 rows × 12 columns — preserved untouched)
- **Cleaned File:** `data/blinkit_sales_cleaned.csv` (8,523 rows × 12 columns — 0 nulls, 0 duplicates, 0 zero-visibility rows)
- **Public Source:** [`jitenderkumardas/Blinkit-Retail-Performance-Analysis`](https://github.com/jitenderkumardas/Blinkit-Retail-Performance-Analysis) (educational retail dataset)
- **Documentation:** See [`docs/DATA_DICTIONARY.md`](docs/DATA_DICTIONARY.md) and [`docs/DATA_CLEANING_REPORT.md`](docs/DATA_CLEANING_REPORT.md).

---

## Technologies Used

- **Data Processing & Statistics:** Python 3.14, Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn, Plotly
- **Interactive Web Dashboard:** Streamlit
- **Notebook Environment:** Jupyter Notebook, IPyKernel, nbconvert
- **Deliverables:** OpenPyXL (Excel BI with live formulas & charts), ReportLab (Academic PDF Report)

---

## Project Folder Structure

```text
Blinkit-Sales-Analysis/
│
├── data/
│   ├── blinkit_sales.csv
│   └── blinkit_sales_cleaned.csv
│
├── notebooks/
│   └── Blinkit_Sales_Analysis.ipynb
│
├── dashboard_components/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── filters.py
│   ├── insights_page.py
│   ├── kpi_cards.py
│   ├── outlet_page.py
│   ├── overview_page.py
│   ├── product_page.py
│   └── styles.py
│
├── visualizations/
│   ├── 01_sales_by_item_type.png
│   ├── 02_sales_by_outlet_size.png
│   ├── 03_sales_by_location_tier.png
│   ├── 04_sales_by_fat_content.png
│   ├── 05_outlet_establishment_trends.png
│   ├── 06_top_performing_products.png
│   ├── 07_sales_distribution.png
│   ├── 08_outlet_performance.png
│   ├── 09_correlation_and_multivariate.png
│   └── 10_low_performing_products.png
│
├── reports/
│   └── Business_Insights.md
│
├── docs/
│   ├── PROJECT_AUDIT.md
│   ├── DATA_DICTIONARY.md
│   ├── DATA_CLEANING_REPORT.md
│   └── KPI_FORMULAS_AND_ANALYSIS.md
│
├── deliverables/
│   ├── Blinkit_Sales_Analysis.xlsx
│   └── Blinkit_Sales_Analysis_Project_Report.pdf
│
├── screenshots/
│   ├── 01_streamlit_executive_overview.png
│   ├── 02_streamlit_product_analysis.png
│   ├── 03_streamlit_outlet_analysis.png
│   ├── 04_streamlit_business_insights.png
│   ├── 05_streamlit_interactive_filter.png
│   └── 06_excel_workbook.png
│
├── .streamlit/
│   └── config.toml
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Installation Instructions

1. Navigate into the project directory:
   ```bash
   cd Blinkit-Sales-Analysis
   ```
2. *(Optional)* Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run the Jupyter Notebook

Interactive mode:
```bash
python -m jupyter notebook notebooks/Blinkit_Sales_Analysis.ipynb
```
Inside Jupyter, select **Kernel → Restart & Run All** to execute all 42 cells end-to-end.

Headless execution:
```bash
python -m jupyter nbconvert --to notebook --execute --inplace notebooks/Blinkit_Sales_Analysis.ipynb
```

---

## How to Run the Streamlit Dashboard

```bash
python -m streamlit run app.py
```
Open `http://localhost:8501` in your browser.

---

## Dashboard Features

- **4 Analytical Pages:** `Executive Overview`, `Product Analysis`, `Outlet Analysis`, and `Business Insights`.
- **5 Dynamic KPI Cards:** `Total Sales`, `Average Sales`, `Total Products` (with unique SKUs), `Total Outlets`, and `Average Rating`.
- **6 Interactive Sidebar Filters:** `Outlet`, `Product Category (Item Type)`, `Outlet Type`, `Outlet Size`, `Location Tier`, and `Fat Content`, plus a one-click **Reset** button and safe empty-filter handling.
- **Live Recalculated Insights & CSV Export:** All 10 insights on the `Business Insights` page recalculate dynamically based on active filters, with a filtered CSV download button.

---

## KPI Definitions (Cross-Verified)

| KPI | Formula | Verified Value |
| :--- | :--- | ---: |
| **Total Sales Revenue** | `SUM(Sales)` | **$1,201,681.48** |
| **Average Sales per Record** | `SUM(Sales) / COUNT(Sales)` | **$140.99** |
| **Median Sales** | `MEDIAN(Sales)` | **$143.01** |
| **Total Product Records** | `COUNT(Item Identifier)` | **8,523** |
| **Unique Product SKUs** | `COUNT(DISTINCT Item Identifier)` | **1,559** |
| **Total Outlets / Categories** | `COUNT(DISTINCT Outlet / Item Type)` | **10 / 16** |
| **Average Customer Rating** | `AVERAGE(Rating)` | **3.97 / 5.00** |

Full formula breakdown and segment KPIs are documented in [`docs/KPI_FORMULAS_AND_ANALYSIS.md`](docs/KPI_FORMULAS_AND_ANALYSIS.md).

---

## Important Business Findings

- **Top Volume Categories:** `Fruits and Vegetables` (**$178,124.08**, 14.82%) and `Snack Foods` (**$175,433.92**, 14.60%) drive **29.42%** of total sales, while `Household` (**$149.42**) and `Dairy` (**$148.50**) lead average sales per listing.
- **Low Fat Dominance:** `Low Fat` SKUs contribute **64.60%** (**$776,319.68**) of total revenue versus **35.40%** (**$425,361.80**) for `Regular` across all three city tiers.
- **Outlet Format Gap:** `Supermarket Type1` contributes **65.54%** (**$787,549.89**). `Grocery Store` outlets (`OUT010`, `OUT019`) match supermarket unit sales (**$140.29**) and lead ratings (**3.99**), trailing in total sales purely because they carry ~41% fewer SKUs.
- **City Tier Strength:** `Tier 3` (**39.29%**) and `Tier 2` (**32.72%**) together generate **72.01%** of total sales with steady per-item spending (`$140.87–$141.17`).
- **Store Footprint & Correlations:** `Medium` (42.27%) and `Small` (37.01%) listings deliver **79.28%** of revenue. `Sales` exhibits near-zero linear correlation with `Item Weight` (`+0.026`), `Item Visibility` (`-0.006`), `Rating` (`+0.011`), and `Establishment Year` (`+0.005`).

See [`reports/Business_Insights.md`](reports/Business_Insights.md) for all 10 structured insights and action plans.

---

## Screenshots

### Streamlit Dashboard — Executive Overview
![Executive Overview](screenshots/01_streamlit_executive_overview.png)

### Streamlit Dashboard — Product Analysis
![Product Analysis](screenshots/02_streamlit_product_analysis.png)

### Streamlit Dashboard — Outlet Analysis
![Outlet Analysis](screenshots/03_streamlit_outlet_analysis.png)

### Streamlit Dashboard — Business Insights
![Business Insights](screenshots/04_streamlit_business_insights.png)

### Streamlit Dashboard — Live Interactive Filter (`Location Tier = Tier 3`)
![Interactive Filter](screenshots/05_streamlit_interactive_filter.png)

### Excel BI Workbook — Executive Summary
![Excel BI Workbook](screenshots/06_excel_workbook.png)

### Key Notebook Visualizations
![Sales by Item Type](visualizations/01_sales_by_item_type.png)
![Outlet Performance](visualizations/08_outlet_performance.png)
![Correlation and Multivariate Analysis](visualizations/09_correlation_and_multivariate.png)

---

## Excel BI Workbook & PDF Report Details

- **Excel Workbook ([`deliverables/Blinkit_Sales_Analysis.xlsx`](deliverables/Blinkit_Sales_Analysis.xlsx)):** 10 worksheets (`Raw Data`, `Cleaned Data`, `Executive Summary`, `KPI Dashboard`, `Product Category Analysis`, `Outlet Analysis`, `Location Tier Analysis`, `Fat Content Analysis`, `Business Insights`, `Data Dictionary`) powered by live Excel formulas (`SUM`, `AVERAGE`, `MEDIAN`, `COUNTIF`, `SUMIF`, `SUMIFS`, `AVERAGEIF`, `SUMPRODUCT`), auto-filters, formatted KPI cards, and native Excel charts.
- **Academic PDF Report ([`deliverables/Blinkit_Sales_Analysis_Project_Report.pdf`](deliverables/Blinkit_Sales_Analysis_Project_Report.pdf)):** Formal 19-section academic report covering Title Page (with student/institution placeholders), Abstract, Problem Statement, Methodology, Preprocessing, Statistical EDA, KPI Verification, Visualizations, Dashboard & Excel Screenshots, 10 Insights, Limitations, and References.

---

## Limitations & Future Enhancements

- **Limitations:** Static benchmark snapshot without transaction timestamps, order IDs, profit margins, or delivery durations; 3 outlets (`OUT010`, `OUT017`, `OUT045`) carry mixed row-level `Outlet Size` tags in the raw CSV.
- **Future Enhancements:** Integrate daily/hourly transaction timestamps for seasonality forecasting, add store-level margin/COGS data for profitability analysis, and automate data ingestion validation pipelines.
