"""Consistent Blinkit color palette, CSS styling, and Plotly layout helpers."""

import streamlit as st

BLINKIT_YELLOW = "#F8CB46"
BLINKIT_GREEN = "#0C831F"
BLINKIT_DARK = "#1C2536"
BLINKIT_TEAL = "#2A9D8F"
BLINKIT_CORAL = "#E76F51"
BLINKIT_BLUE = "#3B82F6"

PALETTE_PRIMARY = [
    "#0C831F",
    "#2A9D8F",
    "#1D3557",
    "#F59E0B",
    "#E76F51",
    "#457B9D",
    "#6366F1",
    "#10B981",
]


def inject_custom_css() -> None:
    """Apply clean, modern styling to Streamlit layout, sidebar, and KPI cards."""
    st.markdown(
        """
        <style>
        .main .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2.2rem;
            max-width: 1380px;
        }
        .dashboard-banner {
            background: linear-gradient(120deg, #1C2536 0%, #0C831F 100%);
            padding: 1.25rem 1.6rem;
            border-radius: 14px;
            color: #FFFFFF;
            margin-bottom: 1.25rem;
            box-shadow: 0 4px 14px rgba(12, 131, 31, 0.14);
        }
        .dashboard-banner h1 {
            margin: 0;
            font-size: 1.85rem;
            font-weight: 700;
            color: #FFFFFF;
            letter-spacing: -0.01em;
        }
        .dashboard-banner p {
            margin: 0.35rem 0 0 0;
            font-size: 0.95rem;
            color: #E5E7EB;
        }
        .brand-pill {
            display: inline-block;
            background-color: #F8CB46;
            color: #1C2536;
            font-weight: 700;
            font-size: 0.75rem;
            padding: 0.18rem 0.6rem;
            border-radius: 999px;
            margin-bottom: 0.45rem;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        .kpi-card {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-top: 4px solid #0C831F;
            border-radius: 12px;
            padding: 1rem 1.15rem;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
            height: 100%;
        }
        .kpi-card.accent-yellow {
            border-top-color: #F8CB46;
        }
        .kpi-card.accent-blue {
            border-top-color: #3B82F6;
        }
        .kpi-card.accent-teal {
            border-top-color: #2A9D8F;
        }
        .kpi-label {
            font-size: 0.82rem;
            font-weight: 600;
            color: #6B7280;
            text-transform: uppercase;
            letter-spacing: 0.03em;
            margin-bottom: 0.35rem;
        }
        .kpi-value {
            font-size: clamp(1.15rem, 1.5vw, 1.45rem);
            font-weight: 700;
            color: #111827;
            line-height: 1.25;
            white-space: nowrap;
        }
        .kpi-sub {
            font-size: 0.8rem;
            color: #4B5563;
            margin-top: 0.35rem;
        }
        .insight-card {
            background: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-left: 5px solid #0C831F;
            border-radius: 10px;
            padding: 1rem 1.2rem;
            margin-bottom: 0.85rem;
            box-shadow: 0 1px 5px rgba(15, 23, 42, 0.04);
        }
        .insight-title {
            font-size: 1.02rem;
            font-weight: 700;
            color: #1C2536;
            margin-bottom: 0.45rem;
        }
        .insight-body p {
            margin: 0.25rem 0;
            font-size: 0.92rem;
            color: #374151;
            line-height: 1.48;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_plotly(fig, title: str, height: int = 420):
    """Apply uniform typography, margins, and clean grid lines to Plotly charts."""
    fig.update_layout(
        title={"text": title, "font": {"size": 16, "color": "#1C2536"}},
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="#FFFFFF",
        font={"family": "Inter, Segoe UI, sans-serif", "color": "#374151"},
        margin={"l": 20, "r": 20, "t": 52, "b": 24},
        hoverlabel={"bgcolor": "#1C2536", "font_color": "#FFFFFF"},
    )
    fig.update_xaxes(showgrid=True, gridcolor="#F3F4F6", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor="#F3F4F6", zeroline=False)
    return fig
