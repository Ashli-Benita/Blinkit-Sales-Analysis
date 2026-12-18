# Data Cleaning & Quality Validation Report

**Raw Source File:** `data/blinkit_sales.csv` *(preserved untouched)*  
**Cleaned Output File:** `data/blinkit_sales_cleaned.csv`  
**Record Retention:** `8,523 / 8,523` rows retained (**100.0%**, 0 rows deleted)

---

## 1. Summary of Data Quality Issues Found & Resolved

| Check | Raw Finding | Cleaning Action Taken | Post-Cleaning Verification |
| :--- | :--- | :--- | :--- |
| **Missing `Item Weight`** | **1,463 nulls (17.17%)**, concentrated exclusively in `OUT027` (935) and `OUT019` (528). | Step 1: Imputed using each SKU's (`Item Identifier`) mean weight across other outlets (**1,459 rows** filled). Step 2: Imputed the remaining **4** SKU rows using their `Item Type` mean weight. | **0 missing values** across all 12 columns. |
| **Inconsistent `Item Fat Content`** | 5 label variants: `Low Fat` (5,089), `Regular` (2,889), `LF` (316), `reg` (117), `low fat` (112). | Standardized `'LF'` and `'low fat'` → `'Low Fat'`; `'reg'` → `'Regular'`. | 2 clean categories: `Low Fat` (**5,517**), `Regular` (**3,006**). |
| **Zero `Item Visibility`** | **526 rows (6.17%)** had `Item Visibility == 0.0`, which is physically invalid for an active stocked product. | Replaced `0.0` with the non-zero mean visibility of the same `Item Identifier` (fallback to `Item Type` non-zero mean). | **0 rows** with zero visibility (`min = 0.0036`, `max = 0.3284`). |
| **Duplicate Records** | Checked full-row duplicates and `(Item Identifier, Outlet Identifier)` key duplicates. | Verified uniqueness; no deduplication removal needed. | **0 exact duplicates**, **0 key duplicates**. |
| **Whitespace & Data Types** | Text columns checked for whitespace; `Outlet Establishment Year` verified as integer and numeric columns as float. | Applied `.str.strip()` on all string columns and explicit numeric casting (`int` / `float`). | All 12 columns cleanly typed with 0 parse errors. |
| **Numeric Validity Bounds** | Checked for `Sales <= 0`, `Item Weight <= 0`, and `Rating` outside `[1.0, 5.0]`. | Verified range integrity. | **0 invalid rows** (`Sales`: `$31.29–$266.89`, `Weight`: `4.555–21.35`, `Rating`: `1.0–5.0`). |

---

## 2. Outlier Analysis & Retention Rationale

Using the standard **Interquartile Range (`1.5 × IQR`)** rule on the cleaned dataset:

| Numeric Column | Min | Q1 | Median | Q3 | Max | IQR | 1.5×IQR Outliers | Decision |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| `Sales` | `$31.29` | `$93.83` | `$143.01` | `$185.64` | `$266.89` | `$91.82` | **0** | Retain all rows |
| `Item Weight` | `4.555` | `8.785` | `12.650` | `16.850` | `21.350` | `8.065` | **0** | Retain all rows |
| `Item Visibility` | `0.0036` | `0.0314` | `0.0581` | `0.0989` | `0.3284` | `0.0675` | **144** *(upper tail)* | **Retain** — represents featured/promotional high-visibility items |
| `Rating` | `1.00` | `4.00` | `4.00` | `4.20` | `5.00` | `0.20` | **1,931** *(outside 3.7–4.5)* | **Retain** — ratings cluster tightly around 4.0, so valid 1.0–5.0 scores fall outside narrow IQR fences |

---

## 3. Structural Observation Preserved Without Fabrication: Mixed `Outlet Size` Tags

During categorical validation, we observed that 7 of the 10 outlets map 1-to-1 to a single `Outlet Size`, whereas 3 outlets (`OUT010`, `OUT017`, `OUT045`) carry mixed `Outlet Size` tags across rows in the public source CSV:

| Outlet Identifier | High | Medium | Small | Total Rows |
| :--- | ---: | ---: | ---: | ---: |
| `OUT010` | 233 | 265 | 57 | 555 |
| `OUT017` | 314 | 244 | 368 | 926 |
| `OUT045` | 274 | 329 | 326 | 929 |
| Remaining 7 outlets (`OUT013`, `OUT018`, `OUT019`, `OUT027`, `OUT035`, `OUT046`, `OUT049`) | Uniform single size per outlet | — | — | 6,113 |

**Decision:** Rather than guessing or overwriting row-level `Outlet Size` labels without store master records, we **preserve the original values transparently** and note this nuance when interpreting `Outlet Size` aggregations.
