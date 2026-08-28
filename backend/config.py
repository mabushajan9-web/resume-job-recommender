import os

from dotenv import load_dotenv


# Load .env file from the project root
load_dotenv()


# Adzuna API credentials
ADZUNA_APP_ID = os.getenv("ADZUNA_APP_ID")
ADZUNA_APP_KEY = os.getenv("ADZUNA_APP_KEY")


# Application settings
DEFAULT_LOCATION = "Chennai"
DEFAULT_COUNTRY = "in"
TOP_N_JOBS = 10