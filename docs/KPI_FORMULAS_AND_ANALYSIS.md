# KPI Formulas and Analysis — Blinkit Grocery Sales

All KPI values below are calculated directly from the cleaned dataset (`data/blinkit_sales_cleaned.csv`, `N = 8,523` records) and verified to match the Jupyter Notebook (`notebooks/Blinkit_Sales_Analysis.ipynb`), Streamlit Dashboard (`app.py`), and Excel BI Workbook (`deliverables/Blinkit_Sales_Analysis.xlsx`).

---

## 1. Core Overall KPIs

| # | KPI Name | Business Meaning | Calculation Formula | Actual Value | Business Interpretation |
| :-: | :--- | :--- | :--- | ---: | :--- |
| 1 | **Total Sales Revenue** | Gross cumulative sales across all item-outlet listings. | `SUM(Sales)` across all `N` rows | **$1,201,681.48** | Strong baseline revenue across 10 outlets (~$120.17K average per outlet). |
| 2 | **Average Sales per Record** | Mean revenue generated per product-outlet listing. | `SUM(Sales) / COUNT(Sales)` | **$140.99** | Consistent unit sales value across formats and city tiers (`$139–$143`). |
| 3 | **Median Sales** | Middle sales value separating top 50% and bottom 50% of listings. | `MEDIAN(Sales)` (50th percentile) | **$143.01** | Very close to mean (`$140.99`), confirming a balanced distribution (`skew = +0.127`). |
| 4 | **Total Product Records** | Total active item-outlet inventory/sales entries analyzed. | `COUNT(Item Identifier)` | **8,523** | Represents full SKU assortment footprint across 10 outlets. |
| 5 | **Unique Product SKUs** | Distinct grocery products offered across Blinkit's catalog. | `COUNT(DISTINCT Item Identifier)` | **1,559** | On average, each SKU is stocked across ~5.5 outlets. |
| 6 | **Total Outlets** | Number of distinct dark stores / retail outlets in dataset. | `COUNT(DISTINCT Outlet Identifier)` | **10** | Spans 4 store formats and 3 city tiers (`OUT010`–`OUT049`). |
| 7 | **Product Categories** | Distinct grocery departments (`Item Type`). | `COUNT(DISTINCT Item Type)` | **16** | Broad daily-needs assortment from fresh produce to household & seafood. |
| 8 | **Average Customer Rating** | Overall customer satisfaction score (1.0–5.0 scale). | `AVERAGE(Rating)` | **3.97 / 5.00** | Healthy customer satisfaction (`median = 4.00`, `IQR = 0.20`). |

---

## 2. Segment Breakdown KPIs

### 9. Sales by Outlet Type
**Formula:** `SUM(Sales)` and `AVERAGE(Sales)` grouped by `Outlet Type`

| Outlet Type | Outlets | Listings | Total Sales | Share (%) | Avg Sales | Avg Rating |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| `Supermarket Type1` | 6 | 5,577 | **$787,549.89** | **65.54%** | $141.21 | 3.96 |
| `Grocery Store` | 2 | 1,083 | **$151,939.15** | **12.64%** | $140.29 | 3.99 |
| `Supermarket Type2` | 1 | 928 | **$131,477.77** | **10.94%** | $141.68 | 3.97 |
| `Supermarket Type3` | 1 | 935 | **$130,714.67** | **10.88%** | $139.80 | 3.95 |

**Interpretation:** `Supermarket Type1` drives nearly two-thirds of total revenue via store count and ~930 SKUs/store. `Grocery Store` outlets match supermarket unit sales (`$140.29`) and earn the highest rating (`3.99`), proving their lower total is purely an assortment-depth constraint (~542 SKUs/store).

---

### 10. Sales by Outlet Size
**Formula:** `SUM(Sales)` and `AVERAGE(Sales)` grouped by `Outlet Size`

| Outlet Size | Listings | Total Sales | Share (%) | Avg Sales |
| :--- | ---: | ---: | ---: | ---: |
| `Medium` | 3,631 | **$507,895.73** | **42.27%** | $139.88 |
| `Small` | 3,139 | **$444,794.17** | **37.01%** | $141.70 |
| `High` | 1,753 | **$248,991.58** | **20.72%** | $142.04 |

**Interpretation:** `Medium` and `Small` listings generate **79.28%** of total revenue, validating compact neighborhood dark stores. *(Note: `OUT010`, `OUT017`, `OUT045` have mixed row-level `Outlet Size` tags in the source CSV.)*

---

### 11. Sales by Location Tier
**Formula:** `SUM(Sales)` and `AVERAGE(Sales)` grouped by `Outlet Location Type`

| Location Tier | Outlets | Listings | Total Sales | Share (%) | Avg Sales |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Tier 3` | 4 | 3,350 | **$472,133.03** | **39.29%** | $140.94 |
| `Tier 2` | 3 | 2,785 | **$393,150.64** | **32.72%** | $141.17 |
| `Tier 1` | 3 | 2,388 | **$336,397.81** | **28.00%** | $140.87 |

**Interpretation:** `Tier 3` and `Tier 2` contribute **72.01%** of sales with virtually identical per-listing spend (`$140.87–$141.17`), confirming strong quick-commerce purchasing power outside Tier 1 metros.

---

### 12. Sales by Product Category (`Item Type`)
**Formula:** `SUM(Sales)` and `AVERAGE(Sales)` grouped by `Item Type`

| Rank | Item Type | Listings | Total Sales | Share (%) | Avg Sales |
| :-: | :--- | ---: | ---: | ---: | ---: |
| 1 | `Fruits and Vegetables` | 1,232 | **$178,124.08** | 14.82% | $144.58 |
| 2 | `Snack Foods` | 1,200 | **$175,433.92** | 14.60% | $146.19 |
| 3 | `Household` | 910 | **$135,976.53** | 11.32% | **$149.42** |
| 4 | `Frozen Foods` | 856 | **$118,558.88** | 9.87% | $138.50 |
| 5 | `Dairy` | 682 | **$101,276.46** | 8.43% | $148.50 |
| 6 | `Canned` | 649 | **$90,706.73** | 7.55% | $139.76 |
| 7 | `Baking Goods` | 648 | **$81,894.74** | 6.82% | $126.38 |
| 8 | `Health and Hygiene` | 520 | **$68,025.84** | 5.66% | $130.82 |
| 9 | `Meat` | 425 | **$59,449.86** | 4.95% | $139.88 |
| 10 | `Soft Drinks` | 445 | **$58,514.17** | 4.87% | $131.49 |
| 11 | `Breads` | 251 | **$35,379.12** | 2.94% | $140.95 |
| 12 | `Hard Drinks` | 214 | **$29,334.68** | 2.44% | $137.08 |
| 13 | `Others` | 169 | **$22,451.89** | 1.87% | $132.85 |
| 14 | `Starchy Foods` | 148 | **$21,880.03** | 1.82% | $147.84 |
| 15 | `Breakfast` | 110 | **$15,596.70** | 1.30% | $141.79 |
| 16 | `Seafood` | 64 | **$9,077.87** | 0.76% | $141.84 |

**Interpretation:** `Fruits and Vegetables` and `Snack Foods` generate **29.42%** of total revenue through volume, whereas `Household` (`$149.42`) and `Dairy` (`$148.50`) lead on average sales per listing. `Baking Goods` (`$126.38`) trails in average ticket size, while `Seafood` (`$9,077.87`) and `Breakfast` (`$15,596.70`) have the lowest category presence.

---

### 13. Low Fat vs. Regular Sales Contribution
**Formula:** `SUM(Sales)` and `SUM(Sales) / Total_Sales * 100` grouped by standardized `Item Fat Content`

| Fat Content | Listings | Listing Share (%) | Total Sales | Sales Share (%) | Avg Sales |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `Low Fat` | 5,517 | 64.73% | **$776,319.68** | **64.60%** | $140.71 |
| `Regular` | 3,006 | 35.27% | **$425,361.80** | **35.40%** | $141.50 |

**Interpretation:** `Low Fat` SKUs drive nearly two-thirds (**64.60%**) of total sales across every location tier, with practically identical average price points (`$140.71` vs `$141.50`).
