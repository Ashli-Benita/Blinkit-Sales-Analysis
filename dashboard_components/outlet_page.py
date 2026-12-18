"""Outlet Analysis page: Size, Location Tier, Establishment Trends, and Outlet Type comparison."""

import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import streamlit as st

from dashboard_components.kpi_cards import render_kpi_cards
from dashboard_components.styles import BLINKIT_GREEN, PALETTE_PRIMARY, style_plotly


def render_outlet_page(df: pd.DataFrame, kpis: dict) -> None:
    """Render the Outlet Analysis dashboard page."""
    render_kpi_cards(kpis)
    st.markdown("<div style='height:0.8rem'></div>", unsafe_allow_html=True)

    # Row 0: Outlet-wise Sales Performance
    outlet_wise_df = (
        df.groupby(["Outlet Identifier", "Outlet Type", "Outlet Location Type"], as_index=False)
        .agg(
            Total_Sales=("Sales", "sum"),
            Avg_Sales=("Sales", "mean"),
            Items=("Sales", "count"),
            Avg_Rating=("Rating", "mean"),
        )
        .sort_values("Total_Sales", ascending=True)
    )
    fig_outlet_wise = px.bar(
        outlet_wise_df,
        x="Total_Sales",
        y="Outlet Identifier",
        color="Outlet Type",
        orientation="h",
        color_discrete_sequence=PALETTE_PRIMARY,
        custom_data=["Outlet Type", "Outlet Location Type", "Avg_Sales", "Items", "Avg_Rating"],
    )
    fig_outlet_wise.update_traces(
        hovertemplate=(
            "<b>%{y}</b> (%{customdata[0]}, %{customdata[1]})<br>"
            "Total Sales: $%{x:,.2f}<br>"
            "Avg Sales: $%{customdata[2]:,.2f}<br>"
            "Items: %{customdata[3]:,}<br>"
            "Rating: %{customdata[4]:.2f}<extra></extra>"
        )
    )
    fig_outlet_wise.update_xaxes(title="Total Sales ($)", tickprefix="$")
    fig_outlet_wise.update_yaxes(title="Outlet Identifier", categoryorder="total ascending")
    fig_outlet_wise.update_layout(legend={"orientation": "h", "y": -0.18, "x": 0.5, "xanchor": "center", "title": ""})
    st.plotly_chart(
        style_plotly(fig_outlet_wise, "Outlet-Wise Total Sales Performance", height=400),
        width="stretch",
    )

    # Row 1: Outlet Size Performance & Outlet Location Tier Analysis
    col1, col2 = st.columns(2)

    with col1:
        size_order = [s for s in ["Medium", "Small", "High"] if s in df["Outlet Size"].unique()]
        size_df = (
            df.groupby("Outlet Size", as_index=False)
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
            )
        )
        size_df["Outlet Size"] = pd.Categorical(size_df["Outlet Size"], categories=size_order, ordered=True)
        size_df = size_df.sort_values("Outlet Size")

        fig_size = px.pie(
            size_df,
            names="Outlet Size",
            values="Total_Sales",
            hole=0.45,
            color="Outlet Size",
            color_discrete_map={"Medium": "#1D3557", "Small": "#2A9D8F", "High": "#E9C46A"},
            custom_data=["Avg_Sales", "Items"],
        )
        fig_size.update_traces(
            textposition="inside",
            textinfo="percent+label",
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Total Sales: $%{value:,.2f}<br>"
                "Share: %{percent}<br>"
                "Avg Sales: $%{customdata[0]:,.2f}<br>"
                "Items: %{customdata[1]:,}<extra></extra>"
            ),
        )
        st.plotly_chart(
            style_plotly(fig_size, "Outlet Size Sales Share", height=400),
            width="stretch",
        )

    with col2:
        tier_order = sorted(df["Outlet Location Type"].unique().tolist())
        tier_df = (
            df.groupby(["Outlet Location Type", "Outlet Type"], as_index=False)
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
            )
        )
        fig_tier = px.bar(
            tier_df,
            x="Outlet Location Type",
            y="Total_Sales",
            color="Outlet Type",
            category_orders={"Outlet Location Type": tier_order},
            barmode="group",
            color_discrete_sequence=PALETTE_PRIMARY,
            custom_data=["Avg_Sales", "Items"],
        )
        fig_tier.update_traces(
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Total Sales: $%{y:,.2f}<br>"
                "Avg Sales: $%{customdata[0]:,.2f}<br>"
                "Items: %{customdata[1]:,}<extra></extra>"
            )
        )
        fig_tier.update_xaxes(title="Location Tier")
        fig_tier.update_yaxes(title="Total Sales ($)", tickprefix="$")
        fig_tier.update_layout(legend={"orientation": "h", "y": -0.18, "x": 0.5, "xanchor": "center", "title": ""})
        st.plotly_chart(
            style_plotly(fig_tier, "Location Tier Sales by Outlet Type", height=400),
            width="stretch",
        )

    # Row 2: Outlet Establishment Trends
    est_df = (
        df.groupby("Outlet Establishment Year", as_index=False)
        .agg(
            Outlets=("Outlet Identifier", "nunique"),
            Total_Sales=("Sales", "sum"),
            Avg_Sales=("Sales", "mean"),
            Items=("Sales", "count"),
        )
        .sort_values("Outlet Establishment Year")
    )
    est_df["Year_Str"] = est_df["Outlet Establishment Year"].astype(str)

    fig_est = make_subplots(specs=[[{"secondary_y": True}]])
    fig_est.add_trace(
        go.Bar(
            x=est_df["Year_Str"],
            y=est_df["Total_Sales"],
            name="Total Sales ($)",
            marker_color="#457B9D",
            opacity=0.85,
            customdata=est_df[["Outlets", "Items"]].values,
            hovertemplate=(
                "<b>Year %{x}</b><br>"
                "Total Sales: $%{y:,.2f}<br>"
                "Outlets: %{customdata[0]}<br>"
                "Items: %{customdata[1]:,}<extra></extra>"
            ),
        ),
        secondary_y=False,
    )
    fig_est.add_trace(
        go.Scatter(
            x=est_df["Year_Str"],
            y=est_df["Avg_Sales"],
            name="Avg Sales per Listing ($)",
            mode="lines+markers",
            line={"color": "#E63946", "width": 3},
            marker={"size": 8},
            hovertemplate="<b>Year %{x}</b><br>Avg Sales: $%{y:,.2f}<extra></extra>",
        ),
        secondary_y=True,
    )
    fig_est.update_xaxes(title_text="Outlet Establishment Year")
    fig_est.update_yaxes(title_text="Total Sales ($)", tickprefix="$", secondary_y=False)
    fig_est.update_yaxes(title_text="Average Sales ($)", tickprefix="$", secondary_y=True)
    fig_est.update_layout(legend={"orientation": "h", "y": 1.12, "x": 0.5, "xanchor": "center"})
    st.plotly_chart(
        style_plotly(fig_est, "Outlet Establishment Year Trends (Total & Average Sales)", height=410),
        width="stretch",
    )

    # Row 3: Outlet Type Comparison & Seaborn Heatmap (Size x Location Tier)
    col_ot, col_hm = st.columns([1.15, 1])

    with col_ot:
        otype_df = (
            df.groupby("Outlet Type", as_index=False)
            .agg(
                Outlets=("Outlet Identifier", "nunique"),
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
                Avg_Rating=("Rating", "mean"),
            )
            .sort_values("Total_Sales", ascending=False)
        )
        fig_otype = px.bar(
            otype_df,
            x="Outlet Type",
            y="Total_Sales",
            color="Outlet Type",
            color_discrete_sequence=PALETTE_PRIMARY,
            text_auto="$.3s",
            custom_data=["Outlets", "Avg_Sales", "Items", "Avg_Rating"],
        )
        fig_otype.update_traces(
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Total Sales: $%{y:,.2f}<br>"
                "Outlets: %{customdata[0]}<br>"
                "Avg Sales: $%{customdata[1]:,.2f}<br>"
                "Items: %{customdata[2]:,}<br>"
                "Avg Rating: %{customdata[3]:.2f}<extra></extra>"
            )
        )
        fig_otype.update_layout(showlegend=False)
        fig_otype.update_xaxes(title="")
        fig_otype.update_yaxes(title="Total Sales ($)", tickprefix="$")
        st.plotly_chart(
            style_plotly(fig_otype, "Outlet Type Comparison", height=390),
            width="stretch",
        )

    with col_hm:
        st.markdown("**Sales Heatmap: Outlet Size vs. Location Tier**")
        pivot_hm = df.pivot_table(
            values="Sales",
            index="Outlet Size",
            columns="Outlet Location Type",
            aggfunc="sum",
            fill_value=0,
        )
        fig_mpl, ax = plt.subplots(figsize=(6.2, 4.1))
        sns.heatmap(
            pivot_hm / 1000.0,
            annot=True,
            fmt=",.1f",
            cmap="YlGn",
            linewidths=0.6,
            cbar_kws={"label": "Total Sales ($K)"},
            ax=ax,
        )
        ax.set_title("Total Sales ($K) by Size & Location Tier", fontsize=11.5, fontweight="bold")
        ax.set_xlabel("Location Tier")
        ax.set_ylabel("Outlet Size")
        plt.tight_layout()
        st.pyplot(fig_mpl, width="stretch")
        plt.close(fig_mpl)

    with st.expander("View Individual Outlet Performance Table"):
        ind_outlets = (
            df.groupby(
                ["Outlet Identifier", "Outlet Type", "Outlet Location Type", "Outlet Establishment Year"],
                as_index=False,
            )
            .agg(
                Total_Sales=("Sales", "sum"),
                Avg_Sales=("Sales", "mean"),
                Items=("Sales", "count"),
                Avg_Rating=("Rating", "mean"),
            )
            .sort_values("Total_Sales", ascending=False)
        )
        ind_outlets["Share (%)"] = (ind_outlets["Total_Sales"] / kpis["total_sales"]) * 100
        st.dataframe(
            ind_outlets.style.format({
                "Total_Sales": "${:,.2f}",
                "Avg_Sales": "${:,.2f}",
                "Items": "{:,}",
                "Avg_Rating": "{:.2f}",
                "Share (%)": "{:.2f}%",
            }),
            width="stretch",
            hide_index=True,
        )
