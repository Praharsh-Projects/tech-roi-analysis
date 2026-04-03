from __future__ import annotations

import re
from pathlib import Path

import pdfplumber


KEYWORDS = [
    "ai",
    "artificial intelligence",
    "machine learning",
    "digital",
    "automation",
    "cloud",
    "data platform",
]


def extract_text_from_pdf(path: str | Path) -> str:
    text_blocks: list[str] = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            extracted = page.extract_text() or ""
            if extracted.strip():
                text_blocks.append(extracted)
    return "\n".join(text_blocks)


def compute_digital_narrative_score(text: str, keywords: list[str] | None = None) -> float:
    selected = keywords or KEYWORDS
    normalized_text = text.lower()
    total_words = max(1, len(re.findall(r"\b\w+\b", normalized_text)))

    mentions = 0
    for keyword in selected:
        mentions += len(re.findall(rf"\b{re.escape(keyword)}\b", normalized_text))

    return float((mentions / total_words) * 1000.0)


def score_report_file(path: str | Path, ticker: str, year: int) -> dict[str, str | int | float]:
    text = extract_text_from_pdf(path)
    return {
        "ticker": ticker,
        "year": year,
        "digital_narrative_score": compute_digital_narrative_score(text),
        "word_count": max(1, len(re.findall(r"\b\w+\b", text))),
        "source_file": str(path),
    }
