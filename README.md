# Intelligent Resume Screening and Job Recommendation System

An AI-powered web application that analyzes a user's resume, extracts relevant technical skills, retrieves live job opportunities, and recommends suitable jobs based on the candidate's profile.

The system combines Natural Language Processing, Machine Learning, FastAPI, Streamlit, and the Adzuna Jobs API to provide real-time job recommendations.

## Project Overview

Finding suitable job opportunities manually can be time-consuming because candidates need to search through many job listings and determine whether their skills match the job requirements.

This project automates that process.

The user uploads a resume in PDF format. The system extracts the resume text, preprocesses it using Natural Language Processing techniques, identifies relevant skills, determines a suitable job role, and retrieves live job opportunities from the Adzuna Jobs API.

The retrieved jobs can then be compared with the candidate's resume using text similarity and semantic matching techniques to provide relevant job recommendations.

## Features

- Resume upload in PDF format
- Automatic PDF text extraction
- Text preprocessing using NLP
- Tokenization
- Stopword removal
- Lemmatization
- Technical skill extraction
- Automatic job role identification
- Live job retrieval
- Location-based job searching
- Adzuna Jobs API integration
- TF-IDF text representation
- Cosine similarity
- Sentence embeddings
- Semantic similarity
- Resume and job matching
- Job recommendation ranking
- Company information
- Job location information
- Job description display
- Direct job application links
- FastAPI backend
- Streamlit frontend
- Environment variable support for API credentials

## Project Workflow

```text
User
 |
 v
Upload Resume PDF
 |
 v
PDF Text Extraction
 |
 v
NLP Preprocessing
 |
 v
Skill Extraction
 |
 v
Job Role Identification
 |
 v
Generate Search Keyword
 |
 v
Adzuna Jobs API
 |
 v
Live Job Listings
 |
 v
Resume and Job Matching
 |
 v
TF-IDF / Cosine Similarity
 |
 v
Semantic Similarity
 |
 v
Job Ranking
 |
 v
Recommended Jobs
 |
 v
View and Apply for Job
```

## Technologies Used

### Programming Language

- Python

### Natural Language Processing

- NLTK
- Tokenization
- Stopword Removal
- Lemmatization
- Regular Expressions

### Machine Learning and Similarity

- Scikit-learn
- TF-IDF
- Cosine Similarity
- Sentence Transformers
- PyTorch

### Backend

- FastAPI
- Uvicorn

### Frontend

- Streamlit
- HTML
- CSS

### PDF Processing

- PyMuPDF

### API Integration

- Adzuna Jobs API

### Configuration

- python-dotenv
- Environment Variables

### Version Control

- Git
- GitHub

## Project Structure

```text
resume-job-recommender/
|
|-- backend/
|   |
|   |-- __init__.py
|   |-- main.py
|   |-- config.py
|   |
|   |-- nlp/
|   |   |-- __init__.py
|   |   |-- preprocessing.py
|   |   |-- skills.py
|   |   `-- embeddings.py
|   |
|   |-- matching/
|   |   |-- __init__.py
|   |   |-- tfidf.py
|   |   |-- similarity.py
|   |   `-- recommender.py
|   |
|   |-- jobs/
|   |   |-- __init__.py
|   |   `-- adzuna.py
|   |
|   `-- resume/
|       |-- __init__.py
|       `-- pdf_extractor.py
|
|-- frontend/
|   `-- app.py
|
|-- data/
|   `-- jobs.csv
|
|-- models/
|
|-- requirements.txt
|-- .gitignore
|-- .env.example
`-- README.md
```

## Installation

First, clone the repository.

```bash
git clone https://github.com/YOUR_USERNAME/resume-job-recommender.git
```

Move into the project directory.

```bash
cd resume-job-recommender
```

Create a Python virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment on Windows.

```bash
venv\Scripts\activate
```

For macOS or Linux:

```bash
source venv/bin/activate
```

Install the required Python packages.

```bash
pip install -r requirements.txt
```

## Requirements

The main Python dependencies used in the project are:

```text
fastapi
uvicorn[standard]
python-multipart
requests
python-dotenv
nltk
scikit-learn
sentence-transformers
torch
pymupdf
streamlit
```

These dependencies should be included in the `requirements.txt` file.

## Environment Variables

The project uses the Adzuna Jobs API to retrieve live job listings.

Create a `.env` file in the root directory of the project.

```text
resume-job-recommender/
|
|-- backend/
|-- frontend/
|-- .env
|-- requirements.txt
`-- README.md
```

Add the following variables to `.env`:

```env
ADZUNA_APP_ID=your_actual_app_id
ADZUNA_APP_KEY=your_actual_app_key
```

Replace the values with your actual Adzuna API credentials.

The `.env` file must never be uploaded to GitHub.

## Environment Example File

Create a `.env.example` file containing:

```env
ADZUNA_APP_ID=your_app_id
ADZUNA_APP_KEY=your_app_key
```

The `.env.example` file can safely be uploaded to GitHub because it does not contain real API credentials.

## Git Ignore

The `.gitignore` file should contain:

```gitignore
.env

__pycache__/
*.pyc
*.pyo
*.pyd

venv/
.venv/
env/

.vscode/

temp_resume.pdf
```

This prevents API credentials, temporary files, virtual environments, and Python cache files from being committed to GitHub.

## Running the Backend

From the project root directory, run:

```bash
uvicorn backend.main:app --reload
```

The FastAPI backend will run locally at:

```text
http://127.0.0.1:8000
```

FastAPI interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Running the Frontend

Open another terminal and activate the virtual environment.

Then run:

```bash
streamlit run frontend/app.py
```

The Streamlit application will normally be available at:

```text
http://localhost:8501
```

## Resume Processing

When a user uploads a PDF resume, the system first extracts the text from the PDF.

The extracted text is then passed through the NLP preprocessing pipeline.

The preprocessing pipeline performs operations such as:

```text
Original Resume Text
        |
        v
Lowercase Conversion
        |
        v
Special Character Processing
        |
        v
Extra Space Removal
        |
        v
Tokenization
        |
        v
Stopword Removal
        |
        v
Lemmatization
        |
        v
Processed Resume Text
```

This processed text is used for skill extraction and resume-job matching.

## Skill Extraction

The system analyzes the processed resume and detects technical skills.

For example:

```text
Python
Machine Learning
NumPy
TensorFlow
PyTorch
Git
```

The detected skills are used to understand the candidate's technical profile.

## Job Role Identification

Searching the job API using all extracted skills together can make the search too restrictive.

For example, searching:

```text
python machine learning numpy tensorflow pytorch
```

may return very few or zero jobs.

Instead, the system analyzes the detected skills and generates a broader job role.

For example:

```text
Detected Skills:
Python
Machine Learning
TensorFlow
PyTorch

Suggested Search Role:
Machine Learning Developer
```

Other examples include:

```text
Python + Django + Flask
        |
        v
Python Developer
```

```text
Java + Spring Boot
        |
        v
Java Developer
```

```text
Pandas + NumPy + Data Science
        |
        v
Data Scientist
```

This allows the application to retrieve a useful pool of live jobs.

## Live Job Retrieval

The system integrates with the Adzuna Jobs API.

The backend sends a request containing information such as:

```text
Job Keyword
Location
Country
Number of Results
API Application ID
API Application Key
```

The API returns live job information such as:

```text
Job ID
Job Title
Company
Location
Description
Application URL
```

The application then processes these jobs before displaying them to the user.

## Resume and Job Matching

The recommendation system is designed to compare the candidate's resume with retrieved job descriptions.

The matching pipeline can use:

```text
Resume
   |
   v
Text Preprocessing
   |
   +----------------------+
   |                      |
   v                      v
TF-IDF              Sentence Embeddings
   |                      |
   v                      v
Cosine Similarity   Semantic Similarity
   |                      |
   +----------+-----------+
              |
              v
        Matching Score
              |
              v
          Job Ranking
              |
              v
     Recommended Jobs
```

## TF-IDF

TF-IDF stands for Term Frequency-Inverse Document Frequency.

It converts textual information into numerical vectors.

The resume and job descriptions can be transformed into TF-IDF vectors and compared to determine how similar their important words are.

## Cosine Similarity

Cosine similarity measures the similarity between two vectors.

In this project, it can be used to compare:

```text
Resume TF-IDF Vector
        |
        v
Cosine Similarity
        ^
        |
Job Description TF-IDF Vector
```

A higher similarity score indicates that the job description is more closely related to the resume.

## Sentence Embeddings

Sentence Transformers can be used to generate semantic embeddings for resumes and job descriptions.

Unlike basic keyword matching, semantic embeddings help the system understand similarities in meaning.

This improves recommendation quality when the resume and job description use different wording for related concepts.

## Recommendation Output

After processing the resume and retrieving jobs, the frontend displays information such as:

```text
Skills Detected
Live Jobs Found
Suggested Role
Detected Skills
Recommended Jobs
Company
Location
Job Description
Match Score
Application Link
```

The user can select the application button to open the original job listing.

## Frontend

The frontend is developed using Streamlit.

It provides a user-friendly interface for:

- Uploading a resume
- Selecting a preferred location
- Starting the job search
- Viewing detected skills
- Viewing the suggested job role
- Viewing the number of jobs found
- Viewing recommended jobs
- Viewing company and location information
- Opening job application links

Custom CSS is used to create a clean pastel user interface.

## Backend

The backend is developed using FastAPI.

The main recommendation endpoint is:

```text
POST /recommend
```

The endpoint receives the uploaded resume, processes it, retrieves jobs, and returns the results to the frontend.

A typical response contains:

```json
{
    "skills": [
        "python",
        "machine learning",
        "numpy"
    ],
    "search_keyword": "machine learning developer",
    "jobs_found": 20,
    "jobs": []
}
```

## API Security

Adzuna API credentials must not be written directly inside the source code.

The credentials are stored using environment variables:

```text
ADZUNA_APP_ID
ADZUNA_APP_KEY
```

The backend loads these values using `python-dotenv`.

The real `.env` file is excluded from GitHub using `.gitignore`.

## Deployment Architecture

The project can be deployed using separate frontend and backend services.

```text
User
 |
 v
Streamlit Frontend
 |
 | HTTPS Request
 v
FastAPI Backend
 |
 +---------------------+
 |                     |
 v                     v
NLP / ML System     Adzuna API
 |                     |
 |                     v
 |                  Live Jobs
 |                     |
 +----------+----------+
            |
            v
      Job Recommendations
            |
            v
      Streamlit Frontend
```

The FastAPI backend can be deployed on a Python hosting platform.

The Streamlit frontend can be deployed separately and configured to communicate with the deployed FastAPI backend.

## GitHub Setup

Initialize Git inside the project directory:

```bash
git init
```

Check the project files:

```bash
git status
```

Add the files:

```bash
git add .
```

Before committing, verify that `.env` is not included.

Commit the project:

```bash
git commit -m "Initial commit - resume job recommendation system"
```

Set the main branch:

```bash
git branch -M main
```

Connect the local repository to GitHub:

```bash
git remote add origin https://github.com/YOUR_USERNAME/resume-job-recommender.git
```

Push the project:

```bash
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Updating the GitHub Repository

After making changes to the project, use:

```bash
git status
```

Then:

```bash
git add .
```

Commit the changes:

```bash
git commit -m "Update project"
```

Push them:

```bash
git push
```

## Security Notes

Never upload the following information to a public GitHub repository:

```text
Adzuna APP ID
Adzuna APP KEY
.env file
Passwords
Private credentials
Access tokens
Secret keys
```

If an API key is accidentally committed to a public repository, the key should be revoked or regenerated immediately.

## Current Project Pipeline

```text
Resume PDF
    |
    v
PDF Text Extraction
    |
    v
NLP Preprocessing
    |
    v
Skill Extraction
    |
    v
Job Role Identification
    |
    v
Adzuna API
    |
    v
Live Job Retrieval
    |
    v
Resume-Job Matching
    |
    v
Job Ranking
    |
    v
Recommended Jobs
    |
    v
Streamlit Interface
```

## Future Improvements

The system can be extended with the following features:

- Advanced resume-job ranking
- Improved semantic matching
- Better skill extraction
- Named Entity Recognition
- Experience extraction
- Education extraction
- Resume quality scoring
- Missing skill identification
- Skill gap analysis
- Salary filtering
- Job type filtering
- Remote job filtering
- Multiple location support
- User authentication
- User profiles
- Saved jobs
- Recommendation history
- Database integration
- Resume comparison
- Personalized career recommendations
- Job recommendation explanations

## Purpose

The purpose of this project is to demonstrate the practical application of Natural Language Processing and Machine Learning in recruitment and job recommendation systems.

The project combines resume analysis, NLP preprocessing, skill extraction, text similarity, semantic matching, REST API development, real-time job API integration, and web application development into a complete end-to-end system.

## Author

Developed as an Artificial Intelligence, Machine Learning, and Natural Language Processing project for intelligent resume screening and real-time job recommendation.

## License

This project is intended for educational, learning, demonstration, and portfolio purposes.
