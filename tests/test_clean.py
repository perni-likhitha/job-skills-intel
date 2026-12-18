
import sys
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "src"))

from jsi.clean import clean_postings


def test_remove_duplicate_job_ids():
    df = pd.DataFrame({
        "job_id": [101, 102, 101],
        "title": ["Analyst", "Developer", "Analyst"],
        "description": ["Python", "Java", "Python"]
    })

    result = clean_postings(df)

    assert len(result) == 2
    assert result["job_id"].is_unique


def test_remove_missing_required_fields():
    df = pd.DataFrame({
        "job_id": [101, 102, 103],
        "title": ["Analyst", None, "Developer"],
        "description": ["Python", "Java", None]
    })

    result = clean_postings(df)

    assert len(result) == 1
    assert result.iloc[0]["job_id"] == 101


def test_strip_whitespace():
    df = pd.DataFrame({
        "job_id": [101],
        "title": ["  Data Analyst  "],
        "description": ["  Python SQL  "]
    })

    result = clean_postings(df)

    assert result.iloc[0]["title"] == "Data Analyst"
    assert result.iloc[0]["description"] == "Python SQL"


def test_empty_dataframe():
    df = pd.DataFrame({
        "job_id": [],
        "title": [],
        "description": []
    })

    result = clean_postings(df)

    assert len(result) == 0
