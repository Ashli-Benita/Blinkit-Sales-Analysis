"""Data loading, cleaning, and KPI computation utilities."""

from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "blinkit_sales.csv"


def clean_blinkit_data(df_raw: pd.DataFrame) -> pd.DataFrame:
    """Clean raw Blinkit sales DataFrame using the notebook's verified pipeline."""
    df_clean = df_raw.copy()

    # Strip leading/trailing whitespace from text columns
    for col in df_clean.select_dtypes(exclude="number").columns:
        df_clean[col] = df_clean[col].astype(str).str.strip()

    # Standardize inconsistent fat content labels
    df_clean["Item Fat Content"] = df_clean["Item Fat Content"].replace({
        "LF": "Low Fat",
        "low fat": "Low Fat",
        "reg": "Regular",
    })

    # Ensure proper numeric data types
    df_clean["Outlet Establishment Year"] = df_clean["Outlet Establishment Year"].astype(int)
    for num_col in ["Item Visibility", "Item Weight", "Sales", "Rating"]:
        df_clean[num_col] = pd.to_numeric(df_clean[num_col], errors="coerce").astype(float)

    # Impute missing Item Weight using Item Identifier mean, then Item Type mean
    item_weight_mean = df_clean.groupby("Item Identifier")["Item Weight"].transform("mean")
    df_clean["Item Weight"] = df_clean["Item Weight"].fillna(item_weight_mean)
    type_weight_mean = df_clean.groupby("Item Type")["Item Weight"].transform("mean")
    df_clean["Item Weight"] = df_clean["Item Weight"].fillna(type_weight_mean)

    # Impute zero Item Visibility with non-zero SKU mean, then non-zero Item Type mean
    nonzero_vis_by_item = (
        df_clean[df_clean["Item Visibility"] > 0]
        .groupby("Item Identifier")["Item Visibility"]
        .mean()
    )
    zero_mask = df_clean["Item Visibility"] == 0
    if zero_mask.any():
        mapped_item_vis = df_clean.loc[zero_mask, "Item Identifier"].map(nonzero_vis_by_item)
        df_clean.loc[zero_mask, "Item Visibility"] = pd.to_numeric(mapped_item_vis, errors="coerce").astype(float)

    nonzero_vis_by_type = (
        df_clean[df_clean["Item Visibility"] > 0]
        .groupby("Item Type")["Item Visibility"]
        .mean()
    )
    still_missing_vis = df_clean["Item Visibility"].isnull() | (df_clean["Item Visibility"] == 0)
    if still_missing_vis.any():
        mapped_type_vis = df_clean.loc[still_missing_vis, "Item Type"].map(nonzero_vis_by_type)
        df_clean.loc[still_missing_vis, "Item Visibility"] = pd.to_numeric(mapped_type_vis, errors="coerce").astype(float)

    return df_clean


@st.cache_data(show_spinner="Loading and cleaning Blinkit sales dataset...")
def load_clean_data(csv_path: Path = DATA_PATH) -> pd.DataFrame:
    """Load blinkit_sales.csv from disk and return the cleaned DataFrame."""
    df_raw = pd.read_csv(csv_path)
    return clean_blinkit_data(df_raw)


def compute_kpis(df: pd.DataFrame) -> dict:
    """Compute core dashboard KPIs safely for any filtered DataFrame."""
    if df.empty:
        return {
            "total_sales": 0.0,
            "avg_sales": 0.0,
            "median_sales": 0.0,
            "total_items": 0,
            "unique_skus": 0,
            "total_outlets": 0,
            "total_categories": 0,
            "avg_rating": 0.0,
        }

    sales_arr = df["Sales"].to_numpy(dtype=float)
    rating_arr = df["Rating"].to_numpy(dtype=float)

    return {
        "total_sales": float(np.sum(sales_arr)),
        "avg_sales": float(np.mean(sales_arr)),
        "median_sales": float(np.median(sales_arr)),
        "total_items": int(len(df)),
        "unique_skus": int(df["Item Identifier"].nunique()),
        "total_outlets": int(df["Outlet Identifier"].nunique()),
        "total_categories": int(df["Item Type"].nunique()),
        "avg_rating": float(np.mean(rating_arr)),
    }
