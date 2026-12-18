"""Product Analysis page: Item types, top categories, fat content, and SKU-level comparison."""

import pandas as pd
import plotly.express as px
import streamlit as st

from dashboard_components.kpi_cards import render_kpi_cards
from dashboard_components.styles import BLINKIT_CORAL, BLINKIT_TEAL, style_plotly


def render_product_page(df: pd.DataFrame, kpis: dict) -> None:
    """Render the Product Analysis dashboard page."""
    render_kpi_cards(kpis)
    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    cat_summary = (
        df.groupby("Item Type", as_index=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Avg_Sales=("Sales", "mean"),
            Item_Count=("Sales", "count"),
            Avg_Rating=("Rating", "mean"),
        )
        .sort_values("Total_Sales", ascending=False)
    )
    cat_summary["Sales_Share (%)"] = (cat_summary["Total_Sales"] / kpis["total_sales"]) * 100

    # Row 1: Item Type Performance (Total vs Average Sales) & Top-Selling Categories
    col1, col2 = st.columns([1.25, 1])

    with col1:
        fig_scatter = px.scatter(
            cat_summary,
            x="Item_Count",
            y="Avg_Sales",
            size="Total_Sales",
            color="Total_Sales",
            hover_name="Item Type",
            text="Item Type",
            color_continuous_scale="Viridis",
            size_max=45,
            custom_data=["Total_Sales", "Avg_Rating"],
        )
        fig_scatter.update_traces(
            textposition="top center",
            textfont={"size": 9},
            hovertemplate=(
                "<b>%{hovertext}</b><br>"
                "Total Sales: $%{customdata[0]:,.2f}<br>"
                "Avg Sales: $%{y:,.2f}<br>"
                "Listings: %{x:,}<br>"
                "Avg Rating: %{customdata[1]:.2f}<extra></extra>"
            ),
        )
        fig_scatter.update_xaxes(title="Number of Listings (Volume)")
        fig_scatter.update_yaxes(title="Average Sales per Listing ($)", tickprefix="$")
        fig_scatter.update_layout(coloraxis_showscale=False)
        st.plotly_chart(
            style_plotly(fig_scatter, "Item Type Performance: Volume vs. Average Sales", height=440),
            width="stretch",
        )

    with col2:
        max_cats = max(1, len(cat_summary))
        top_n_cat = st.slider(
            "Top N Categories",
            min_value=1,
            max_value=max_cats,
            value=min(8, max_cats),
            key="slider_top_cats",
        ) if max_cats > 1 else 1

        top_cat_df = cat_summary.head(top_n_cat).sort_values("Total_Sales", ascending=True)
        fig_top_cat = px.bar(
            top_cat_df,
            x="Total_Sales",
            y="Item Type",
            orientation="h",
            color="Avg_Sales",
            color_continuous_scale=["#99F6E4", "#0C831F"],
            custom_data=["Avg_Sales", "Sales_Share (%)"],
        )
        fig_top_cat.update_traces(
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Total Sales: $%{x:,.2f}<br>"
                "Avg Sales: $%{customdata[0]:,.2f}<br>"
                "Share: %{customdata[1]:.2f}%<extra></extra>"
            )
        )
        fig_top_cat.update_xaxes(title="Total Sales ($)", tickprefix="$")
        fig_top_cat.update_yaxes(title="")
        fig_top_cat.update_layout(coloraxis_colorbar={"title": "Avg ($)"})
        st.plotly_chart(
            style_plotly(fig_top_cat, f"Top {top_n_cat} Selling Categories (Total & Share)", height=390),
            width="stretch",
        )

    # Row 1B: Sales by Item Type & Average Sales by Category
    col_it1, col_it2 = st.columns(2)
    with col_it1:
        it_sorted_total = cat_summary.sort_values("Total_Sales", ascending=True)
        fig_it_total = px.bar(
            it_sorted_total,
            x="Total_Sales",
            y="Item Type",
            orientation="h",
            color="Total_Sales",
            color_continuous_scale=["#A7F3D0", "#0C831F"],
            custom_data=["Sales_Share (%)", "Item_Count"],
        )
        fig_it_total.update_traces(
            hovertemplate="<b>%{y}</b><br>Total Sales: $%{x:,.2f}<br>Share: %{customdata[0]:.2f}%<br>Items: %{customdata[1]:,}<extra></extra>"
        )
        fig_it_total.update_layout(coloraxis_showscale=False)
        fig_it_total.update_xaxes(title="Total Sales ($)", tickprefix="$")
        fig_it_total.update_yaxes(title="")
        st.plotly_chart(
            style_plotly(fig_it_total, "Sales by Item Type (All Categories)", height=440),
            width="stretch",
        )

    with col_it2:
        it_sorted_avg = cat_summary.sort_values("Avg_Sales", ascending=True)
        fig_it_avg = px.bar(
            it_sorted_avg,
            x="Avg_Sales",
            y="Item Type",
            orientation="h",
            color="Avg_Sales",
            color_continuous_scale=["#BFDBFE", "#1D3557"],
            custom_data=["Total_Sales", "Item_Count"],
        )
        fig_it_avg.update_traces(
            hovertemplate="<b>%{y}</b><br>Average Sales: $%{x:,.2f}<br>Total Sales: $%{customdata[0]:,.2f}<br>Items: %{customdata[1]:,}<extra></extra>"
        )
        fig_it_avg.update_layout(coloraxis_showscale=False)
        fig_it_avg.update_xaxes(title="Average Sales per Listing ($)", tickprefix="$")
        fig_it_avg.update_yaxes(title="")
        st.plotly_chart(
            style_plotly(fig_it_avg, "Average Sales by Category", height=440),
            width="stretch",
        )

    # Row 2: Fat Content Analysis
    col_fat1, col_fat2 = st.columns([1, 1.35])

    with col_fat1:
        fat_df = (
            df.groupby("Item Fat Content", as_index=False)
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
            )
            .sort_values("Total_Sales", ascending=False)
        )
        fig_fat = px.pie(
            fat_df,
            names="Item Fat Content",
            values="Total_Sales",
            hole=0.48,
            color="Item Fat Content",
            color_discrete_map={"Low Fat": BLINKIT_TEAL, "Regular": BLINKIT_CORAL},
        )
        fig_fat.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate="<b>%{label}</b><br>Total Sales: $%{value:,.2f}<br>Share: %{percent}<extra></extra>",
        )
        st.plotly_chart(
            style_plotly(fig_fat, "Fat Content Sales Share", height=390),
            width="stretch",
        )

    with col_fat2:
        fat_cat_df = (
            df.groupby(["Item Type", "Item Fat Content"], as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=False)
        )
        fig_fat_cat = px.bar(
            fat_cat_df,
            x="Item Type",
            y="Sales",
            color="Item Fat Content",
            barmode="stack",
            color_discrete_map={"Low Fat": BLINKIT_TEAL, "Regular": BLINKIT_CORAL},
        )
        fig_fat_cat.update_xaxes(title="", tickangle=-35)
        fig_fat_cat.update_yaxes(title="Total Sales ($)", tickprefix="$")
        fig_fat_cat.update_layout(legend={"orientation": "h", "y": 1.12, "x": 0.5, "xanchor": "center", "title": ""})
        st.plotly_chart(
            style_plotly(fig_fat_cat, "Category Sales Split by Fat Content", height=390),
            width="stretch",
        )

    # Row 3: Product-Level (SKU) Sales Comparison
    st.subheader("Product-Level (SKU) Sales Comparison")
    sku_df = (
        df.groupby(["Item Identifier", "Item Type", "Item Fat Content"], as_index=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Avg_Sales=("Sales", "mean"),
            Outlets_Stocked=("Outlet Identifier", "nunique"),
            Avg_Rating=("Rating", "mean"),
        )
        .sort_values("Total_Sales", ascending=False)
    )

    max_skus = max(1, min(25, len(sku_df)))
    top_n_sku = st.slider(
        "Number of Top Products (SKUs) to Compare",
        min_value=1,
        max_value=max_skus,
        value=min(10, max_skus),
        key="slider_top_skus",
    ) if max_skus > 1 else 1

    top_sku_plot = sku_df.head(top_n_sku).copy()
    top_sku_plot["Label"] = top_sku_plot["Item Identifier"] + " (" + top_sku_plot["Item Type"] + ")"
    top_sku_plot = top_sku_plot.sort_values("Total_Sales", ascending=True)

    fig_sku = px.bar(
        top_sku_plot,
        x="Total_Sales",
        y="Label",
        color="Item Type",
        orientation="h",
        custom_data=["Avg_Sales", "Outlets_Stocked", "Avg_Rating", "Item Fat Content"],
    )
    fig_sku.update_traces(
        hovertemplate=(
            "<b>%{y}</b> (%{customdata[3]})<br>"
            "Total Sales: $%{x:,.2f}<br>"
            "Avg Sales: $%{customdata[0]:,.2f}<br>"
            "Outlets Stocked: %{customdata[1]}<br>"
            "Avg Rating: %{customdata[2]:.2f}<extra></extra>"
        )
    )
    fig_sku.update_xaxes(title="Total Sales ($)", tickprefix="$")
    fig_sku.update_yaxes(title="")
    st.plotly_chart(
        style_plotly(fig_sku, f"Top {top_n_sku} Performing Products (SKUs)", height=max(360, top_n_sku * 34)),
        width="stretch",
    )

    with st.expander("Search & Inspect All Matching Product SKUs"):
        search_sku = st.text_input("Filter by Item Identifier or Category", placeholder="e.g. FDU12 or Dairy")
        view_sku = sku_df
        if search_sku:
            q = search_sku.strip().lower()
            view_sku = sku_df[
                sku_df["Item Identifier"].str.lower().str.contains(q)
                | sku_df["Item Type"].str.lower().str.contains(q)
            ]
        st.dataframe(
            view_sku.head(100).style.format({
                "Total_Sales": "${:,.2f}",
                "Avg_Sales": "${:,.2f}",
                "Avg_Rating": "{:.2f}",
            }),
            width="stretch",
            hide_index=True,
        )
