
import sys
from pathlib import Path

import pytest

PROJECT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_DIR / "src"))

from jsi.matcher import match_resume_to_job


def test_perfect_match():

    resume = """
    Python SQL Excel Power BI Tableau AWS Machine Learning
    """

    job_description = """
    Python SQL Excel Power BI Tableau AWS Machine Learning
    """

    result = match_resume_to_job(
        resume,
        job_description
    )

    assert result["match_score"] == 100.0
    assert result["skill_coverage"] == 100.0


def test_missing_skill():

    resume = """
    Python SQL Excel Power BI Tableau
    """

    job_description = """
    Python SQL Excel Power BI Tableau AWS
    """

    result = match_resume_to_job(
        resume,
        job_description
    )

    assert "AWS" in result["missing_skills"]
    assert result["skill_coverage"] < 100.0


def test_empty_resume():

    resume = ""

    job_description = "Python SQL Excel"

    result = match_resume_to_job(
        resume,
        job_description
    )

    assert result["match_score"] == 0.0


def test_no_skill_overlap():

    resume = "Cooking Gardening Photography"

    job_description = "Python SQL Excel"

    result = match_resume_to_job(
        resume,
        job_description
    )

    assert result["skill_coverage"] == 0.0
