import requests

from backend.config import ADZUNA_APP_ID, ADZUNA_APP_KEY


ADZUNA_BASE_URL = "https://api.adzuna.com/v1/api"


def get_jobs(
    keyword,
    location="Chennai",
    country="in",
    page=1,
    results_per_page=20
):

    # Check credentials before making the request
    if not ADZUNA_APP_ID:
        raise ValueError("ADZUNA_APP_ID is not loaded.")

    if not ADZUNA_APP_KEY:
        raise ValueError("ADZUNA_APP_KEY is not loaded.")

    # Adzuna search endpoint
    url = f"{ADZUNA_BASE_URL}/jobs/{country}/search/{page}"

    # Parameters required by Adzuna
    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "results_per_page": results_per_page,
        "what": keyword,
        "where": location,
        "content-type": "application/json"
    }

    # Make API request
    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    # If Adzuna returns an error, show its response
    if response.status_code != 200:
        print("Adzuna status:", response.status_code)
        print("Adzuna response:", response.text)

    response.raise_for_status()

    data = response.json()

    jobs = []

    for job in data.get("results", []):

        company = job.get("company", {})
        location_data = job.get("location", {})

        jobs.append({
            "id": job.get("id"),
            "title": job.get("title", ""),
            "company": company.get("display_name", ""),
            "location": location_data.get("display_name", ""),
            "description": job.get("description", ""),
            "url": job.get("redirect_url", "")
        })

    return jobs