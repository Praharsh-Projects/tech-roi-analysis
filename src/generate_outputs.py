from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.analysis import (
    cluster_companies,
    compute_correlation_matrix,
    save_cluster_plot,
    save_heatmap,
    save_scatter_plot,
)
from src.feature_engineering import build_analysis_table


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    sample_path = root / "data" / "sample" / "tech_roi_sample.csv"

    raw = pd.read_csv(sample_path)
    engineered = build_analysis_table(raw)

    figures_dir = root / "outputs" / "figures"
    figures_dir.mkdir(parents=True, exist_ok=True)

    save_scatter_plot(engineered, figures_dir / "tech_intensity_vs_revenue_growth.png")

    corr_columns = ["tech_intensity", "operating_margin", "revenue_yoy_growth", "revenue_per_employee"]
    corr = compute_correlation_matrix(engineered, corr_columns)
    save_heatmap(corr, figures_dir / "industry_performance_heatmap.png")

    clustered = cluster_companies(engineered.fillna(0), n_clusters=3)
    save_cluster_plot(clustered, figures_dir / "company_clusters.png")

    print("Generated figure outputs in", figures_dir)


if __name__ == "__main__":
    main()
