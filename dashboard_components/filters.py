"""Sidebar navigation and interactive multi-select filters."""

import pandas as pd
import streamlit as st

PAGES = [
    "Executive Overview",
    "Product Analysis",
    "Outlet Analysis",
    "Business Insights",
]

FILTER_KEYS = [
    "filter_outlet_id",
    "filter_item_type",
    "filter_outlet_type",
    "filter_outlet_size",
    "filter_outlet_location",
    "filter_fat_content",
]


def _reset_filters() -> None:
    """Clear all active filter selections in session state."""
    for key in FILTER_KEYS:
        if key in st.session_state:
            st.session_state[key] = []


def render_sidebar(df: pd.DataFrame) -> tuple[str, pd.DataFrame, int]:
    """Render sidebar navigation + filters and return (selected_page, filtered_df, active_filter_count)."""
    with st.sidebar:
        st.markdown(
            """
            <div style="padding:0.4rem 0 0.6rem 0;">
                <span style="background:#F8CB46;color:#1C2536;font-weight:800;
                             padding:4px 10px;border-radius:6px;font-size:0.85rem;">
                    BLINKIT ANALYTICS
                </span>
                <p style="margin:0.45rem 0 0 0;font-size:0.82rem;color:#6B7280;">
                    Quick-Commerce Retail Intelligence
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        selected_page = st.radio(
            "Navigation",
            options=PAGES,
            index=0,
            key="nav_page",
        )

        st.divider()
        col_head, col_btn = st.columns([2, 1])
        with col_head:
            st.subheader("Interactive Filters")
        with col_btn:
            st.button("Reset", on_click=_reset_filters, width="stretch")

        st.caption("Leave a filter empty to include all values.")

        outlet_ids = sorted(df["Outlet Identifier"].unique().tolist())
        item_types = sorted(df["Item Type"].unique().tolist())
        outlet_types = sorted(df["Outlet Type"].unique().tolist())
        outlet_sizes = ["Small", "Medium", "High"]
        outlet_locations = sorted(df["Outlet Location Type"].unique().tolist())
        fat_contents = sorted(df["Item Fat Content"].unique().tolist())

        sel_outlet_ids = st.multiselect(
            "Outlet",
            options=outlet_ids,
            key="filter_outlet_id",
            placeholder="All Outlets",
        )
        sel_item_types = st.multiselect(
            "Product Category (Item Type)",
            options=item_types,
            key="filter_item_type",
            placeholder="All Categories",
        )
        sel_outlet_types = st.multiselect(
            "Outlet Type",
            options=outlet_types,
            key="filter_outlet_type",
            placeholder="All Outlet Types",
        )
        sel_outlet_sizes = st.multiselect(
            "Outlet Size",
            options=outlet_sizes,
            key="filter_outlet_size",
            placeholder="All Outlet Sizes",
        )
        sel_locations = st.multiselect(
            "Location Tier",
            options=outlet_locations,
            key="filter_outlet_location",
            placeholder="All Location Tiers",
        )
        sel_fat = st.multiselect(
            "Fat Content",
            options=fat_contents,
            key="filter_fat_content",
            placeholder="All Fat Contents",
        )

        df_filtered = apply_filters(
            df,
            outlet_ids=sel_outlet_ids,
            item_types=sel_item_types,
            outlet_types=sel_outlet_types,
            outlet_sizes=sel_outlet_sizes,
            outlet_locations=sel_locations,
            fat_contents=sel_fat,
        )

        active_count = sum(
            bool(x)
            for x in [
                sel_outlet_ids,
                sel_item_types,
                sel_outlet_types,
                sel_outlet_sizes,
                sel_locations,
                sel_fat,
            ]
        )

        st.divider()
        st.caption(
            f"Showing **{len(df_filtered):,}** of **{len(df):,}** records "
            f"({len(df_filtered) / len(df) * 100:.1f}%)"
        )

    return selected_page, df_filtered, active_count


def apply_filters(
    df: pd.DataFrame,
    outlet_ids: list[str] | None = None,
    item_types: list[str] | None = None,
    outlet_types: list[str] | None = None,
    outlet_sizes: list[str] | None = None,
    outlet_locations: list[str] | None = None,
    fat_contents: list[str] | None = None,
) -> pd.DataFrame:
    """Filter cleaned Blinkit DataFrame by selected sidebar dimensions."""
    mask = pd.Series(True, index=df.index)

    if outlet_ids:
        mask &= df["Outlet Identifier"].isin(outlet_ids)
    if item_types:
        mask &= df["Item Type"].isin(item_types)
    if outlet_types:
        mask &= df["Outlet Type"].isin(outlet_types)
    if outlet_sizes:
        mask &= df["Outlet Size"].isin(outlet_sizes)
    if outlet_locations:
        mask &= df["Outlet Location Type"].isin(outlet_locations)
    if fat_contents:
        mask &= df["Item Fat Content"].isin(fat_contents)

    return df.loc[mask].copy()
