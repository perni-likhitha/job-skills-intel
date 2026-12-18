
import sys
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "src"))

from jsi.analytics import (
    get_top_skills,
    get_role_wise_skills,
    get_location_wise_jobs,
    get_salary_summary
)


def test_top_skills():

    df = pd.DataFrame({
        "extracted_skills": [
            ["Python", "SQL"],
            ["Python", "Excel"],
            ["SQL", "Python"]
        ]
    })

    result = get_top_skills(df, top_n=2)

    assert result["Python"] == 3
    assert result["SQL"] == 2


def test_location_wise_jobs():

    df = pd.DataFrame({
        "location": [
            "New York",
            "Chicago",
            "New York",
            "Dallas"
        ]
    })

    result = get_location_wise_jobs(df, top_n=2)

    assert result["New York"] == 2
    assert result["Chicago"] == 1


def test_salary_summary():

    df = pd.DataFrame({
        "normalized_salary": [
            50000,
            60000,
            70000
        ]
    })

    result = get_salary_summary(df)

    assert result["total_salary_records"] == 3
    assert result["average_salary"] == 60000
    assert result["median_salary"] == 60000


def test_role_wise_skills():

    df = pd.DataFrame({
        "title": [
            "Data Analyst",
            "Data Analyst"
        ],
        "extracted_skills": [
            ["Python", "SQL"],
            ["Python", "Excel"]
        ]
    })

    result = get_role_wise_skills(df, top_n=10)

    python_count = result[
        result["skill"] == "Python"
    ]["job_count"].iloc[0]

    assert python_count == 2
