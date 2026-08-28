from fastapi import FastAPI, UploadFile, File

from backend.resume.pdf_extractor import extract_text_from_pdf
from backend.nlp.preprocessing import preprocess_text
from backend.nlp.skills import extract_skills
from backend.jobs.adzuna import get_jobs


app = FastAPI()


def create_job_search_keyword(skills):
    """
    Create a broad job-search keyword from detected resume skills.
    """

    skills_lower = [skill.lower() for skill in skills]

    # Choose a suitable job role based on resume skills
    if any(
        skill in skills_lower
        for skill in [
            "machine learning",
            "deep learning",
            "pytorch",
            "tensorflow"
        ]
    ):
        return "machine learning developer"

    if any(
        skill in skills_lower
        for skill in [
            "data science",
            "pandas",
            "numpy",
            "scikit-learn"
        ]
    ):
        return "data scientist"

    if any(
        skill in skills_lower
        for skill in [
            "python",
            "django",
            "flask",
            "fastapi"
        ]
    ):
        return "python developer"

    if any(
        skill in skills_lower
        for skill in [
            "java",
            "spring",
            "spring boot"
        ]
    ):
        return "java developer"

    if any(
        skill in skills_lower
        for skill in [
            "javascript",
            "react",
            "angular",
            "node"
        ]
    ):
        return "software developer"

    # Fallback
    return "software developer"


@app.post("/recommend")
async def recommend(
    file: UploadFile = File(...)
):

    # 1. Save uploaded PDF
    file_path = "temp_resume.pdf"

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # 2. Extract resume text
    resume_text = extract_text_from_pdf(
        file_path
    )

    # 3. Preprocess resume
    processed_resume = preprocess_text(
        resume_text
    )

    # 4. Extract skills
    skills = extract_skills(
        processed_resume
    )

    # 5. Create a broad job-search query
    keyword = create_job_search_keyword(
        skills
    )

    # 6. Get live jobs from Adzuna
    jobs = get_jobs(
        keyword=keyword,
        location="Chennai"
    )

    # 7. Return results
    return {
        "skills": skills,
        "search_keyword": keyword,
        "jobs_found": len(jobs),
        "jobs": jobs
    }