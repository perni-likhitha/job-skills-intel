
import streamlit as st
import pandas as pd
import sys
from pathlib import Path

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Job Market Skills Intelligence",
    page_icon="📊",
    layout="wide"
)

# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_DIR / "Data" / "Processed"
DATA_FILE = DATA_DIR / "jobs.parquet"

sys.path.insert(0, str(PROJECT_DIR / "src"))

from jsi.skills import extract_skills
from jsi.matcher import match_resume_to_job

# --------------------------------------------------
# DASHBOARD HEADING
# --------------------------------------------------

st.title("📊 Job Market Skills Intelligence")

st.markdown(
    "### Explore Job Market Trends and In-Demand Skills"
)

# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    return pd.read_parquet(DATA_FILE)


# --------------------------------------------------
# CALCULATE TOP SKILLS
# --------------------------------------------------

@st.cache_data
def calculate_top_skills(descriptions):

    skill_counts = {}

    for description in descriptions:

        if not description:
            continue

        skills = extract_skills(str(description))

        for skill in skills:
            skill_counts[skill] = (
                skill_counts.get(skill, 0) + 1
            )

    return (
        pd.Series(skill_counts, dtype="int64")
        .sort_values(ascending=False)
        .head(20)
    )


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

try:

    df = load_data()

    # INTERACTIVE FILTERS

    st.sidebar.header("🔍 Dashboard Filters")

    locations = sorted(
        df["location"].dropna().unique().tolist()
    )

    selected_location = st.sidebar.selectbox(
        "Select Location",
        ["All Locations"] + locations
    )

    experience_levels = sorted(
        df["formatted_experience_level"]
        .dropna()
        .unique()
        .tolist()
    )

    selected_experience = st.sidebar.selectbox(
        "Select Experience Level",
        ["All Levels"] + experience_levels
    )

    # APPLY FILTERS

    filtered_df = df.copy()

    if selected_location != "All Locations":
        filtered_df = filtered_df[
            filtered_df["location"] == selected_location
        ]

    if selected_experience != "All Levels":
        filtered_df = filtered_df[
            filtered_df["formatted_experience_level"]
            == selected_experience
        ]

    st.success("Job dataset connected successfully!")

    # KPI METRICS

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Job Postings",
            f"{len(filtered_df):,}"
        )

    with col2:
        st.metric(
            "Unique Job Titles",
            f"{filtered_df['title'].nunique():,}"
        )

    with col3:
        st.metric(
            "Companies",
            f"{filtered_df['company_name'].nunique():,}"
        )

    # TOP SKILLS

    st.subheader("🔥 Top 20 In-Demand Skills")

    if "extracted_skills" in filtered_df.columns:

        top_skills = (
            filtered_df["extracted_skills"]
            .explode()
            .dropna()
            .value_counts()
            .head(20)
        )

    else:

        st.info(
            "Calculating skills from the first 10,000 filtered job descriptions."
        )

        descriptions = (
            filtered_df["description"]
            .fillna("")
            .head(10000)
            .tolist()
        )

        top_skills = calculate_top_skills(
            tuple(descriptions)
        )

    if not top_skills.empty:
        st.bar_chart(top_skills)
    else:
        st.warning("No skills found in the dataset.")

    # LOCATION-WISE JOB ANALYSIS

    st.subheader("📍 Top 10 Job Posting Locations")

    top_locations = (
        filtered_df["location"]
        .dropna()
        .value_counts()
        .head(10)
    )

    st.bar_chart(top_locations)

    # EXPERIENCE LEVEL ANALYSIS

    st.subheader("💼 Job Experience Level Distribution")

    experience_data = (
        filtered_df["formatted_experience_level"]
        .fillna("Not Specified")
        .value_counts()
    )

    st.bar_chart(experience_data)

    # SALARY ANALYSIS

    st.subheader("💰 Salary Insights")

    salary_data = pd.to_numeric(
        filtered_df["normalized_salary"],
        errors="coerce"
    )

    salary_data = salary_data[salary_data > 0]

    if not salary_data.empty:

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Average Salary",
                f"${salary_data.mean():,.0f}"
            )

        with col2:
            st.metric(
                "Median Salary",
                f"${salary_data.median():,.0f}"
            )

        with col3:
            st.metric(
                "Salary Records",
                f"{len(salary_data):,}"
            )

        st.subheader("Salary Distribution")

        st.bar_chart(
            salary_data.value_counts().sort_index().head(20)
        )

    else:
        st.warning("No valid salary records found.")

    # WORK TYPE ANALYSIS

    st.subheader("🏢 Job Work Type Distribution")

    work_type_data = (
        filtered_df["formatted_work_type"]
        .fillna("Not Specified")
        .value_counts()
    )

    st.bar_chart(work_type_data)
    
    # RESUME MATCHER

    st.subheader("📄 AI Resume Matcher")

    st.write(
        "Compare your resume with a job description "
        "and find your skill match."
    )

    resume_text = st.text_area(
        "Paste Your Resume",
        height=200,
        placeholder="Paste your resume content here..."
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=200,
        placeholder="Paste the job description here..."
    )

    if st.button("🔍 Analyze Resume"):

        if resume_text.strip() and job_description.strip():

            result = match_resume_to_job(
                resume_text,
                job_description
            )

            st.subheader("📊 Resume Match Results")

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Match Score",
                    f"{result['match_score']}%"
                )

            with col2:
                st.metric(
                    "Skill Coverage",
                    f"{result['skill_coverage']}%"
                )

            with col3:
                st.metric(
                    "Text Similarity",
                    f"{result['text_similarity']}%"
                )

            st.subheader("✅ Matched Skills")

            if result["matched_skills"]:
                st.write(", ".join(result["matched_skills"]))
            else:
                st.write("No matching skills found.")

            st.subheader("❌ Missing Skills")

            if result["missing_skills"]:
                st.write(", ".join(result["missing_skills"]))
            else:
                st.write("No missing skills!")

        else:
            st.warning(
                "Please enter both resume and job description."
            )


    # DATASET PREVIEW

    st.subheader("📋 Job Postings Dataset")

    st.dataframe(
        filtered_df[
            ["title", "company_name", "location"]
        ].head(20),
        width="stretch"
    )

except Exception as e:

    st.error(f"Unable to load dashboard: {e}")
