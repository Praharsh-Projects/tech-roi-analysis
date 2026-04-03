from __future__ import annotations

from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "sample" / "tech_roi_sample.csv"


@st.cache_data
def load_data() -> pd.DataFrame:
    data = pd.read_csv(DATA_PATH)
    if "tech_intensity" not in data.columns:
        data["tech_intensity"] = (data["rd_expense"] + data["capex"]) / data["revenue"]
    if "operating_margin" not in data.columns:
        data["operating_margin"] = data["operating_income"] / data["revenue"]
    if "revenue_yoy_growth" not in data.columns:
        data = data.sort_values(["ticker", "year"])
        data["revenue_yoy_growth"] = data.groupby("ticker")["revenue"].pct_change()
    return data


def main() -> None:
    st.set_page_config(page_title="TechROI Dashboard", layout="wide")
    st.title("TechROI: Technology Investment Impact Analysis")

    df = load_data()

    industries = sorted(df["industry"].dropna().unique().tolist())
    selected_industries = st.sidebar.multiselect("Industry", industries, default=industries)

    year_min = int(df["year"].min())
    year_max = int(df["year"].max())
    year_range = st.sidebar.slider("Year range", year_min, year_max, (year_min, year_max))

    filtered = df[
        (df["industry"].isin(selected_industries))
        & (df["year"] >= year_range[0])
        & (df["year"] <= year_range[1])
    ]

    st.subheader("KPI Snapshot")
    c1, c2, c3 = st.columns(3)
    c1.metric("Avg Tech Intensity", f"{filtered['tech_intensity'].mean():.2%}")
    c2.metric("Avg Revenue YoY Growth", f"{filtered['revenue_yoy_growth'].mean():.2%}")
    c3.metric("Avg Operating Margin", f"{filtered['operating_margin'].mean():.2%}")

    scatter = px.scatter(
        filtered,
        x="tech_intensity",
        y="revenue_yoy_growth",
        color="industry",
        size="revenue",
        hover_data=["company", "ticker", "year"],
        title="Tech Intensity vs Revenue Growth",
    )
    st.plotly_chart(scatter, use_container_width=True)

    line = px.line(
        filtered,
        x="year",
        y="tech_intensity",
        color="ticker",
        title="Tech Intensity Trend by Company",
    )
    st.plotly_chart(line, use_container_width=True)

    st.subheader("Filtered Dataset")
    st.dataframe(filtered.sort_values(["year", "ticker"]).reset_index(drop=True), use_container_width=True)


if __name__ == "__main__":
    main()
