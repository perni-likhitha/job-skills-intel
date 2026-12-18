
import pandas as pd


def get_top_skills(df, top_n=20):
    """
    Calculate most demanded skills.
    """
    skill_counts = (
        df["extracted_skills"]
        .explode()
        .dropna()
        .value_counts()
    )

    return skill_counts.head(top_n)


def get_role_wise_skills(df, top_n=10):
    """
    Calculate top skills for each job role.
    """
    records = []

    for _, row in df.iterrows():
        title = row["title"]
        skills = row["extracted_skills"]

        if isinstance(skills, list):
            for skill in skills:
                records.append({
                    "job_title": title,
                    "skill": skill
                })

    result = pd.DataFrame(records)

    if result.empty:
        return result

    return (
        result.groupby(["job_title", "skill"])
        .size()
        .reset_index(name="job_count")
        .sort_values("job_count", ascending=False)
        .head(top_n)
    )


def get_location_wise_jobs(df, top_n=10):
    """
    Calculate number of job postings by location.
    """
    return (
        df["location"]
        .dropna()
        .value_counts()
        .head(top_n)
    )


def get_salary_summary(df):
    """
    Calculate salary statistics after removing
    zero and negative salary values.
    """

    salary_data = pd.to_numeric(
        df["normalized_salary"],
        errors="coerce"
    ).dropna()

    # Remove invalid salary values
    salary_data = salary_data[salary_data > 0]

    if salary_data.empty:
        return {
            "total_salary_records": 0,
            "average_salary": None,
            "median_salary": None,
            "minimum_salary": None,
            "maximum_salary": None
        }

    return {
        "total_salary_records": len(salary_data),
        "average_salary": round(salary_data.mean(), 2),
        "median_salary": round(salary_data.median(), 2),
        "minimum_salary": round(salary_data.min(), 2),
        "maximum_salary": round(salary_data.max(), 2)
    }

