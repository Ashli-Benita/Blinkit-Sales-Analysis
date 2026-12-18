# Project Audit Report — Blinkit Grocery Sales Analysis

**Repository:** `https://github.com/Ashli-Benita/Blinkit-Sales-Analysis`  
**Audit Date:** 2026-12-18  
**Scope:** Full inspection of all existing files (`README.md`, `data/blinkit_sales.csv`, `notebooks/Blinkit_Sales_Analysis.ipynb`, `app.py`, `dashboard_components/`, `visualizations/`, `reports/Business_Insights.md`, `requirements.txt`, `.streamlit/config.toml`).

---

## Audit Summary Checklist

| # | Requirement Area | Status | Inspected Evidence & Findings | Required Actions |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Dataset availability & quality** | **Partially completed** | `data/blinkit_sales.csv` exists with 8,523 rows, 12 columns, 10 outlets, 1,559 SKUs, and 16 categories. Raw file is intact, but no separate cleaned CSV or formal data dictionary exists. | Export `data/blinkit_sales_cleaned.csv`; create `docs/DATA_DICTIONARY.md`. |
| 2 | **Data cleaning & preprocessing** | **Partially completed** | Notebook & `dashboard_components/data_loader.py` clean `Item Fat Content` (`LF`/`low fat`/`reg`), impute 1,463 `Item Weight` nulls via SKU/category mean, impute 526 `Item Visibility == 0` rows, check duplicates (`0`), and run IQR outlier checks. Missing formal documentation and explicit note on mixed `Outlet Size` tags (`OUT010`, `OUT017`, `OUT045`). | Validate every column/value formally and write `docs/DATA_CLEANING_REPORT.md`. |
| 3 | **Exploratory Data Analysis (EDA)** | **Partially completed** | `Blinkit_Sales_Analysis.ipynb` runs cleanly (25 code cells) covering KPIs, fat content, item types, outlets, sizes, tiers, establishment years, top 10 SKUs, and correlations. Lacks explicit **Univariate**, **Bivariate**, and **Multivariate** sections, **bottom/low-performing products**, and structured 3-part narrative explanations under every chart. | Expand existing notebook with structured Univariate/Bivariate/Multivariate analysis, low-performing SKUs, correlation heatmap, and chart interpretations. |
| 4 | **Statistical analysis** | **Partially completed** | Includes `describe()`, mean, median, std, IQR bounds, and Pearson correlation matrix. Missing skewness, kurtosis, IQR dispersion by category/outlet, and rating distribution depth. | Add skewness, kurtosis, and dispersion checks in Phase 3 notebook & Phase 4 docs. |
| 5 | **KPI calculations** | **Partially completed** | All 13 KPIs are computed in the notebook and Streamlit (`$1,201,681.48` total, `$140.99` avg, `8,523` items, `3.97` rating), but formal formulas and interpretations are not documented separately. | Create `docs/KPI_FORMULAS_AND_ANALYSIS.md` and cross-check Notebook = Streamlit = Excel. |
| 6 | **Charts & visualizations** | **Completed** *(expandable)* | 8 clean PNG charts exist in `visualizations/` (`01`–`08`) with clear titles, axes, and zero label overlap. | Add multivariate/correlation & bottom-SKU visualizations during Phase 3 expansion. |
| 7 | **Interactive Streamlit dashboard** | **Needs correction** | `app.py` + `dashboard_components/` implement 4 pages, KPI cards, Plotly + Seaborn charts, and 5 filters (`Item Type`, `Outlet Type`, `Outlet Size`, `Outlet Location`, `Fat Content`). However, Page 1 is named `Overview` instead of `Executive Overview`, shows 4 KPI cards instead of 5 (missing dedicated `Total Outlets`), and sidebar lacks an `Outlet Identifier` filter. | Upgrade `app.py` and `dashboard_components/` to rename Page 1 to `Executive Overview`, display all 5 KPIs, add `Outlet Identifier` filter, and ensure Product/Outlet pages cover every requested chart without breaking existing features. |
| 8 | **Business insights & recommendations** | **Partially completed** | `reports/Business_Insights.md` contains 10 real, data-backed insights and a 4-row action plan. Missing explicit 6-part structure (*Business question*, *Actual data finding*, *Numerical evidence*, *Why it matters*, *Practical recommendation*, *Expected benefit*) and explicit separation between observed facts and proposed actions. | Upgrade `reports/Business_Insights.md` to cover all 10 required topic areas with the 6-part structure. |
| 9 | **Excel deliverable** | **Missing** | No `.xlsx` workbook exists in the repository. | Build `deliverables/Blinkit_Sales_Analysis.xlsx` with all 10 required sheets, live Excel formulas, formatting, filters, and native Excel charts. |
| 10 | **Final PDF project report** | **Missing** | No PDF report exists in the repository. | Build `deliverables/Blinkit_Sales_Analysis_Project_Report.pdf` containing all 19 academic sections, charts, and real app/Excel screenshots. |
| 11 | **Documentation & screenshots** | **Partially completed** | `README.md` has good structure and educational-dataset disclaimer, plus `visualizations/` images. `screenshots/` folder is missing; real screenshots of the running Streamlit app and Excel workbook do not exist; `README.md` lacks links to `docs/`, `deliverables/`, KPI definitions, and limitations/future enhancements. | Capture real screenshots in `screenshots/` and update `README.md` completely. |
| 12 | **Code quality & execution** | **Completed** | Existing notebook executes 25/25 cells with 0 errors; `app.py` passes `AppTest` with 0 exceptions and 0 deprecation warnings. | Re-verify after all upgrades across Notebook, Streamlit, Excel, PDF, and README links. |

---

## Key Gaps Prioritized for Execution (Phases 2–11)
1. **Data Artifacts:** Persist `data/blinkit_sales_cleaned.csv`, `docs/DATA_DICTIONARY.md`, and `docs/DATA_CLEANING_REPORT.md`.
2. **Analytics Depth:** Expand `Blinkit_Sales_Analysis.ipynb` (Univariate/Bivariate/Multivariate + Bottom SKUs + Skewness/Kurtosis + Chart Narratives) and write `docs/KPI_FORMULAS_AND_ANALYSIS.md`.
3. **Dashboard Upgrade:** Rename `Overview` → `Executive Overview`, show 5 KPI cards (`Total Sales`, `Average Sales`, `Total Products`, `Total Outlets`, `Average Rating`), add `Outlet Identifier` sidebar filter, and verify all charts/filters.
4. **Business Deliverables:** Build `deliverables/Blinkit_Sales_Analysis.xlsx` (10 sheets with live formulas + charts), upgrade `reports/Business_Insights.md`, capture real screenshots in `screenshots/`, generate `deliverables/Blinkit_Sales_Analysis_Project_Report.pdf`, and update `README.md`.
