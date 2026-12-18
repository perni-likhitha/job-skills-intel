# Job Market Skills Intelligence

## Project Overview
Job Market Skills Intelligence is a Python-based data analytics project that analyzes job postings, identifies in-demand skills, explores salary and location trends, and matches resumes with job descriptions.

## Key Features
- Job postings data cleaning and preprocessing.
- Automated skill extraction using a predefined skills taxonomy.
- Analysis of top in-demand skills.
- Role-wise and location-wise job analysis.
- Salary insights and experience-level distribution.
- Resume-to-job description matching.
- Interactive Streamlit dashboard.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- Streamlit
- Plotly
- Pytest
- Pytest-cov

## Project Structure
```text
job-skills-intel/
├── app/
│   └── streamlit_app.py
├── Data/
│   ├── Raw/
│   └── Processed/
├── Notebooks/
├── src/
│   └── jsi/
├── tests/
├── README.md
└── TESTING_REPORT.md
```

## How to Run the Project

### 1. Install dependencies
```bash
pip install pandas scikit-learn streamlit plotly pytest pytest-cov
```

### 2. Run the dashboard
```bash
python -m streamlit run app/streamlit_app.py
```

### 3. Run tests
```bash
python -m pytest tests/ -v
```

### 4. Check code coverage
```bash
python -m pytest tests/ --cov=jsi --cov-report=term-missing
```

## Testing Results
- Automated test cases: 16
- Overall code coverage: 93%
- Testing framework: Pytest

## Project Status
Core data cleaning, skill extraction, analytics, resume matching, dashboard development, and automated testing have been implemented.

Resume matcher accuracy and mentor validation require further evaluation.
