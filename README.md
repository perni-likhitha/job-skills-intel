# Job Market Skills Intelligence

A Python-based data analytics project that explores job market trends, identifies in-demand skills, analyzes salary and location patterns, and evaluates resume-to-job description matching.

## Project Overview

Job Market Skills Intelligence transforms job posting data into useful insights about employment trends and skill demand. It combines data cleaning, skill extraction, exploratory analytics, resume matching, and an interactive Streamlit dashboard.

## Key Features

- **Data Cleaning:** Preprocessing, handling missing values, and removing duplicate job postings.
- **Skill Extraction:** Automated skill identification using a predefined skills taxonomy.
- **Skill Analysis:** Identification of the most frequently requested skills.
- **Job Market Analytics:** Role-wise, location-wise, and experience-level analysis.
- **Salary Insights:** Exploration of salary distributions and compensation trends.
- **Resume Matcher:** Compares resume skills and text against job descriptions.
- **Interactive Dashboard:** Presents key insights through a Streamlit application.
- **Automated Testing:** Unit tests with Pytest and code coverage reporting.

## Dashboard Screenshots

### Resume Matcher
![Resume Matcher](screenshots/resume-matcher.png)

### Skills and Job Market Analytics
![Skills Analytics 1](screenshots/skill-analytics-1.png)

![Skills Analytics 2](screenshots/skill-analytics-2.png)

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas |
| Machine Learning / NLP | Scikit-learn, TF-IDF |
| Dashboard | Streamlit, Plotly |
| Testing | Pytest, Pytest-cov |
| Data Storage | CSV, Parquet |

## Project Structure

```text
job-skills-intel/
├── app/
│   └── streamlit_app.py
├── Notebooks/
│   └── 01_profile.ipynb
├── src/
│   └── jsi/
│       ├── __init__.py
│       ├── analytics.py
│       ├── clean.py
│       ├── matcher.py
│       ├── matcher_evaluation.py
│       └── skills.py
├── tests/
│   ├── test_analytics.py
│   ├── test_clean.py
│   ├── test_matcher.py
│   └── test_matcher_evaluation.py
├── .gitignore
├── pyproject.toml
├── requirements.txt
├── README.md
└── TESTING_REPORT.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/perni-likhitha/job-skills-intel.git
cd job-skills-intel
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Prepare the dataset

The raw and processed datasets are not included in this GitHub repository.

Place the required source dataset in the `Data/Raw/` directory before running the application. Ensure that you have permission to use the dataset.

### 5. Launch the dashboard

```bash
python -m streamlit run app/streamlit_app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

### 6. Run automated tests

```bash
python -m pytest tests/ -v
```

### 7. Generate code coverage report

```bash
python -m pytest tests/ --cov=jsi --cov-report=term-missing
```

## Resume Matching Approach

The resume matcher combines two measures:

- Skill Coverage: 70% weight
- TF-IDF Text Similarity: 30% weight

The final score is a weighted matching score, not a validated prediction of hiring success.

## Testing Results

| Metric | Result |
|---|---:|
| Automated Test Cases | 16 |
| Tests Passed | 16 |
| Tests Failed | 0 |
| Code Coverage | 93% |
| Testing Framework | Pytest |

See [TESTING_REPORT.md](TESTING_REPORT.md) for more details.

## Project Limitations and Future Improvements

- Validate skill extraction precision and recall using a manually labelled dataset.
- Evaluate resume matching against human or mentor assessments.
- Improve salary normalization and data quality checks.
- Enhance dashboard visualizations and usability.
- Develop a reproducible end-to-end data processing pipeline.

## Project Status

Core data cleaning, skill extraction, analytics, resume matching, Streamlit dashboard development, and automated testing have been implemented.

Further validation of skill extraction and resume matching is required.

---

**Repository:** https://github.com/perni-likhitha/job-skills-intel
