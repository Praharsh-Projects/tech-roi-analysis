from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.preprocessing import StandardScaler


DEFAULT_FEATURE_COLUMNS = [
    "tech_intensity",
    "digital_narrative_score",
    "operating_margin",
    "revenue_yoy_growth",
    "revenue_per_employee",
]


def compute_correlation_matrix(data: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    subset = data[columns].dropna(how="any")
    if subset.empty:
        return pd.DataFrame(columns=columns, index=columns)
    return subset.corr(numeric_only=True)


def cluster_companies(
    data: pd.DataFrame,
    *,
    feature_columns: list[str] | None = None,
    n_clusters: int = 4,
) -> pd.DataFrame:
    features = feature_columns or DEFAULT_FEATURE_COLUMNS
    base = data.dropna(subset=features).copy()
    if base.empty:
        raise ValueError("No rows available for clustering after dropping NaNs.")

    scaler = StandardScaler()
    scaled = scaler.fit_transform(base[features])

    model = KMeans(n_clusters=n_clusters, random_state=42, n_init="auto")
    base["cluster"] = model.fit_predict(scaled)
    return base


def run_forward_regression(
    data: pd.DataFrame,
    *,
    feature_columns: list[str] | None = None,
    target_column: str = "revenue_yoy_growth",
) -> dict[str, float | dict[str, float]]:
    features = feature_columns or ["tech_intensity", "digital_narrative_score", "operating_margin"]

    clean = data.dropna(subset=features + [target_column]).copy()
    if len(clean) < 6:
        raise ValueError("Insufficient rows for regression (need at least 6 complete rows).")

    x = clean[features].values
    y = clean[target_column].values

    model = LinearRegression()
    model.fit(x, y)
    predictions = model.predict(x)

    coefficients = {name: float(value) for name, value in zip(features, model.coef_, strict=True)}
    return {
        "r2": float(r2_score(y, predictions)),
        "intercept": float(model.intercept_),
        "coefficients": coefficients,
    }


def save_scatter_plot(data: pd.DataFrame, output_path: str | Path) -> None:
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=data,
        x="tech_intensity",
        y="revenue_yoy_growth",
        hue="industry",
        alpha=0.8,
    )
    plt.title("Tech Intensity vs Revenue Growth")
    plt.xlabel("Tech Intensity (R&D + Capex) / Revenue")
    plt.ylabel("Revenue YoY Growth")
    plt.tight_layout()

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=150)
    plt.close()


def save_heatmap(correlation_matrix: pd.DataFrame, output_path: str | Path) -> None:
    plt.figure(figsize=(9, 6))
    sns.heatmap(correlation_matrix, annot=True, cmap="Blues", fmt=".2f", square=True)
    plt.title("Correlation Matrix: Tech Investment and Performance")
    plt.tight_layout()

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=150)
    plt.close()


def save_cluster_plot(clustered_df: pd.DataFrame, output_path: str | Path) -> None:
    plt.figure(figsize=(8, 5))
    sns.scatterplot(
        data=clustered_df,
        x="tech_intensity",
        y="operating_margin",
        hue="cluster",
        style="industry",
        palette="Set2",
    )
    plt.title("Company Clusters: Tech Intensity vs Operating Margin")
    plt.tight_layout()

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(destination, dpi=150)
    plt.close()
