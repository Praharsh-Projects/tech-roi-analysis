from __future__ import annotations

import numpy as np
import pandas as pd


def add_intensity_metrics(financial_df: pd.DataFrame) -> pd.DataFrame:
    df = financial_df.copy()

    df["rd_intensity"] = np.where(df["revenue"] > 0, df["rd_expense"] / df["revenue"], np.nan)
    df["capex_intensity"] = np.where(df["revenue"] > 0, df["capex"] / df["revenue"], np.nan)
    df["tech_intensity"] = df["rd_intensity"] + df["capex_intensity"]
    df["operating_margin"] = np.where(df["revenue"] > 0, df["operating_income"] / df["revenue"], np.nan)
    df["revenue_per_employee"] = np.where(df["employees"] > 0, df["revenue"] / df["employees"], np.nan)

    return df


def add_growth_features(metrics_df: pd.DataFrame) -> pd.DataFrame:
    df = metrics_df.sort_values(["ticker", "year"]).copy()

    df["revenue_yoy_growth"] = df.groupby("ticker")["revenue"].pct_change()
    df["margin_delta"] = df.groupby("ticker")["operating_margin"].diff()

    first_revenue = df.groupby("ticker")["revenue"].transform("first")
    last_revenue = df.groupby("ticker")["revenue"].transform("last")
    periods = df.groupby("ticker")["year"].transform("max") - df.groupby("ticker")["year"].transform("min")
    periods = periods.replace(0, np.nan)

    df["revenue_cagr"] = np.where(
        (first_revenue > 0) & (last_revenue > 0) & periods.notna(),
        (last_revenue / first_revenue) ** (1.0 / periods) - 1.0,
        np.nan,
    )

    return df


def merge_digital_scores(metrics_df: pd.DataFrame, narrative_df: pd.DataFrame | None = None) -> pd.DataFrame:
    df = metrics_df.copy()
    if narrative_df is None or narrative_df.empty:
        if "digital_narrative_score" not in df.columns:
            df["digital_narrative_score"] = np.nan
        return df

    merged = df.merge(
        narrative_df[["ticker", "year", "digital_narrative_score"]],
        on=["ticker", "year"],
        how="left",
    )
    return merged


def build_analysis_table(financial_df: pd.DataFrame, narrative_df: pd.DataFrame | None = None) -> pd.DataFrame:
    with_intensity = add_intensity_metrics(financial_df)
    with_growth = add_growth_features(with_intensity)
    return merge_digital_scores(with_growth, narrative_df)
