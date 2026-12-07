"""Reusable KPI card row component."""

import streamlit as st


def render_kpi_cards(kpis: dict) -> None:
    """Render 4 styled KPI metric cards across the top of dashboard pages."""
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Sales</div>
                <div class="kpi-value">${kpis['total_sales']:,.2f}</div>
                <div class="kpi-sub">Across {kpis['total_outlets']} outlets &bull; {kpis['total_categories']} categories</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="kpi-card accent-yellow">
                <div class="kpi-label">Average Sales</div>
                <div class="kpi-value">${kpis['avg_sales']:,.2f}</div>
                <div class="kpi-sub">Median per listing: ${kpis['median_sales']:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="kpi-card accent-teal">
                <div class="kpi-label">Total Items</div>
                <div class="kpi-value">{kpis['total_items']:,}</div>
                <div class="kpi-sub">{kpis['unique_skus']:,} unique product SKUs</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            f"""
            <div class="kpi-card accent-blue">
                <div class="kpi-label">Average Rating</div>
                <div class="kpi-value">{kpis['avg_rating']:.2f} / 5.00</div>
                <div class="kpi-sub">Customer satisfaction score</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
