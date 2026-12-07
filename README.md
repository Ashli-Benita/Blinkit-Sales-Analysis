# Blinkit Grocery Sales Analysis

A beginner-friendly, end-to-end data analytics project analyzing **Blinkit** grocery sales performance using **Python, Pandas, NumPy, Matplotlib, Seaborn, and Jupyter Notebook**.

---

## Project Overview

Quick-commerce platforms rely on data-driven inventory planning, dark-store placement, and assortment optimization to deliver groceries rapidly while maximizing store profitability. This project inspects, cleans, explores, and visualizes **8,523 product-outlet sales records** across **10 outlets**, **1,559 unique SKUs**, and **16 product categories** to uncover actionable retail insights.

---

## Problem Statement

Grocery dark stores and neighborhood outlets often struggle with uneven category demand, inconsistent product metadata, and uncertainty around which store formats, sizes, and city tiers yield the highest returns. Without structured analysis, merchandising teams risk stockouts on fast-moving essentials and missed revenue in smaller outlets.

---

## Objectives

1. **Overall Performance:** Measure total sales revenue, average sales per listing, catalog size, and customer ratings.
2. **Product & Category Analysis:** Identify top-performing `Item Type` categories, top SKUs, and `Low Fat` vs. `Regular` purchasing trends.
3. **Outlet & Location Analysis:** Compare performance across individual outlets, `Outlet Type`, `Outlet Size`, `Outlet Location Type` (Tier 1/2/3), and establishment years.
4. **Data Quality & Factors:** Clean missing weights, zero-visibility anomalies, and inconsistent labels, and test correlations with sales.
5. **Business Recommendations:** Deliver 10 evidence-backed insights and practical recommendations for retail growth.

---

## Technologies Used

- **Python 3.14**
- **Pandas** (`3.0.5`) — Data cleaning, grouping, pivot tables, and aggregation
- **NumPy** (`2.4.4`) — Numerical summary statistics
- **Matplotlib** (`3.11.2`) — Custom multi-panel figures, formatting, and annotations
- **Seaborn** (`0.13.2`) — Statistical visualizations (barplots, histograms, KDEs, boxplots)
- **Jupyter Notebook** (`jupyter==1.1.1`, `notebook==7.6.6`) — Interactive analysis and storytelling

---

## Dataset Information & Source

- **File:** `data/blinkit_sales.csv` (preserved untouched in raw form)
- **Size:** 8,523 rows × 12 columns
- **Source:** Publicly available Blinkit Grocery Sales dataset from [`jitenderkumardas/Blinkit-Retail-Performance-Analysis`](https://github.com/jitenderkumardas/Blinkit-Retail-Performance-Analysis) on GitHub.
- **Note:** This is a widely used public retail benchmark dataset modeled on Blinkit quick-commerce grocery operations for data analytics learning and portfolio projects (not confidential internal company data).

### Columns
| Column | Description |
| :--- | :--- |
| `Item Fat Content` | Fat category (`Low Fat`, `Regular`, plus uncleaned `LF`, `low fat`, `reg`) |
| `Item Identifier` | Unique product SKU code |
| `Item Type` | Product category (16 categories such as Fruits & Vegetables, Snack Foods, Dairy) |
| `Outlet Establishment Year` | Year the outlet opened (1998–2022) |
| `Outlet Identifier` | Unique store ID (`OUT010`–`OUT049`) |
| `Outlet Location Type` | City tier (`Tier 1`, `Tier 2`, `Tier 3`) |
| `Outlet Size` | Store footprint label (`Small`, `Medium`, `High`) |
| `Outlet Type` | Store format (`Supermarket Type1/2/3`, `Grocery Store`) |
| `Item Visibility` | Storefront/app display visibility score |
| `Item Weight` | Product weight (contains 1,463 missing values in raw file) |
| `Sales` | Sales revenue value |
| `Rating` | Customer rating (1.0 to 5.0) |

---

## Project Structure

```text
Blinkit-Sales-Analysis/
│
├── data/
│   └── blinkit_sales.csv
│
├── notebooks/
│   └── Blinkit_Sales_Analysis.ipynb
│
├── visualizations/
│   ├── 01_sales_by_item_type.png
│   ├── 02_sales_by_outlet_size.png
│   ├── 03_sales_by_location_tier.png
│   ├── 04_sales_by_fat_content.png
│   ├── 05_outlet_establishment_trends.png
│   ├── 06_top_performing_products.png
│   ├── 07_sales_distribution.png
│   └── 08_outlet_performance.png
│
├── reports/
│   └── Business_Insights.md
│
├── README.md
└── requirements.txt
```

---

## Installation Instructions

1. Clone or download the `Blinkit-Sales-Analysis` folder to your computer.
2. Open a terminal inside `Blinkit-Sales-Analysis/`:
   ```bash
   cd Blinkit-Sales-Analysis
   ```
3. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   # macOS / Linux:
   source .venv/bin/activate
   ```
4. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```

---

## How to Run the Notebook

Launch Jupyter Notebook from the project root:
```bash
python -m jupyter notebook notebooks/Blinkit_Sales_Analysis.ipynb
```
Inside Jupyter, click **Kernel → Restart & Run All** to execute every cell from top to bottom and regenerate all charts inside `visualizations/`.

To execute headlessly from the terminal:
```bash
python -m jupyter nbconvert --to notebook --execute --inplace notebooks/Blinkit_Sales_Analysis.ipynb
```

## How to Run the Interactive Streamlit Dashboard

Launch the interactive dashboard locally:
```bash
python -m streamlit run app.py
```
Then open `http://localhost:8501` in your browser to explore **Overview**, **Product Analysis**, **Outlet Analysis**, and **Business Insights** with live sidebar filters.

---

## Key Findings

- **Overall Performance:** Total sales reached **$1,201,681.48** across **8,523 listings**, averaging **$140.99** per listing with a **3.97 / 5.00** average customer rating.
- **Top Categories:** `Fruits and Vegetables` (**$178,124.08**) and `Snack Foods` (**$175,433.92**) lead total revenue (29.42% combined), while `Household` (**$149.42**) and `Dairy` (**$148.50**) achieve the highest average sales per listing.
- **Fat Content Preference:** `Low Fat` products contribute **64.60%** (**$776,319.68**) of total revenue versus **35.40%** (**$425,361.80**) for `Regular` products.
- **Outlet Formats:** `Supermarket Type1` generates **65.54%** (**$787,549.89**) of total sales. `Grocery Store` outlets (`OUT010`, `OUT019`) achieve equally strong per-item sales (**$140.29**) and the highest customer rating (**3.99**), limited mainly by carrying ~41% fewer SKUs.
- **Location Tiers & Store Sizes:** `Tier 3` (**39.29%**) and `Tier 2` (**32.72%**) outperform `Tier 1` (**28.00%**) in total revenue, while `Medium` (42.27%) and `Small` (37.01%) listings account for nearly 80% of sales.

For all 10 insights and detailed recommendations, see [`reports/Business_Insights.md`](reports/Business_Insights.md).

---

## Screenshots

### 1. Product Category Performance (`Item Type`)
![Sales by Item Type](visualizations/01_sales_by_item_type.png)

### 2. Outlet Size Performance
![Sales by Outlet Size](visualizations/02_sales_by_outlet_size.png)

### 3. Location Tier & Fat Content Breakdown
![Sales by Location Tier](visualizations/03_sales_by_location_tier.png)

### 4. Fat Content Share
![Sales by Fat Content](visualizations/04_sales_by_fat_content.png)

### 5. Outlet Establishment Year Trends
![Outlet Establishment Trends](visualizations/05_outlet_establishment_trends.png)

### 6. Top 10 Highest-Grossing Products
![Top Performing Products](visualizations/06_top_performing_products.png)

### 7. Sales Distribution & Spread
![Sales Distribution](visualizations/07_sales_distribution.png)

### 8. Outlet-Wise & Outlet Type Performance
![Outlet Performance](visualizations/08_outlet_performance.png)

---

## Conclusion

This analysis demonstrates how structured data cleaning, Pandas/NumPy aggregation, and clear Matplotlib/Seaborn visualizations turn raw retail records into practical business decisions. Expanding SKU depth in smaller grocery outlets, prioritizing `Tier 2`/`Tier 3` small-to-medium dark stores, cross-selling high-ticket `Household`/`Dairy` items, and enforcing SKU metadata checks represent immediate growth levers for Blinkit.
