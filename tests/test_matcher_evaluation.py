
import sys
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "src"))

from jsi.matcher_evaluation import (
    generate_evaluation_report,
    generate_best_match_summary
)


def test_generate_evaluation_report():
    results = pd.DataFrame({
        "resume_id": [1, 1, 2],
        "job_id": [101, 102, 101],
        "match_score": [80, 60, 90],
        "skill_coverage": [100, 50, 100],
        "text_similarity": [50, 40, 80]
    })

    report = generate_evaluation_report(results)

    assert report.loc[0, "Value"] == 2
    assert report.loc[1, "Value"] == 2
    assert report.loc[2, "Value"] == 3
    assert report.loc[3, "Value"] == 76.67
    assert report.loc[4, "Value"] == 90
    assert report.loc[5, "Value"] == 60


def test_generate_best_match_summary():
    best_matches = pd.DataFrame({
        "resume_id": [1, 2],
        "job_title": ["Data Analyst", "Python Developer"],
        "match_score": [85, 90],
        "extra_column": ["A", "B"]
    })

    summary = generate_best_match_summary(best_matches)

    assert len(summary) == 2
    assert list(summary.columns) == [
        "resume_id",
        "job_title",
        "match_score"
    ]
    assert summary.iloc[0]["match_score"] == 85


def test_empty_evaluation_report():
    results = pd.DataFrame({
        "resume_id": [],
        "job_id": [],
        "match_score": [],
        "skill_coverage": [],
        "text_similarity": []
    })

    report = generate_evaluation_report(results)

    assert len(report) == 8
    assert report.iloc[0]["Value"] == 0
    assert report.iloc[2]["Value"] == 0

def test_main_creates_output_files(tmp_path, monkeypatch):
    import jsi.matcher_evaluation as evaluation

    results = pd.DataFrame({
        "resume_id": [1, 2],
        "job_id": [101, 102],
        "match_score": [80, 90],
        "skill_coverage": [75, 85],
        "text_similarity": [60, 70]
    })

    best_matches = pd.DataFrame({
        "resume_id": [1, 2],
        "job_title": ["Data Analyst", "Python Developer"],
        "match_score": [80, 90]
    })

    results.to_csv(
        tmp_path / "all_matching_results.csv",
        index=False
    )

    best_matches.to_csv(
        tmp_path / "best_job_matches.csv",
        index=False
    )

    monkeypatch.setattr(evaluation, "DATA_DIR", tmp_path)

    evaluation.main()

    assert (tmp_path / "matcher_evaluation_report.csv").exists()
    assert (tmp_path / "best_match_summary.csv").exists()
