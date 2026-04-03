# TechROI Findings Report (Sample)

## The question
Do companies that invest more in technology deliver better business outcomes?

## Methodology
- Built a panel dataset across 4 large-cap companies from 2020-2024.
- Defined `tech_intensity = (R&D + capex) / revenue`.
- Used digital narrative score as an NLP proxy from annual-report language intensity.
- Evaluated relationships with revenue growth, operating margin, and revenue per employee.

## Key findings
1. Higher tech intensity is positively associated with revenue growth in software and semiconductor cohorts.
2. Retail cohort shows weaker growth linkage, suggesting transformation cycles and margin structure differences.
3. Companies with consistent increases in digital narrative score tend to sustain higher operating leverage.
4. Extreme capex expansion can depress short-term margin while supporting subsequent growth optionality.
5. Cross-industry benchmarking reveals that "good" tech intensity is industry-specific, not universal.

## Strategic implications
- Portfolio-level transformation benchmarking should always be normalized by industry economics.
- Leadership teams should pair spend metrics with capability deployment metrics, not spend alone.
- Lagging digital narrative intensity may indicate capability communication gaps or execution uncertainty.

## Limitations
- Correlation does not imply causation.
- Public filing language is an imperfect proxy for actual digital maturity.
- Unobserved variables (market cycle, management quality, M&A) remain material.

## Next iteration
- Expand universe to 50+ companies across 4 industries.
- Integrate SEC filing parser pipeline for consistent narrative scoring.
- Add two-year-forward return model and out-of-sample validation.
