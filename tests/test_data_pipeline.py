import pandas as pd

from src.analysis import compute_correlation_matrix, run_forward_regression
from src.feature_engineering import build_analysis_table
from src.nlp_parser import compute_digital_narrative_score


def _sample_financial_data() -> pd.DataFrame:
    return pd.DataFrame(
        [
            {"ticker": "AAA", "year": 2021, "revenue": 100.0, "rd_expense": 10.0, "capex": 8.0, "operating_income": 20.0, "employees": 1000, "industry": "Software", "company": "Alpha"},
            {"ticker": "AAA", "year": 2022, "revenue": 120.0, "rd_expense": 12.0, "capex": 9.0, "operating_income": 27.0, "employees": 1000, "industry": "Software", "company": "Alpha"},
            {"ticker": "AAA", "year": 2023, "revenue": 145.0, "rd_expense": 14.0, "capex": 11.0, "operating_income": 35.0, "employees": 1000, "industry": "Software", "company": "Alpha"},
            {"ticker": "BBB", "year": 2021, "revenue": 200.0, "rd_expense": 8.0, "capex": 12.0, "operating_income": 22.0, "employees": 2000, "industry": "Retail", "company": "Beta"},
            {"ticker": "BBB", "year": 2022, "revenue": 205.0, "rd_expense": 8.5, "capex": 13.0, "operating_income": 25.0, "employees": 2000, "industry": "Retail", "company": "Beta"},
            {"ticker": "BBB", "year": 2023, "revenue": 214.0, "rd_expense": 9.5, "capex": 13.5, "operating_income": 28.0, "employees": 2000, "industry": "Retail", "company": "Beta"},
            {"ticker": "CCC", "year": 2021, "revenue": 150.0, "rd_expense": 20.0, "capex": 15.0, "operating_income": 35.0, "employees": 900, "industry": "Semiconductors", "company": "Gamma"},
            {"ticker": "CCC", "year": 2022, "revenue": 180.0, "rd_expense": 24.0, "capex": 17.0, "operating_income": 43.0, "employees": 900, "industry": "Semiconductors", "company": "Gamma"},
            {"ticker": "CCC", "year": 2023, "revenue": 220.0, "rd_expense": 27.0, "capex": 19.0, "operating_income": 56.0, "employees": 900, "industry": "Semiconductors", "company": "Gamma"},
        ]
    )


def test_build_analysis_table_creates_core_metrics() -> None:
    table = build_analysis_table(_sample_financial_data())

    expected_columns = {
        "tech_intensity",
        "rd_intensity",
        "capex_intensity",
        "operating_margin",
        "revenue_yoy_growth",
        "revenue_cagr",
        "digital_narrative_score",
    }
    assert expected_columns.issubset(set(table.columns))


def test_digital_narrative_score_increases_with_keyword_density() -> None:
    low_text = "company strategy operations"
    high_text = "AI AI cloud digital automation machine learning"
    assert compute_digital_narrative_score(high_text) > compute_digital_narrative_score(low_text)


def test_correlation_and_regression_run_on_engineered_data() -> None:
    table = build_analysis_table(_sample_financial_data())
    table["digital_narrative_score"] = 2.0

    corr = compute_correlation_matrix(table, ["tech_intensity", "operating_margin", "revenue_yoy_growth"])
    assert not corr.empty

    regression = run_forward_regression(table, target_column="revenue_yoy_growth")
    assert "r2" in regression
    assert "coefficients" in regression
