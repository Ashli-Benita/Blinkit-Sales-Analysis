# Blinkit Grocery Sales Analysis — Business Insights & Recommendations Report

**Dataset Scope:** `8,523` cleaned product-outlet records across `10` outlets, `1,559` unique SKUs, and `16` product categories (`$1,201,681.48` total sales, `$140.99` average sales per listing, `3.97 / 5.00` average customer rating).

> **Evidence Integrity & Source Note:** This report analyzes the public educational Blinkit retail benchmark dataset (`data/blinkit_sales.csv`, cleaned in `data/blinkit_sales_cleaned.csv`). Throughout every insight below, **Observed Results & Numerical Evidence** come strictly from direct Pandas/NumPy/Excel calculations, whereas **Practical Business Recommendations & Expected Benefits** represent analytical proposals and domain assumptions rather than guaranteed outcomes.

---

## Executive KPI Snapshot

| Metric | Value |
| :--- | ---: |
| **Total Sales Revenue** | **$1,201,681.48** |
| **Average Sales per Record** | **$140.99** |
| **Median Sales per Record** | **$143.01** |
| **Total Product Records** | **8,523** |
| **Unique Product SKUs** | **1,559** |
| **Total Outlets** | **10** |
| **Product Categories** | **16** |
| **Average Customer Rating** | **3.97 / 5.00** |

---

## 10 Structured Business Insights

### Insight 1: High-Revenue Product Categories
1. **Business Question:** Which grocery categories contribute the largest share of Blinkit's total sales revenue?
2. **Actual Data Finding:** Fresh produce and snack items are the primary volume and revenue engines, with `Household` and `Dairy` leading on per-listing ticket value.
3. **Numerical Evidence:** `Fruits and Vegetables` (**$178,124.08**, **14.82%**, 1,232 listings, avg **$144.58**) and `Snack Foods` (**$175,433.92**, **14.60%**, 1,200 listings, avg **$146.19**) together drive **29.42%** (**$353,558.00**) of total revenue. `Household` (**$135,976.53**, 910 listings) posts the highest average sales at **$149.42**, followed by `Dairy` (**$148.50**).
4. **Why the Finding Matters:** High-frequency daily essentials sustain repeat customer visits, while high-ticket `Household` and `Dairy` items elevate average order value without increasing delivery trips.
5. **Practical Business Recommendation:** Enforce stricter safety-stock buffers and frequent cold-chain replenishment on `Fruits and Vegetables` and `Snack Foods`, while pairing `Household` and `Dairy` recommendations at checkout.
6. **Expected Business Benefit:** *(Proposed Impact)* Lower peak-hour stockouts on top-selling essentials and higher multi-item basket value.

---

### Insight 2: Low-Performing Categories and Under-Distributed SKUs
1. **Business Question:** Which categories and individual SKUs lag behind, and is underperformance caused by low unit price or limited availability?
2. **Actual Data Finding:** `Baking Goods` trails in average sales per listing, `Seafood` and `Breakfast` trail in total category volume due to sparse listings, and the bottom 10 individual SKUs appear in only 1–3 outlets.
3. **Numerical Evidence:** `Baking Goods` averages **$126.38** across 648 listings (**$81,894.74** total), followed by `Health and Hygiene` (**$130.82**) and `Soft Drinks` (**$131.49**). `Seafood` (**$9,077.87**, 64 listings, avg **$141.84**) and `Breakfast` (**$15,596.70**, 110 listings, avg **$141.79**) have healthy ticket sizes but minimal listings. Bottom SKUs such as `NCC55` (**$72.87**, 2 outlets) and `FDF38` (**$80.23**, 2 outlets) combine low unit pricing (`$33–$40`) with narrow outlet reach.
4. **Why the Finding Matters:** Low-ticket categories compress per-item revenue, whereas healthy-margin niche categories (`Seafood`, `Breakfast`, `Starchy Foods` at **$147.84** avg) may be missing sales simply because they are under-stocked.
5. **Practical Business Recommendation:** Bundle `Baking Goods` and `Soft Drinks` into multipack offers to increase unit ticket size, selectively expand `Breakfast` and `Starchy Foods` SKUs in high-volume supermarkets, and audit low-velocity SKUs stocked in only 1–2 outlets.
6. **Expected Business Benefit:** *(Proposed Impact)* Higher average transaction revenue on lower-priced aisles and better shelf utilization by replacing slow-moving SKUs.

---

### Insight 3: Outlet Performance & Format Gap
1. **Business Question:** How do individual outlets and store formats (`Supermarket Type1/2/3` vs. `Grocery Store`) compare in total revenue and unit efficiency?
2. **Actual Data Finding:** `Supermarket Type1` generates nearly two-thirds of revenue, while `Grocery Store` outlets match supermarkets on average per-listing sales and trail only because they stock far fewer SKUs.
3. **Numerical Evidence:** `Supermarket Type1` (6 outlets) generates **$787,549.89 (65.54%)** across 5,577 listings (~926–932 listings/store). All 8 supermarket stores (`OUT035` top at **$133,103.91** down to `OUT017` at **$129,103.96**) stay tightly clustered. By contrast, `Grocery Store` outlets `OUT010` (**$78,131.56**, 555 listings) and `OUT019` (**$73,807.58**, 528 listings) generate ~42% less total revenue despite virtually identical average sales (**$140.29** vs. **$141.21**).
4. **Why the Finding Matters:** `OUT010` and `OUT019` do not suffer from weak demand or pricing resistance—their revenue ceiling is strictly an assortment-size bottleneck (~41% fewer SKUs).
5. **Practical Business Recommendation:** Expand active SKU listings in `OUT010` and `OUT019` from ~530–555 toward ~750+ SKUs, prioritizing high-velocity `Fruits and Vegetables`, `Snack Foods`, `Household`, and `Dairy` lines.
6. **Expected Business Benefit:** *(Proposed Impact)* Significant incremental store revenue from existing physical outlets without opening new locations.

---

### Insight 4: City Tier Opportunities
1. **Business Question:** Which city tiers (`Tier 1`, `Tier 2`, `Tier 3`) offer the strongest sales volume and expansion opportunity?
2. **Actual Data Finding:** Non-metro `Tier 3` and `Tier 2` markets generate over 72% of total sales while maintaining the same per-listing spending power as `Tier 1` metros.
3. **Numerical Evidence:** `Tier 3` leads at **$472,133.03 (39.29%**, 4 outlets, 3,350 listings, avg **$140.94**), followed by `Tier 2` at **$393,150.64 (32.72%**, 3 outlets, 2,785 listings, avg **$141.17**) and `Tier 1` at **$336,397.81 (28.00%**, 3 outlets, 2,388 listings, avg **$140.87**).
4. **Why the Finding Matters:** Customers in `Tier 2` and `Tier 3` cities spend just as much per item as `Tier 1` customers (`$140.87–$141.17`), disproving any assumption that smaller cities buy only lower-priced items.
5. **Practical Business Recommendation:** Prioritize dark-store network expansion and regional supplier sourcing in high-density `Tier 2` and `Tier 3` residential clusters.
6. **Expected Business Benefit:** *(Proposed Impact)* Faster customer acquisition in lower-competition, high-growth regional markets with favorable operating costs.

---

### Insight 5: Product Assortment & Outlet Establishment Maturity
1. **Business Question:** Does store age or SKU assortment breadth drive outlet revenue more strongly?
2. **Actual Data Finding:** Store establishment year shows virtually zero linear relationship with sales; newer outlets match or outperform legacy stores immediately when stocked with ~930 SKUs.
3. **Numerical Evidence:** Outlet `OUT035` (opened **2017**) leads all stores at **$133,103.91** (highest average listing sales **$143.12**), and `OUT018` (opened **2022**) generates **$131,477.77** (avg **$141.68**), matching legacy **2000** (`OUT013`: **$131,809.02**) and **2012** (`OUT049`: **$130,476.86**) stores. Pearson correlation between `Outlet Establishment Year` and `Sales` is `r = +0.005`.
4. **Why the Finding Matters:** New Blinkit stores do not experience a multi-year revenue lag; catalog completeness (~930 SKUs across 16 categories) drives full productivity from launch.
5. **Practical Business Recommendation:** Replicate the `OUT035` / `OUT018` day-one ~930-SKU launch assortment template for all new dark-store openings.
6. **Expected Business Benefit:** *(Proposed Impact)* Shorter break-even timelines for newly launched stores.

---

### Insight 6: Fat Content Preferences
1. **Business Question:** How strongly do customer purchases favor `Low Fat` versus `Regular` grocery variants?
2. **Actual Data Finding:** `Low Fat` products consistently dominate both SKU share and total sales revenue across every city tier.
3. **Numerical Evidence:** After standardizing inconsistent raw labels (`LF`, `low fat`, `reg`), `Low Fat` contributes **$776,319.68 (64.60%)** across 5,517 listings (avg **$140.71**), nearly double `Regular` at **$425,361.80 (35.40%)** across 3,006 listings (avg **$141.50**). `Low Fat` share remains ~64–65% across `Tier 1` (`$215,047.91`), `Tier 2` (`$254,464.77`), and `Tier 3` (`$306,806.99`).
4. **Why the Finding Matters:** Overstocking `Regular` variants at the expense of `Low Fat` items creates inventory mismatch with buyer demand.
5. **Practical Business Recommendation:** Maintain an approximate **65:35** procurement and shelf-allocation split favoring `Low Fat` products across all city tiers.
6. **Expected Business Benefit:** *(Proposed Impact)* Higher inventory turnover and reduced dead-stock markdowns.

---

### Insight 7: Store Size Performance
1. **Business Question:** Do larger (`High`-size) outlets outperform `Medium` and `Small` outlets?
2. **Actual Data Finding:** `Medium` and `Small` outlet-size listings collectively generate nearly 80% of total sales, while `High` listings achieve only a marginally higher average sale.
3. **Numerical Evidence:** `Medium` leads at **$507,895.73 (42.27%**, 3,631 listings, avg **$139.88**), followed by `Small` at **$444,794.17 (37.01%**, 3,139 listings, avg **$141.70**), and `High` at **$248,991.58 (20.72%**, 1,753 listings, avg **$142.04**). *(Data caveat: `OUT010`, `OUT017`, and `OUT045` contain mixed row-level `Outlet Size` tags in the raw CSV.)*
4. **Why the Finding Matters:** Quick-commerce fulfillment depends on hyperlocal proximity rather than mega-warehouses; small and medium dark stores deliver **79.28%** of total revenue.
5. **Practical Business Recommendation:** Favor compact `Small` and `Medium` neighborhood dark stores close to residential demand hubs, and standardize outlet-level `Outlet Size` master tags for `OUT010`, `OUT017`, and `OUT045`.
6. **Expected Business Benefit:** *(Proposed Impact)* Lower real-estate fixed costs per store and cleaner outlet-size reporting accuracy.

---

### Insight 8: Inventory & Data Quality Issues
1. **Business Question:** What data quality and inventory metadata gaps exist in the catalog, and do weight or visibility drive sales?
2. **Actual Data Finding:** Significant metadata gaps exist in specific outlets and visibility feeds, and neither `Item Weight` nor `Item Visibility` correlates linearly with `Sales`.
3. **Numerical Evidence:** Raw data contained **1,463 missing `Item Weight` values (17.17%)** exclusively in `OUT027` (935) and `OUT019` (528), **526 records (6.17%)** with `0.0` `Item Visibility`, and **545 rows** with non-standard `Item Fat Content` labels (`LF`: 316, `reg`: 117, `low fat`: 112). Post-cleaning Pearson correlations with `Sales` are near zero for `Item Weight` (`r = +0.026`) and `Item Visibility` (`r = -0.006`).
4. **Why the Finding Matters:** Missing weights impede delivery-bag capacity planning, zero-visibility values distort merchandising analytics, and the near-zero visibility correlation proves that generic display boosts alone do not drive per-item sales.
5. **Practical Business Recommendation:** Implement automated schema validation rules at SKU onboarding (reject null `Item Weight`, enforce `Item Visibility > 0`, and restrict `Item Fat Content` to controlled enums), and shift promo budgets from generic visibility slots to targeted category bundles.
6. **Expected Business Benefit:** *(Proposed Impact)* Accurate logistics weight tracking, zero manual data-cleaning overhead, and higher promotional ROI.

---

### Insight 9: Customer Ratings Across Formats and Categories
1. **Business Question:** How satisfied are customers across store formats and product categories, and do ratings correlate with sales?
2. **Actual Data Finding:** Customer satisfaction is consistently strong across every outlet format and category (`~3.9–4.0`), with smaller `Grocery Store` outlets earning the highest average rating and `Meat`/`Household` leading categories.
3. **Numerical Evidence:** Overall `Rating` averages **3.97 / 5.00** (median **4.00**, `Q1 = 4.00`, `Q3 = 4.20`, heavily left-skewed at `-2.189`). `Grocery Store` leads store formats at **3.99** (vs. `Supermarket Type2`: **3.97**, `Type1`: **3.96**, `Type3`: **3.95**). By category, `Meat` (**4.02**) and `Household` (**4.00**) rate highest, while `Breads` (**3.88**) and `Hard Drinks` (**3.91**) rate lowest. `Rating` vs. `Sales` correlation is `r = +0.011`.
4. **Why the Finding Matters:** High ratings in `Grocery Store` outlets prove strong service quality despite smaller catalogs, whereas slightly lower ratings on `Breads` (`3.88`) highlight potential freshness or packaging friction.
5. **Practical Business Recommendation:** Audit bakery freshness/packaging workflows for `Breads` to bring ratings closer to 4.00, while leveraging high customer trust in `OUT010`/`OUT019` to introduce higher-margin `Household` and `Dairy` SKUs.
6. **Expected Business Benefit:** *(Proposed Impact)* Improved repeat retention in bakery categories and smooth adoption of expanded assortments in grocery stores.

---

### Insight 10: Sales Distribution & Pricing Stability
1. **Business Question:** How are individual item sales values distributed across the catalog, and are there extreme price outliers distorting averages?
2. **Actual Data Finding:** Item-level sales span a bounded, nearly symmetric distribution across multiple price bands with zero statistical outliers across all store formats.
3. **Numerical Evidence:** Across all `8,523` cleaned records, `Sales` ranges from **$31.29** to **$266.89**, with **mean = $140.99**, **median = $143.01**, **std = $62.28**, **Q1 = $93.83**, **Q3 = $185.64**, **skewness = +0.127**, **kurtosis = -0.890**, and **0 IQR outliers**. Medians across all 4 `Outlet Type` formats stay tightly aligned (`$140–$145`).
4. **Why the Finding Matters:** Because sales are well-distributed without extreme outlier distortion, `mean` (`$140.99`) and `median` (`$143.01`) are both reliable planning benchmarks, and revenue growth depends primarily on increasing SKU breadth and order basket size rather than relying on rare luxury items.
5. **Practical Business Recommendation:** Use `$141–$143` as the baseline revenue benchmark per SKU listing for store forecasting, and focus merchandising on multi-category cart building (combining mid-tier `$94–$186` staples).
6. **Expected Business Benefit:** *(Proposed Impact)* More reliable dark-store revenue projections and balanced inventory investment across price tiers.

---

## Summary Action Roadmap (Proposed Actions vs. Observed Evidence)

| Priority | Proposed Initiative | Observed Evidence Basis | Target Segment | Expected Business Benefit |
| :---: | :--- | :--- | :--- | :--- |
| **P1** | Expand SKU catalog (~540 → 750+) | `OUT010` & `OUT019` match avg sales (`$140.29`) and lead rating (`3.99`) | `Grocery Store` (`OUT010`, `OUT019`) | Higher store revenue from existing locations |
| **P1** | Prioritize Small/Medium `Supermarket Type1` launches | `Tier 2` + `Tier 3` = `72.01%` sales; `Small` + `Medium` = `79.28%` | `Tier 2` & `Tier 3` cities | Capture fast-growing regional demand efficiently |
| **P2** | Cross-sell `Household`/`Dairy` & bundle `Baking Goods` | `Household` (`$149.42`) & `Dairy` (`$148.50`) top avg; `Baking Goods` (`$126.38`) lowest | All active online baskets | Higher average order value (AOV) |
| **P2** | Enforce SKU metadata & `Outlet Size` validation | 1,463 missing weights (`OUT027`/`OUT019`), 526 zero visibilities, 545 fat typos | Catalog engineering pipeline | Clean logistics & BI reporting |
