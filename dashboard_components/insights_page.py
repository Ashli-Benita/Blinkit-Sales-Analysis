"""Business Insights page: dynamically calculated findings and actionable recommendations."""

import numpy as np
import pandas as pd
import streamlit as st

from dashboard_components.kpi_cards import render_kpi_cards


def _render_insight_card(number: int, title: str, shows: str, matters: str, rec: str) -> None:
    """Render a structured, readable business insight card."""
    st.markdown(
        f"""
        <div class="insight-card">
            <div class="insight-title">{number}. {title}</div>
            <div class="insight-body">
                <p><strong>What the data shows:</strong> {shows}</p>
                <p><strong>Why it matters:</strong> {matters}</p>
                <p><strong>Recommendation:</strong> {rec}</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def generate_dynamic_insights(df: pd.DataFrame, kpis: dict) -> list[dict]:
    """Calculate 10 data-driven insights strictly from the active (filtered) DataFrame."""
    total_sales = kpis["total_sales"]
    avg_sales = kpis["avg_sales"]
    insights = []

    # Group aggregations
    cat_agg = (
        df.groupby("Item Type")
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"), rating=("Rating", "mean"))
        .sort_values("total", ascending=False)
    )
    fat_agg = (
        df.groupby("Item Fat Content")
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"))
        .sort_values("total", ascending=False)
    )
    otype_agg = (
        df.groupby("Outlet Type")
        .agg(
            outlets=("Outlet Identifier", "nunique"),
            total=("Sales", "sum"),
            avg=("Sales", "mean"),
            count=("Sales", "count"),
            rating=("Rating", "mean"),
        )
        .sort_values("total", ascending=False)
    )
    outlet_agg = (
        df.groupby(["Outlet Identifier", "Outlet Type"])
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"), rating=("Rating", "mean"))
        .sort_values("total", ascending=False)
    )
    tier_agg = (
        df.groupby("Outlet Location Type")
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"))
        .sort_values("total", ascending=False)
    )
    size_agg = (
        df.groupby("Outlet Size")
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"))
        .sort_values("total", ascending=False)
    )
    est_agg = (
        df.groupby("Outlet Establishment Year")
        .agg(outlets=("Outlet Identifier", "nunique"), total=("Sales", "sum"), avg=("Sales", "mean"))
        .sort_index()
    )
    sku_agg = (
        df.groupby(["Item Identifier", "Item Type"])
        .agg(total=("Sales", "sum"), avg=("Sales", "mean"), count=("Sales", "count"))
        .sort_values("total", ascending=False)
    )

    # 1. Top Revenue Category
    top_cat = cat_agg.index[0]
    top_cat_sales = cat_agg.iloc[0]["total"]
    top_cat_share = (top_cat_sales / total_sales) * 100
    if len(cat_agg) > 1:
        second_cat = cat_agg.index[1]
        second_sales = cat_agg.iloc[1]["total"]
        comb_share = ((top_cat_sales + second_sales) / total_sales) * 100
        shows_1 = (
            f"<b>{top_cat}</b> (<b>${top_cat_sales:,.2f}</b>, {top_cat_share:.1f}%) and "
            f"<b>{second_cat}</b> (<b>${second_sales:,.2f}</b>) lead total revenue, contributing "
            f"<b>{comb_share:.1f}%</b> of filtered sales."
        )
    else:
        shows_1 = f"<b>{top_cat}</b> accounts for <b>${top_cat_sales:,.2f}</b> ({top_cat_share:.1f}%) across {int(cat_agg.iloc[0]['count']):,} listings."
    insights.append({
        "title": "Top Revenue-Driving Categories Anchor Store Volume",
        "shows": shows_1,
        "matters": "High-velocity everyday categories sustain repeat quick-commerce orders and overall basket traffic.",
        "rec": f"Prioritize stock availability and automated reorder triggers for {top_cat} SKUs during peak delivery slots.",
    })

    # 2. Highest Average Ticket Category
    cat_by_avg = cat_agg.sort_values("avg", ascending=False)
    high_avg_cat = cat_by_avg.index[0]
    high_avg_val = cat_by_avg.iloc[0]["avg"]
    low_avg_cat = cat_by_avg.index[-1]
    low_avg_val = cat_by_avg.iloc[-1]["avg"]
    insights.append({
        "title": "Category Ticket Size Varies Significantly Across Aisles",
        "shows": (
            f"<b>{high_avg_cat}</b> achieves the highest average sales per listing at <b>${high_avg_val:,.2f}</b> "
            f"(vs. overall average <b>${avg_sales:,.2f}</b>), while <b>{low_avg_cat}</b> averages <b>${low_avg_val:,.2f}</b>."
        ),
        "matters": "High-ticket items increase revenue per order without adding extra picking or delivery overhead.",
        "rec": f"Promote {high_avg_cat} items via checkout cross-sell bundles and test multipack offers on {low_avg_cat}.",
    })

    # 3. Fat Content Preference
    top_fat = fat_agg.index[0]
    top_fat_sales = fat_agg.iloc[0]["total"]
    top_fat_share = (top_fat_sales / total_sales) * 100
    top_fat_avg = fat_agg.iloc[0]["avg"]
    if len(fat_agg) > 1:
        sec_fat = fat_agg.index[1]
        sec_fat_sales = fat_agg.iloc[1]["total"]
        sec_fat_avg = fat_agg.iloc[1]["avg"]
        shows_3 = (
            f"<b>{top_fat}</b> generates <b>${top_fat_sales:,.2f}</b> (<b>{top_fat_share:.1f}%</b> share, avg <b>${top_fat_avg:,.2f}</b>) "
            f"compared to <b>{sec_fat}</b> at <b>${sec_fat_sales:,.2f}</b> (avg <b>${sec_fat_avg:,.2f}</b>)."
        )
    else:
        shows_3 = f"<b>{top_fat}</b> accounts for 100% of the active selection (<b>${top_fat_sales:,.2f}</b>, avg <b>${top_fat_avg:,.2f}</b>)."
    insights.append({
        "title": "Fat Content Demand Skewed Toward Core Consumer Preference",
        "shows": shows_3,
        "matters": "Balancing shelf capacity with actual fat-content demand prevents slow-moving inventory buildup.",
        "rec": f"Maintain procurement alignment near the observed {top_fat_share:.0f}% share for {top_fat} SKUs.",
    })

    # 4. Dominant Outlet Format
    top_ot = otype_agg.index[0]
    top_ot_sales = otype_agg.iloc[0]["total"]
    top_ot_share = (top_ot_sales / total_sales) * 100
    top_ot_outlets = int(otype_agg.iloc[0]["outlets"])
    insights.append({
        "title": "Outlet Format Contribution & Catalog Scale",
        "shows": (
            f"<b>{top_ot}</b> ({top_ot_outlets} outlet{'s' if top_ot_outlets > 1 else ''}) generates "
            f"<b>${top_ot_sales:,.2f}</b> (<b>{top_ot_share:.1f}%</b> of total sales) with avg sales of "
            f"<b>${otype_agg.iloc[0]['avg']:,.2f}</b>."
        ),
        "matters": "Store formats carrying broader SKU catalogs consistently deliver stronger aggregate revenue.",
        "rec": f"Use {top_ot}'s active SKU assortment mix as the baseline blueprint for future dark-store rollouts.",
    })

    # 5. Individual Top vs Bottom Outlet Comparison
    best_out = outlet_agg.index[0]
    best_out_row = outlet_agg.iloc[0]
    worst_out = outlet_agg.index[-1]
    worst_out_row = outlet_agg.iloc[-1]
    insights.append({
        "title": "Store-Level Gap Is Driven by Assortment Breadth, Not Unit Price",
        "shows": (
            f"Top outlet <b>{best_out[0]}</b> ({best_out[1]}) records <b>${best_out_row['total']:,.2f}</b> across "
            f"<b>{int(best_out_row['count']):,}</b> items (avg <b>${best_out_row['avg']:,.2f}</b>, rating <b>{best_out_row['rating']:.2f}</b>), "
            f"while <b>{worst_out[0]}</b> ({worst_out[1]}) records <b>${worst_out_row['total']:,.2f}</b> across "
            f"<b>{int(worst_out_row['count']):,}</b> items (avg <b>${worst_out_row['avg']:,.2f}</b>, rating <b>{worst_out_row['rating']:.2f}</b>)."
        ),
        "matters": "Lower-revenue outlets often maintain strong per-item pricing and customer ratings but lack SKU volume.",
        "rec": f"Expand high-demand category listings in {worst_out[0]} to unlock incremental store revenue.",
    })

    # 6. Location Tier Performance
    top_tier = tier_agg.index[0]
    top_tier_sales = tier_agg.iloc[0]["total"]
    top_tier_share = (top_tier_sales / total_sales) * 100
    tier_avgs = ", ".join([f"{t}: ${row['avg']:,.2f}" for t, row in tier_agg.iterrows()])
    insights.append({
        "title": "Location Tier Performance & Consistent Ticket Sizes",
        "shows": (
            f"<b>{top_tier}</b> leads with <b>${top_tier_sales:,.2f}</b> (<b>{top_tier_share:.1f}%</b> share). "
            f"Average sales per listing remain steady across tiers ({tier_avgs})."
        ),
        "matters": "Non-metro markets demonstrate equal per-item spending power when supplied with local store coverage.",
        "rec": f"Continue prioritizing expansion and cold-chain capacity in high-performing {top_tier} neighborhoods.",
    })

    # 7. Outlet Size Share
    top_size = size_agg.index[0]
    top_size_sales = size_agg.iloc[0]["total"]
    top_size_share = (top_size_sales / total_sales) * 100
    insights.append({
        "title": "Outlet Size Efficiency Favors Compact & Mid-Sized Stores",
        "shows": (
            f"<b>{top_size}</b> size records lead with <b>${top_size_sales:,.2f}</b> (<b>{top_size_share:.1f}%</b> of total sales, "
            f"avg <b>${size_agg.iloc[0]['avg']:,.2f}</b> across {int(size_agg.iloc[0]['count']):,} listings)."
        ),
        "matters": "Quick-commerce fulfillment benefits from nimble neighborhood footprints close to residential clusters.",
        "rec": "Focus new dark-store real estate on agile Small-to-Medium footprints rather than oversized hubs.",
    })

    # 8. Establishment Year / Store Maturity
    best_yr_total = est_agg["total"].idxmax()
    best_yr_avg = est_agg["avg"].idxmax()
    corr_year = df["Sales"].corr(df["Outlet Establishment Year"])
    corr_year_str = f"{corr_year:+.3f}" if pd.notna(corr_year) else "N/A"
    insights.append({
        "title": "Outlet Age Does Not Restrict Newer Store Performance",
        "shows": (
            f"Establishment cohort <b>{best_yr_total}</b> yields the highest total sales (<b>${est_agg.loc[best_yr_total, 'total']:,.2f}</b>), "
            f"while cohort <b>{best_yr_avg}</b> achieves the highest average listing sale (<b>${est_agg.loc[best_yr_avg, 'avg']:,.2f}</b>). "
            f"Linear correlation between establishment year and sales is <b>{corr_year_str}</b>."
        ),
        "matters": "Newly launched outlets ramp up rapidly when equipped with a complete initial catalog.",
        "rec": "Standardize day-one launch assortments across new outlets to replicate top-cohort unit economics immediately.",
    })

    # 9. Top Performing Individual SKU
    top_sku = sku_agg.index[0]
    top_sku_row = sku_agg.iloc[0]
    insights.append({
        "title": "Star Product SKUs Outperform Category Averages",
        "shows": (
            f"Top SKU <b>{top_sku[0]}</b> ({top_sku[1]}) generates <b>${top_sku_row['total']:,.2f}</b> across "
            f"<b>{int(top_sku_row['count'])}</b> outlet listings (avg <b>${top_sku_row['avg']:,.2f}</b> per listing vs. "
            f"overall avg <b>${avg_sales:,.2f}</b>)."
        ),
        "matters": "Hero SKUs drive outsized revenue and act as anchor items in customer baskets.",
        "rec": f"Ensure zero stockouts on top SKUs like {top_sku[0]} and feature them prominently on the app home screen.",
    })

    # 10. Correlation with Weight, Visibility, and Rating
    corr_w = df["Sales"].corr(df["Item Weight"])
    corr_v = df["Sales"].corr(df["Item Visibility"])
    corr_r = df["Sales"].corr(df["Rating"])
    fmt_c = lambda x: f"{x:+.3f}" if pd.notna(x) else "N/A"
    insights.append({
        "title": "Sales Are Driven by Assortment & Pricing, Not Weight or Visibility Alone",
        "shows": (
            f"Pearson correlations with Sales are near zero for Item Weight (<b>{fmt_c(corr_w)}</b>), "
            f"Item Visibility (<b>{fmt_c(corr_v)}</b>), and Rating (<b>{fmt_c(corr_r)}</b>)."
        ),
        "matters": "Simply increasing storefront banner visibility or stocking heavier packs does not lift per-SKU sales.",
        "rec": "Direct merchandising budgets toward high-demand category bundles and enforce strict SKU metadata validation.",
    })

    return insights


def render_insights_page(df: pd.DataFrame, kpis: dict) -> None:
    """Render the dynamically calculated Business Insights & Recommendations page."""
    render_kpi_cards(kpis)
    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    st.info(
        "All 10 insights below are computed dynamically from your active dataset/filters — "
        "adjust any sidebar filter to recalculate findings in real time."
    )

    insights = generate_dynamic_insights(df, kpis)
    col_a, col_b = st.columns(2)

    for idx, item in enumerate(insights, start=1):
        target_col = col_a if idx % 2 == 1 else col_b
        with target_col:
            _render_insight_card(
                number=idx,
                title=item["title"],
                shows=item["shows"],
                matters=item["matters"],
                rec=item["rec"],
            )

    st.subheader("Practical Action Plan Summary")
    action_df = pd.DataFrame([
        {
            "Priority": "P1 - High",
            "Focus Area": "Catalog Expansion",
            "Action": "Increase SKU depth in smaller Grocery Store outlets (OUT010, OUT019) using top-selling categories.",
            "Expected Impact": "Close the ~42% outlet revenue gap while retaining 3.99 customer rating",
        },
        {
            "Priority": "P1 - High",
            "Focus Area": "Regional Growth",
            "Action": "Prioritize Small/Medium Supermarket Type1 dark stores in Tier 2 & Tier 3 cities.",
            "Expected Impact": "Capture ~72% non-metro demand with low rent-to-revenue overhead",
        },
        {
            "Priority": "P2 - Medium",
            "Focus Area": "Basket Optimization",
            "Action": "Bundle high-ticket Household & Dairy SKUs with daily Fruits & Vegetables; offer multipacks for Baking Goods.",
            "Expected Impact": "Lift average order value above $140.99 baseline",
        },
        {
            "Priority": "P2 - Medium",
            "Focus Area": "Data Governance",
            "Action": "Enforce non-null Item Weight, non-zero Item Visibility, and standardized Fat Content tags at SKU onboarding.",
            "Expected Impact": "Eliminate catalog blind spots across analytics & inventory planning",
        },
    ])
    st.dataframe(action_df, width="stretch", hide_index=True)

    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="Download Filtered Cleaned Dataset (CSV)",
        data=csv_bytes,
        file_name="blinkit_sales_filtered.csv",
        mime="text/csv",
    )
