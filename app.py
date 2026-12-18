"""Main entry point for the Blinkit Grocery Sales Dashboard."""

import streamlit as st

from dashboard_components.data_loader import compute_kpis, load_clean_data
from dashboard_components.filters import render_sidebar
from dashboard_components.insights_page import render_insights_page
from dashboard_components.outlet_page import render_outlet_page
from dashboard_components.overview_page import render_overview_page
from dashboard_components.product_page import render_product_page
from dashboard_components.styles import inject_custom_css


def main() -> None:
    """Configure and run the interactive Blinkit Grocery Sales Dashboard."""
    st.set_page_config(
        page_title="Blinkit Grocery Sales Dashboard",
        page_icon="🛒",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    inject_custom_css()

    # Load and clean dataset using the same verified logic as the notebook
    df = load_clean_data()

    # Render sidebar navigation & filters
    selected_page, df_filtered, active_filters = render_sidebar(df)

    # Top dashboard banner
    filter_badge = (
        f" &bull; <strong>{active_filters}</strong> active filter{'s' if active_filters > 1 else ''}"
        if active_filters > 0
        else " &bull; Showing full dataset"
    )
    st.markdown(
        f"""
        <div class="dashboard-banner">
            <div class="brand-pill">Quick-Commerce Analytics</div>
            <h1>Blinkit Grocery Sales Dashboard</h1>
            <p>Interactive retail intelligence across {df_filtered['Outlet Identifier'].nunique()} outlets and {df_filtered['Item Type'].nunique()} categories{filter_badge}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Guard against empty filter selections
    if df_filtered.empty:
        st.warning(
            "No records match your current filter combination. "
            "Please adjust or click **Reset** in the sidebar to view data."
        )
        return

    kpis = compute_kpis(df_filtered)

    if selected_page == "Executive Overview":
        render_overview_page(df_filtered, kpis)
    elif selected_page == "Product Analysis":
        render_product_page(df_filtered, kpis)
    elif selected_page == "Outlet Analysis":
        render_outlet_page(df_filtered, kpis)
    elif selected_page == "Business Insights":
        render_insights_page(df_filtered, kpis)


if __name__ == "__main__":
    main()
