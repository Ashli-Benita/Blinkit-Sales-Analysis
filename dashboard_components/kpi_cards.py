"""Reusable 5-card KPI row component."""

import streamlit as st


def render_kpi_cards(kpis: dict) -> None:
    """Render 5 styled KPI metric cards across the top of dashboard pages."""
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Sales</div>
                <div class="kpi-value">${kpis['total_sales']:,.2f}</div>
                <div class="kpi-sub">{kpis['total_categories']} categories active</div>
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
                <div class="kpi-sub">Median: ${kpis['median_sales']:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="kpi-card accent-teal">
                <div class="kpi-label">Total Products</div>
                <div class="kpi-value">{kpis['total_items']:,}</div>
                <div class="kpi-sub">{kpis['unique_skus']:,} unique SKUs</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Outlets</div>
                <div class="kpi-value">{kpis['total_outlets']}</div>
                <div class="kpi-sub">Active store locations</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col5:
        st.markdown(
            f"""
            <div class="kpi-card accent-blue">
                <div class="kpi-label">Average Rating</div>
                <div class="kpi-value">{kpis['avg_rating']:.2f} / 5.00</div>
                <div class="kpi-sub">Customer satisfaction</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
