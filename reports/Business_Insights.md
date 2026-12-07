# Blinkit Grocery Sales Analysis — Business Insights & Recommendations Report

## Executive Summary

An exploratory data analysis of **8,523 product-outlet sales records** across **10 Blinkit outlets**, **1,559 unique product SKUs**, and **16 grocery categories** reveals **$1,201,681.48** in total sales revenue, an average sales value of **$140.99** per listing (median **$143.01**), and a strong average customer rating of **3.97 / 5.00**.

> **Dataset Source & Integrity Note:** This analysis uses the publicly available Blinkit Grocery Sales dataset (`data/blinkit_sales.csv`, sourced from `jitenderkumardas/Blinkit-Retail-Performance-Analysis` on GitHub), an educational retail benchmark dataset modeled on Blinkit operations. All raw records were preserved untouched, and all figures below are computed directly from the cleaned dataset (`8,523` rows, `0` missing values after SKU-level imputation, `0` duplicates).

---

## Key Performance Indicators (KPIs)

| Metric | Value |
| :--- | ---: |
| **Total Sales Revenue** | **$1,201,681.48** |
| **Average Sales per Record** | **$140.99** |
| **Median Sales per Record** | **$143.01** |
| **Total Item-Outlet Records** | **8,523** |
| **Unique Product SKUs** | **1,559** |
| **Total Outlets** | **10** |
| **Product Categories (`Item Type`)** | **16** |
| **Average Customer Rating** | **3.97 / 5.00** |

---

## 10 Data-Driven Business Insights

### 1. Fresh Produce and Snack Foods Anchor Total Revenue
- **What the data shows:** `Fruits and Vegetables` (**$178,124.08**, 14.82% share, 1,232 items) and `Snack Foods` (**$175,433.92**, 14.60% share, 1,200 items) are the top two revenue drivers, together contributing **29.42% ($353,558.00)** of total sales.
- **Why it matters:** Everyday perishable produce and high-velocity impulse snacks generate the highest order frequency and sustain customer retention on quick-commerce platforms.
- **Practical Recommendation:** Prioritize dark-store stock depth, automated reorder triggers, and cold-chain quality checks for `Fruits and Vegetables` and top-moving `Snack Foods` SKUs to eliminate peak-hour stockouts.

### 2. Household and Dairy Deliver the Highest Average Sales per Listing
- **What the data shows:** Although `Household` ranks 3rd in total revenue (**$135,976.53**, 910 items), it achieves the highest average sales per listing at **$149.42**, followed by `Dairy` (**$148.50**, 682 items) and `Starchy Foods` (**$147.84**, 148 items) — well above the overall mean of **$140.99**.
- **Why it matters:** Higher average revenue per SKU improves average order value (AOV) and delivery unit economics without increasing pick-and-pack item counts.
- **Practical Recommendation:** Feature `Household` essentials and `Dairy` staples as "Frequently Bought Together" cart add-ons alongside fresh produce orders.

### 3. Low Fat Products Drive Nearly Two-Thirds of Sales
- **What the data shows:** After standardizing inconsistent labels (`LF` and `low fat` into `Low Fat`; `reg` into `Regular`), `Low Fat` products account for **$776,319.68 (64.60%)** across 5,517 listings, compared to **$425,361.80 (35.40%)** across 3,006 listings for `Regular` products. Average sales per item are virtually identical (**$140.71** vs. **$141.50**).
- **Why it matters:** Customer demand strongly favors `Low Fat` / standard health-conscious grocery options across all city tiers (`Tier 1`: 63.9%, `Tier 2`: 64.7%, `Tier 3`: 65.0% `Low Fat` share).
- **Practical Recommendation:** Align dark-store shelf allocation and procurement budgets roughly **65:35** in favor of `Low Fat` SKUs while maintaining core `Regular` bestsellers.

### 4. Supermarket Type1 Is the Backbone of Blinkit's Revenue
- **What the data shows:** The 6 `Supermarket Type1` outlets generate **$787,549.89 (65.54%)** of total revenue across 5,577 item listings, outperforming `Grocery Store` (**$151,939.15**, 12.64%), `Supermarket Type2` (**$131,477.77**, 10.94%), and `Supermarket Type3` (**$130,714.67**, 10.88%).
- **Why it matters:** Standard `Supermarket Type1` stores consistently support ~930 active SKUs per outlet, creating a reliable ~\$129K–\$133K revenue baseline per location.
- **Practical Recommendation:** Use the `Supermarket Type1` (~930 SKU) assortment template as the benchmark model for upcoming store launches.

### 5. Grocery Stores Match Supermarkets in Unit Economics and Ratings, Limited Only by Catalog Size
- **What the data shows:** Individual `Grocery Store` outlets (`OUT010`: **$78,131.56**, 555 items; `OUT019`: **$73,807.58**, 528 items) trail supermarket outlets (\$129,103.96–\$133,103.91, ~926–935 items) in total revenue by ~42%. However, their average sale per item (**$140.29**) matches `Supermarket Type1` (**$141.21**), and their average rating (**3.99**) is the **highest** of all outlet types.
- **Why it matters:** These smaller outlets enjoy strong customer satisfaction and pricing power; their lower revenue stems purely from carrying ~41% fewer SKUs.
- **Practical Recommendation:** Expand high-velocity `Fruits and Vegetables`, `Snack Foods`, `Household`, and `Dairy` SKUs in `OUT010` and `OUT019` to capture immediate revenue upside.

### 6. Tier 3 Cities Generate the Highest Overall Revenue Share
- **What the data shows:** `Tier 3` outlets generate **$472,133.03 (39.29%)** across 3,350 records, followed by `Tier 2` (**$393,150.64**, 32.72%, 2,785 records) and `Tier 1` (**$336,397.81**, 28.00%, 2,388 records). Average sales per item remain tightly consistent across tiers (**$140.87** in Tier 1, **$141.17** in Tier 2, **$140.94** in Tier 3).
- **Why it matters:** Non-metro (`Tier 2` and `Tier 3`) markets generate **72.01%** of total sales with no drop in per-item spending, proving strong demand outside Tier 1 metros.
- **Practical Recommendation:** Prioritize dark-store expansion and localized supplier partnerships in high-density `Tier 2` and `Tier 3` neighborhoods.

### 7. Medium and Small Outlets Account for Nearly 80% of Total Revenue
- **What the data shows:** `Medium` outlet-size listings generate **$507,895.73 (42.27%)** and `Small` listings generate **$444,794.17 (37.01%)**, while `High`-size listings contribute **$248,991.58 (20.72%)** with a slightly higher average sale (**$142.04** vs. **$139.88** for `Medium`).
- **Why it matters:** Smaller and medium-footprint stores deliver **79.28%** of total sales, confirming that quick-commerce thrives on distributed neighborhood micro-fulfillment rather than oversized warehouses. *(Note: In the raw dataset, `OUT010`, `OUT017`, and `OUT045` contain mixed `Outlet Size` labels at the row level.)*
- **Practical Recommendation:** Invest in agile Small/Medium dark stores located closer to dense residential zones to optimize 10-minute delivery SLAs and rent-to-revenue ratios.

### 8. Newer Outlets Achieve Top Performance Quickly Regardless of Store Age
- **What the data shows:** The newest supermarket outlets — `OUT035` opened in **2017** (**$133,103.91**, highest avg sales **$143.12**) and `OUT018` opened in **2022** (**$131,477.77**, avg **$141.68**) — match or outperform older outlets from **2000** (`OUT013`: **$131,809.02**) and **2012** (`OUT049`: **$130,476.86**). Overall correlation between `Outlet Establishment Year` and `Sales` is near zero (`r = +0.005`).
- **Why it matters:** New stores do not suffer a prolonged ramp-up disadvantage when stocked with a full ~930-SKU catalog.
- **Practical Recommendation:** Replicate the `OUT035` and `OUT018` launch assortment and promotional playbook for new market entries.

### 9. Baking Goods and Soft Drinks Lag in Average Ticket Value, While Seafood & Breakfast Are Under-Stocked
- **What the data shows:** `Baking Goods` posts the lowest average sales per listing (**$126.38** across 648 items, total **$81,894.74**), followed by `Health and Hygiene` (**$130.82**) and `Soft Drinks` (**$131.49**). Conversely, `Seafood` (**$9,077.87**, 64 items) and `Breakfast` (**$15,596.70**, 110 items) have solid average sales (**$141.84** and **$141.79**) but minimal catalog presence.
- **Why it matters:** Low-ticket categories compress basket margins, whereas high-ticket niche categories may be losing potential demand due to limited SKU availability.
- **Practical Recommendation:** Introduce value multipacks/combo deals for `Baking Goods` and `Soft Drinks` to boost order size, and test expanding `Breakfast` and `Starchy Foods` SKUs in top-performing supermarkets.

### 10. Sales Show Near-Zero Linear Correlation with Weight, Visibility, or Rating — While Catalog Gaps Exist
- **What the data shows:** Pearson correlations with `Sales` are near zero for `Item Weight` (`r = +0.026`), `Item Visibility` (`r = -0.006`), `Rating` (`r = +0.011`), and `Outlet Establishment Year` (`r = +0.005`). Data cleaning also uncovered **1,463 missing weights** (100% concentrated in `OUT027` and `OUT019`) and **526 records** with `0.0` `Item Visibility`.
- **Why it matters:** Simply increasing app/shelf visibility or stocking heavier packages does not raise per-item revenue; category mix and outlet assortment drive performance. Meanwhile, missing weight/visibility fields indicate catalog ingestion gaps.
- **Recommendation:** Enforce mandatory SKU validation checks (non-null `Item Weight`, `Item Visibility > 0`, standardized `Item Fat Content`) in Blinkit's inventory onboarding pipeline, and allocate marketing spend toward high-margin category bundles rather than generic visibility boosts.

---

## Summary Action Plan

| Priority | Initiative | Target Segment | Expected Impact |
| :---: | :--- | :--- | :--- |
| **1** | Expand core SKU catalog (~540 → 750+ SKUs) | Grocery Stores (`OUT010`, `OUT019`) | Higher total store revenue while preserving 3.99 rating |
| **2** | Prioritize Small/Medium `Supermarket Type1` expansion | `Tier 2` & `Tier 3` cities | Capture fast-growing non-metro demand (72% revenue base) |
| **3** | Launch cross-sell bundles & multipacks | `Household`, `Dairy`, `Baking Goods` | Increase average sales per order above $141 |
| **4** | Automate SKU metadata validation at onboarding | `OUT027`, `OUT019`, all new SKUs | Eliminate missing weights, zero visibility, & label typos |
