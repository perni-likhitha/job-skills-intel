
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[2] / "Data" / "Processed"


def generate_evaluation_report(results):
    report = {
        "Total Resumes": results["resume_id"].nunique(),
        "Total Job Descriptions": results["job_id"].nunique(),
        "Total Matching Combinations": len(results),
        "Average Match Score (%)": round(
            results["match_score"].mean(), 2
        ),
        "Highest Match Score (%)": results["match_score"].max(),
        "Lowest Match Score (%)": results["match_score"].min(),
        "Average Skill Coverage (%)": round(
            results["skill_coverage"].mean(), 2
        ),
        "Average Text Similarity (%)": round(
            results["text_similarity"].mean(), 2
        )
    }

    return pd.DataFrame(
        list(report.items()),
        columns=["Metric", "Value"]
    )


def generate_best_match_summary(best_matches):
    return best_matches[
        ["resume_id", "job_title", "match_score"]
    ].copy()


def main():
    results = pd.read_csv(DATA_DIR / "all_matching_results.csv")
    best_matches = pd.read_csv(DATA_DIR / "best_job_matches.csv")

    report_df = generate_evaluation_report(results)
    report_df.to_csv(
        DATA_DIR / "matcher_evaluation_report.csv",
        index=False
    )

    best_summary = generate_best_match_summary(best_matches)
    best_summary.to_csv(
        DATA_DIR / "best_match_summary.csv",
        index=False
    )

    print("RESUME MATCHER EVALUATION REPORT")
    print("=" * 45)
    print(report_df.to_string(index=False))
    print("\nEvaluation Report Saved Successfully!")
    print("Best Match Summary Saved Successfully!")


if __name__ == "__main__":
    main()
