
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from jsi.skills import extract_skills

SKILL_WEIGHT = 0.7
TEXT_WEIGHT = 0.3


def text_similarity(resume_text, job_description):
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    try:
        tfidf = vectorizer.fit_transform([
            resume_text or "",
            job_description or ""
        ])
    except ValueError:
        return 0.0

    return float(
    cosine_similarity(tfidf[0], tfidf[1])[0, 0]
    )


def match_resume_to_job(resume_text, job_description):

    resume_skills = set(extract_skills(resume_text))
    job_skills = set(extract_skills(job_description))

    matched_skills = sorted(
        resume_skills.intersection(job_skills)
    )

    missing_skills = sorted(
        job_skills - resume_skills
    )

    skill_coverage = (
        len(matched_skills) / len(job_skills)
        if job_skills else 0.0
    )

    similarity = text_similarity(
        resume_text,
        job_description
    )

    final_score = 100 * (
        SKILL_WEIGHT * skill_coverage +
        TEXT_WEIGHT * similarity
    )

    return {
        "match_score": round(final_score, 1),
        "skill_coverage": round(skill_coverage * 100, 1),
        "text_similarity": round(similarity * 100, 1),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

