"""Overview page: KPIs, Sales by Category, Sales by Outlet, and Sales Distribution."""

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from dashboard_components.kpi_cards import render_kpi_cards
from dashboard_components.styles import (
    BLINKIT_DARK,
    BLINKIT_GREEN,
    BLINKIT_TEAL,
    PALETTE_PRIMARY,
    style_plotly,
)


def render_overview_page(df: pd.DataFrame, kpis: dict) -> None:
    """Render the Overview dashboard page."""
    render_kpi_cards(kpis)
    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # Row 1: Sales by Category & Sales by Outlet
    col_left, col_right = st.columns([1.15, 1])

    with col_left:
        cat_df = (
            df.groupby("Item Type", as_index=False)
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
            )
            .sort_values("Total_Sales", ascending=True)
        )
        fig_cat = px.bar(
            cat_df,
            x="Total_Sales",
            y="Item Type",
            orientation="h",
            color="Total_Sales",
            color_continuous_scale=["#A7F3D0", "#2A9D8F", "#0C831F"],
            custom_data=["Avg_Sales", "Items"],
        )
        fig_cat.update_traces(
            hovertemplate=(
                "<b>%{y}</b><br>"
                "Total Sales: $%{x:,.2f}<br>"
                "Avg Sales: $%{customdata[0]:,.2f}<br>"
                "Items: %{customdata[1]:,}<extra></extra>"
            )
        )
        fig_cat.update_layout(coloraxis_showscale=False)
        fig_cat.update_xaxes(title="Total Sales ($)", tickprefix="$")
        fig_cat.update_yaxes(title="")
        st.plotly_chart(
            style_plotly(fig_cat, "Sales by Category (Item Type)", height=470),
            width="stretch",
        )

    with col_right:
        outlet_df = (
            df.groupby(["Outlet Identifier", "Outlet Type"], as_index=False)
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
                Avg_Rating=("Rating", "mean"),
            )
            .sort_values("Total_Sales", ascending=True)
        )
        fig_outlet = px.bar(
            outlet_df,
            x="Total_Sales",
            y="Outlet Identifier",
            color="Outlet Type",
            orientation="h",
            color_discrete_sequence=PALETTE_PRIMARY,
            custom_data=["Outlet Type", "Avg_Sales", "Items", "Avg_Rating"],
        )
        fig_outlet.update_traces(
            hovertemplate=(
                "<b>%{y}</b> (%{customdata[0]})<br>"
                "Total Sales: $%{x:,.2f}<br>"
                "Avg Sales: $%{customdata[1]:,.2f}<br>"
                "Items: %{customdata[2]:,}<br>"
                "Avg Rating: %{customdata[3]:.2f}<extra></extra>"
            )
        )
        fig_outlet.update_xaxes(title="Total Sales ($)", tickprefix="$")
        fig_outlet.update_yaxes(title="", categoryorder="total ascending")
        fig_outlet.update_layout(
            legend={
                "orientation": "h",
                "yanchor": "top",
                "y": -0.15,
                "xanchor": "center",
                "x": 0.5,
                "title": "",
            }
        )
        st.plotly_chart(
            style_plotly(fig_outlet, "Sales by Outlet", height=470),
            width="stretch",
        )

    # Row 2: Sales Distribution
    col_dist1, col_dist2 = st.columns([1.3, 1])

    with col_dist1:
        fig_hist = px.histogram(
            df,
            x="Sales",
            nbins=30,
            color_discrete_sequence=[BLINKIT_TEAL],
            opacity=0.85,
        )
        mean_val = float(np.mean(df["Sales"]))
        median_val = float(np.median(df["Sales"]))
        fig_hist.add_vline(
            x=mean_val,
            line_dash="dash",
            line_color="#E63946",
            line_width=2,
            annotation_text=f"Mean: ${mean_val:.2f}",
            annotation_position="top right",
        )
        fig_hist.add_vline(
            x=median_val,
            line_dash="dot",
            line_color=BLINKIT_DARK,
            line_width=2,
            annotation_text=f"Median: ${median_val:.2f}",
            annotation_position="top left",
        )
        fig_hist.update_xaxes(title="Sales ($)", tickprefix="$")
        fig_hist.update_yaxes(title="Number of Item Listings")
        st.plotly_chart(
            style_plotly(fig_hist, "Sales Distribution Across Item Listings", height=370),
            width="stretch",
        )

    with col_dist2:
        fig_box = px.box(
            df,
            x="Outlet Type",
            y="Sales",
            color="Outlet Type",
            color_discrete_sequence=PALETTE_PRIMARY,
        )
        fig_box.update_layout(showlegend=False)
        fig_box.update_xaxes(title="")
        fig_box.update_yaxes(title="Sales ($)", tickprefix="$")
        st.plotly_chart(
            style_plotly(fig_box, "Sales Spread by Outlet Type", height=370),
            width="stretch",
        )

    with st.expander("View Filtered Category Summary Table"):
        display_cat = cat_df.sort_values("Total_Sales", ascending=False).copy()
        display_cat["Share (%)"] = (display_cat["Total_Sales"] / kpis["total_sales"]) * 100
        st.dataframe(
            display_cat.style.format({
                "Total_Sales": "${:,.2f}",
                "Avg_Sales": "${:,.2f}",
                "Items": "{:,}",
                "Share (%)": "{:.2f}%",
            }),
            width="stretch",
            hide_index=True,
        )
