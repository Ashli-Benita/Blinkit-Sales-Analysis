# Data Dictionary — Blinkit Grocery Sales Dataset

- **Raw Dataset:** `data/blinkit_sales.csv` (8,523 records × 12 columns — preserved untouched)
- **Cleaned Dataset:** `data/blinkit_sales_cleaned.csv` (8,523 records × 12 columns — 0 missing values, 0 duplicates)
- **Source:** Public educational Blinkit retail benchmark dataset (`jitenderkumardas/Blinkit-Retail-Performance-Analysis` on GitHub), modeled on quick-commerce grocery sales (not confidential internal company data).

---

## Column Definitions

| # | Column Name | Data Type | Raw Quality / Anomalies | Cleaned Domain / Range | Business Meaning |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | `Item Fat Content` | Categorical (`str`) | 5 inconsistent variants: `Low Fat` (5,089), `Regular` (2,889), `LF` (316), `reg` (117), `low fat` (112) | `Low Fat` (5,517), `Regular` (3,006) | Standardized fat-content classification of the grocery SKU. |
| 2 | `Item Identifier` | Identifier (`str`) | 0 nulls | 1,559 unique alphanumeric SKU codes (e.g., `FDX32`, `NCB42`, `DRI25`) | Unique product SKU identifier (`FD` = Food, `NC` = Non-Consumable, `DR` = Drinks). |
| 3 | `Item Type` | Categorical (`str`) | 0 nulls | 16 standardized grocery categories | Product department/category (e.g., `Fruits and Vegetables`, `Snack Foods`, `Household`, `Dairy`). |
| 4 | `Outlet Establishment Year` | Integer (`int64`) | 0 nulls | `1998` to `2022` (9 distinct launch years) | Year the Blinkit outlet/dark store was established. |
| 5 | `Outlet Identifier` | Identifier (`str`) | 0 nulls | 10 unique store IDs (`OUT010`, `OUT013`, `OUT017`, `OUT018`, `OUT019`, `OUT027`, `OUT035`, `OUT045`, `OUT046`, `OUT049`) | Unique store/dark-store code. |
| 6 | `Outlet Location Type` | Categorical (`str`) | 0 nulls | `Tier 1` (2,388), `Tier 2` (2,785), `Tier 3` (3,350) | City tier classification where the outlet operates. |
| 7 | `Outlet Size` | Categorical (`str`) | 0 nulls; note row-level mixed tags on `OUT010`, `OUT017`, `OUT045` | `Medium` (3,631), `Small` (3,139), `High` (1,753) | Store physical footprint category (`Small`, `Medium`, `High`). |
| 8 | `Outlet Type` | Categorical (`str`) | 0 nulls | `Supermarket Type1` (5,577), `Supermarket Type3` (935), `Supermarket Type2` (928), `Grocery Store` (1,083) | Retail store format classification. |
| 9 | `Item Visibility` | Float (`float64`) | 0 nulls, but **526 rows** recorded `0.0` (6.17%) | `0.0036` to `0.3284` (mean `0.0707`, median `0.0581`) | Proportion of total display/storefront visibility allocated to the SKU in an outlet. |
| 10 | `Item Weight` | Float (`float64`) | **1,463 missing values (17.17%)** exclusively in `OUT027` (935) and `OUT019` (528) | `4.555` to `21.350` (mean `12.88`, median `12.65`) | Physical weight of the packaged SKU; imputed using SKU mean (1,459 rows) and category mean (4 rows). |
| 11 | `Sales` | Float (`float64`) | 0 nulls, 0 IQR outliers | `$31.29` to `$266.89` (mean `$140.99`, median `$143.01`) | Item-level sales revenue recorded at the outlet (`$1,201,681.48` total). |
| 12 | `Rating` | Float (`float64`) | 0 nulls | `1.0` to `5.0` (mean `3.97`, median `4.00`) | Customer rating score on a 1.0–5.0 scale. |
