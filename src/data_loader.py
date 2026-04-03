from __future__ import annotations

import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
import yfinance as yf


@dataclass
class LoaderConfig:
    min_delay_seconds: float = 0.2
    max_years: int = 7


def _safe_series_lookup(frame: pd.DataFrame, labels: list[str], year_col: pd.Timestamp) -> float:
    for label in labels:
        if label in frame.index:
            value = frame.loc[label, year_col]
            if pd.notna(value):
                return float(value)
    return np.nan


def fetch_company_financials(ticker: str, config: LoaderConfig | None = None) -> pd.DataFrame:
    """Fetch annual financial statement fields for one company using yfinance."""
    cfg = config or LoaderConfig()
    asset = yf.Ticker(ticker)

    financials = asset.financials
    cashflow = asset.cashflow
    info = asset.info or {}

    if financials.empty:
        raise ValueError(f"No financial statement data returned for {ticker}")

    columns = sorted(financials.columns, reverse=True)[: cfg.max_years]
    rows: list[dict[str, float | int | str]] = []

    for year_col in columns:
        year = int(year_col.year)
        revenue = _safe_series_lookup(financials, ["Total Revenue", "Operating Revenue"], year_col)
        rd_expense = _safe_series_lookup(financials, ["Research Development", "Research And Development"], year_col)
        operating_income = _safe_series_lookup(financials, ["Operating Income"], year_col)

        capex_raw = _safe_series_lookup(cashflow, ["Capital Expenditure", "Capital Expenditures"], year_col)
        capex = abs(capex_raw) if pd.notna(capex_raw) else np.nan

        if pd.isna(revenue):
            continue

        rows.append(
            {
                "ticker": ticker,
                "year": year,
                "revenue": revenue,
                "rd_expense": 0.0 if pd.isna(rd_expense) else rd_expense,
                "capex": 0.0 if pd.isna(capex) else capex,
                "operating_income": 0.0 if pd.isna(operating_income) else operating_income,
                "employees": float(info.get("fullTimeEmployees", np.nan)),
                "industry": str(info.get("industry", "Unknown")),
                "company": str(info.get("shortName", ticker)),
            }
        )

    if not rows:
        raise ValueError(f"No usable annual rows extracted for {ticker}")

    time.sleep(cfg.min_delay_seconds)
    return pd.DataFrame(rows).sort_values(["ticker", "year"]).reset_index(drop=True)


def fetch_universe_data(tickers: list[str], config: LoaderConfig | None = None) -> pd.DataFrame:
    frames: list[pd.DataFrame] = []
    failures: list[str] = []

    for ticker in tickers:
        try:
            frames.append(fetch_company_financials(ticker, config=config))
        except Exception:
            failures.append(ticker)

    if not frames:
        raise RuntimeError(f"No company data fetched successfully. Failed tickers: {failures}")

    data = pd.concat(frames, ignore_index=True)
    if failures:
        data.attrs["failed_tickers"] = failures

    return data


def load_local_csv(path: str | Path) -> pd.DataFrame:
    return pd.read_csv(path)


def save_raw_snapshot(data: pd.DataFrame, path: str | Path) -> None:
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(output_path, index=False)
