# TechROI: Technology Investment Impact Analysis

> Data-driven analysis of how technology investment patterns correlate with measurable business outcomes.

## The question

Do companies that invest more in technology actually perform better?

This project is a portfolio prototype for technology strategy diagnostics: it defines investment metrics, builds a public-data panel, tests relationships to performance outcomes, and translates outputs into strategic implications.

## What I did

- Built a reusable Python pipeline for financial + narrative proxy features.
- Engineered core metrics:
  - `tech_intensity = (R&D + capex) / revenue`
  - `digital_narrative_score = keyword mentions per 1,000 words`
  - `performance metrics = revenue growth, operating margin, revenue per employee`
- Ran:
  - Correlation analysis
  - Company clustering (K-Means)
  - Linear regression on forward-like performance proxy
- Delivered:
  - Jupyter notebook workflow (`notebooks/01-05`)
  - Streamlit dashboard (`dashboard/app.py`)
  - Structured findings report (`outputs/findings_report.md`)

## Architecture

```mermaid
flowchart LR
  A["Data Collection"] --> B["Feature Engineering"]
  B --> C["Analysis Layer"]
  C --> D["Notebook Findings"]
  C --> E["Streamlit Dashboard"]
  C --> F["Figures + Report"]
```

### Data collection layer

- `yfinance` financial statement pulls (revenue, R&D, capex, operating income, employees)
- PDF text ingestion hooks for annual report parsing (`src/nlp_parser.py`)

### Feature engineering layer

- Intensity metrics: `rd_intensity`, `capex_intensity`, `tech_intensity`
- Performance metrics: `operating_margin`, `revenue_yoy_growth`, `revenue_cagr`, `revenue_per_employee`
- Narrative proxy: `digital_narrative_score`

### Analysis layer

- Correlation matrix for investment-performance relationships
- K-Means clustering for "leaders vs laggards" archetyping
- Regression for directional predictive signal checks

## Repository structure

```text
tech-roi-analysis/
├── README.md
├── requirements.txt
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_feature_engineering.ipynb
│   ├── 03_correlation_analysis.ipynb
│   ├── 04_company_clustering.ipynb
│   └── 05_findings_and_implications.ipynb
├── src/
│   ├── data_loader.py
│   ├── feature_engineering.py
│   ├── nlp_parser.py
│   ├── analysis.py
│   └── generate_outputs.py
├── dashboard/
│   └── app.py
├── outputs/
│   ├── figures/
│   │   ├── tech_intensity_vs_revenue_growth.png
│   │   ├── industry_performance_heatmap.png
│   │   └── company_clusters.png
│   └── findings_report.md
├── data/
│   ├── raw/         (gitignored)
│   └── sample/
│       └── tech_roi_sample.csv
└── tests/
    └── test_data_pipeline.py
```

## Methodology

1. Assemble multi-year panel data by ticker.
2. Normalize investment metrics as percentages of revenue.
3. Compute outcome metrics (growth, margin, productivity).
4. Evaluate directional relationships and segment archetypes.
5. Translate analytics into strategic implications and caveats.

## Key findings (sample from included dataset)

1. Higher technology intensity generally tracks with stronger revenue growth in software and semiconductor observations.
2. Retail observations show lower marginal growth response to technology intensity, highlighting sector-specific economics.
3. Narrative intensity tends to rise in periods of accelerated capability scaling.
4. Margin effects are nonlinear: near-term margin compression can coexist with medium-term growth acceleration.
5. Cross-company benchmarking works best when normalized by industry and scale.

See full narrative: `outputs/findings_report.md`.

## Data sources

- Yahoo Finance (`yfinance`) for market-available financial statement data
- Annual reports / SEC filings (for narrative proxy extraction hooks)
- Included sample dataset: `data/sample/tech_roi_sample.csv`

## How to run

### Local setup

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Run tests

```bash
PYTHONPATH=. pytest -q
```

### Generate output figures

```bash
PYTHONPATH=. python -m src.generate_outputs
```

### Launch dashboard

```bash
streamlit run dashboard/app.py
```

## Dashboard

- Local URL after launch: `http://localhost:8501`
- Suggested deployment target: Streamlit Cloud (public demo link)

## Reproducibility

- Notebooks are ordered for reproducible execution from collection to findings.
- The sample dataset provides deterministic baseline outputs without live API dependency.

## Limitations

- Correlation is not causation.
- Public narrative text is an imperfect maturity proxy.
- Industry structure and cycle effects can dominate technology spend signals.
- Smaller samples increase instability in clustering/regression coefficients.

## What to improve next

- Expand to 50+ companies across 3-4 industries.
- Add SEC EDGAR parsing at scale and richer NLP embeddings.
- Introduce two-year-forward outperformance target and out-of-sample evaluation.
- Add confidence intervals and robustness checks (winsorization, fixed effects).

## Interview framing

This project demonstrates a consulting-style workflow:

- define decision-relevant metrics,
- build data pipeline,
- produce quantitative evidence,
- communicate implications and caveats transparently.

## License

MIT (recommended for portfolio use; adjust as needed).
