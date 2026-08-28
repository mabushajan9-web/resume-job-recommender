import streamlit as st
import requests
import html



# PAGE CONFIGURATION


st.set_page_config(
    page_title="AI Job Recommender",
    page_icon="",
    layout="wide"
)



# CUSTOM CSS


st.markdown(
    """
<style>

/* -------------------------------------------------------
   GLOBAL PAGE
------------------------------------------------------- */

.stApp {
    background:
        linear-gradient(
            135deg,
            #fffaf6 0%,
            #f8f4ff 45%,
            #f3fbf7 100%
        );

    color: #2f2a3a;
    font-family: "Segoe UI", sans-serif;
}


.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}


/* Hide Streamlit menu/footer */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}


/* -------------------------------------------------------
   HERO SECTION
------------------------------------------------------- */

.hero-card {

    background: rgba(255, 255, 255, 0.90);

    border: 1px solid #e9e0f5;

    border-radius: 26px;

    padding: 38px;

    margin-bottom: 30px;

    box-shadow:
        0 14px 35px
        rgba(84, 70, 110, 0.09);
}


.hero-badge {

    display: inline-block;

    padding: 8px 16px;

    border-radius: 999px;

    background: #eee5ff;

    color: #6a5592;

    font-size: 13px;

    font-weight: 700;

    margin-bottom: 18px;
}


.hero-title {

    font-size: 44px;

    line-height: 1.15;

    font-weight: 800;

    color: #332c45;

    margin-bottom: 14px;
}


.hero-text {

    font-size: 17px;

    line-height: 1.7;

    color: #71697c;

    max-width: 760px;

    margin-bottom: 0;
}


/* -------------------------------------------------------
   SECTION TITLES
------------------------------------------------------- */

.section-title {

    font-size: 27px;

    font-weight: 800;

    color: #3b3448;

    margin-top: 25px;

    margin-bottom: 8px;
}


.section-subtitle {

    color: #82798c;

    margin-bottom: 20px;

    font-size: 14px;
}


/* -------------------------------------------------------
   FILE UPLOADER
------------------------------------------------------- */

[data-testid="stFileUploader"] {

    background: rgba(255,255,255,0.80);

    border: 1px dashed #cdbce5;

    border-radius: 18px;

    padding: 12px;
}


/* -------------------------------------------------------
   INPUT LABELS
------------------------------------------------------- */

label {

    color: #4a4256 !important;

    font-weight: 700 !important;
}


/* -------------------------------------------------------
   TEXT INPUT
------------------------------------------------------- */

.stTextInput input {

    border-radius: 14px;

    border: 1px solid #dccff0;

    background: #ffffff;

    min-height: 46px;
}


.stTextInput input:focus {

    border-color: #aa8fd3;

    box-shadow:
        0 0 0 3px
        rgba(170, 143, 211, 0.12);
}


/* -------------------------------------------------------
   MAIN BUTTON
------------------------------------------------------- */

.stButton > button {

    width: 100%;

    min-height: 50px;

    border: none;

    border-radius: 14px;

    background:
        linear-gradient(
            90deg,
            #b8a1da,
            #9fc8bc
        );

    color: #ffffff;

    font-size: 16px;

    font-weight: 800;

    box-shadow:
        0 8px 18px
        rgba(131, 104, 166, 0.15);

    transition:
        all 0.2s ease-in-out;
}


.stButton > button:hover {

    transform:
        translateY(-2px);

    color: white;

    border: none;

    box-shadow:
        0 10px 22px
        rgba(131, 104, 166, 0.20);
}


/* -------------------------------------------------------
   PROFILE STAT CARDS
------------------------------------------------------- */

.stat-card {

    background:
        rgba(255,255,255,0.90);

    border:
        1px solid #ebe2f3;

    border-radius:
        20px;

    padding:
        24px;

    box-shadow:
        0 8px 22px
        rgba(70, 54, 90, 0.07);

    min-height:
        140px;
}


.stat-label {

    color:
        #887e92;

    font-size:
        13px;

    font-weight:
        800;

    text-transform:
        uppercase;

    letter-spacing:
        0.07em;

    margin-bottom:
        16px;
}


.stat-value {

    font-size:
        34px;

    font-weight:
        800;

    color:
        #3e364d;
}


.stat-role {

    font-size:
        20px;

    font-weight:
        800;

    line-height:
        1.4;

    color:
        #3e364d;
}


/* SKILL CHIPS */

.skills-wrapper {

    margin-top:
        10px;

    margin-bottom:
        25px;
}


.skill-chip {

    display:
        inline-block;

    margin:
        5px 6px 5px 0;

    padding:
        8px 14px;

    border-radius:
        999px;

    background:
        #e8f5ee;

    color:
        #456d5e;

    font-size:
        13px;

    font-weight:
        700;

    border:
        1px solid #d2eadf;
}


/* -------------------------------------------------------
   JOB CARD
------------------------------------------------------- */

.job-card {

    background:
        rgba(255,255,255,0.93);

    border:
        1px solid #eadff3;

    border-radius:
        22px;

    padding:
        26px 28px;

    margin-top:
        15px;

    margin-bottom:
        12px;

    box-shadow:
        0 10px 26px
        rgba(77,61,99,0.07);

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}


.job-card:hover {

    transform:
        translateY(-2px);

    box-shadow:
        0 14px 32px
        rgba(77,61,99,0.11);
}


.job-number {

    color:
        #a18fb7;

    font-size:
        12px;

    font-weight:
        800;

    text-transform:
        uppercase;

    letter-spacing:
        0.10em;

    margin-bottom:
        8px;
}


.job-title {

    font-size:
        23px;

    font-weight:
        800;

    color:
        #332e40;

    line-height:
        1.35;

    margin-bottom:
        14px;
}


.job-meta {

    color:
        #6e6579;

    font-size:
        14px;

    margin-bottom:
        7px;
}


.job-description {

    color:
        #605969;

    font-size:
        14px;

    line-height:
        1.75;

    margin-top:
        16px;
}


/* -------------------------------------------------------
   MATCH BADGE
------------------------------------------------------- */

.match-badge {

    display:
        inline-block;

    background:
        #fff0cf;

    color:
        #886727;

    border:
        1px solid #f1dfb8;

    padding:
        7px 12px;

    border-radius:
        999px;

    font-size:
        13px;

    font-weight:
        800;

    margin-top:
        8px;

    margin-bottom:
        5px;
}


/* -------------------------------------------------------
   STREAMLIT ALERT
------------------------------------------------------- */

[data-testid="stAlert"] {

    border-radius:
        16px;
}


/* -------------------------------------------------------
   LINK BUTTON
------------------------------------------------------- */

.stLinkButton > a {

    border-radius:
        12px !important;

    background:
        #f0e9fa !important;

    color:
        #5d4a78 !important;

    border:
        1px solid #ddcff0 !important;

    font-weight:
        800 !important;

    text-decoration:
        none !important;

    padding:
        10px 18px !important;
}


.stLinkButton > a:hover {

    background:
        #e5d8f5 !important;

    color:
        #49365f !important;
}


/* -------------------------------------------------------
   FOOTER
------------------------------------------------------- */

.footer-text {

    margin-top:
        60px;

    padding:
        25px 0;

    text-align:
        center;

    color:
        #978da0;

    font-size:
        13px;
}

</style>
    """,
    unsafe_allow_html=True
)



# BACKEND CONFIGURATION


BACKEND_URL = "http://127.0.0.1:8000"



# HERO SECTION

st.html(
    """
<div class="hero-card">

<div class="hero-badge">
AI Powered Career Assistant
</div>

<div class="hero-title">
Intelligent Resume Screening
<br>
&amp; Job Recommendation
</div>

<p class="hero-text">
Upload your resume, discover your strongest skills,
and explore live job opportunities that align with your profile.
</p>

</div>
    """
)



# INPUT SECTION

st.html(
    """
<div class="section-title">
Start your job search
</div>

<div class="section-subtitle">
Upload your resume and choose your preferred location.
</div>
    """
)


left_col, right_col = st.columns(
    [2, 1],
    gap="large"
)


with left_col:

    uploaded_file = st.file_uploader(
        "Upload Resume",
        type=["pdf"]
    )


with right_col:

    location = st.text_input(
        "Preferred Job Location",
        value="Chennai"
    )


find_jobs = st.button(
     "Find Recommended Jobs",
    use_container_width=True
)



# JOB SEARCH

if find_jobs:

    if uploaded_file is None:

        st.warning(
            "Please upload your resume before searching for jobs."
        )

    else:

        with st.spinner(
            "Analyzing your resume and searching live jobs..."
        ):

            try:

                
                # PREPARE PDF
                
                files = {

                    "file": (

                        uploaded_file.name,

                        uploaded_file.getvalue(),

                        "application/pdf"

                    )

                }


               
                # SEND REQUEST TO BACKEND
                

                response = requests.post(
                    f"{BACKEND_URL}/recommend",
                    files=files,
                    timeout=120
                )


                response.raise_for_status()


                data = response.json()


                st.success(
                    "Resume analyzed successfully."
                )


                
                # RESPONSE DATA
                

                skills = data.get(
                    "skills",
                    []
                )


                jobs = data.get(
                    "jobs",
                    []
                )


                jobs_found = data.get(
                    "jobs_found",
                    len(jobs)
                )


                search_keyword = data.get(
                    "search_keyword",
                    "Recommended Roles"
                )


                
                # PROFILE SUMMARY TITLE
                
                st.html(
                    """
<div class="section-title">
Your profile summary
</div>
                    """
                )


                
                # PROFILE SUMMARY CARDS
                

                col1, col2, col3 = st.columns(
                    3,
                    gap="medium"
                )


               
                # SKILLS DETECTED
                

                with col1:

                    st.html(
                        f"""
<div class="stat-card">

<div class="stat-label">
Skills Detected
</div>

<div class="stat-value">
{len(skills)}
</div>

</div>
                        """
                    )


                
                # LIVE JOBS
                
                with col2:

                    st.html(
                        f"""
<div class="stat-card">

<div class="stat-label">
Live Jobs Found
</div>

<div class="stat-value">
{jobs_found}
</div>

</div>
                        """
                    )


                
                # SUGGESTED ROLE
                

                with col3:

                    safe_keyword = html.escape(
                        str(search_keyword).title()
                    )

                    st.html(
                        f"""
<div class="stat-card">

<div class="stat-label">
Suggested Role
</div>

<div class="stat-role">
{safe_keyword}
</div>

</div>
                        """
                    )


                
                # DETECTED SKILLS
                

                st.html(
                    """
<div class="section-title">
Detected skills
</div>
                    """
                )


                if skills:

                    skill_html = ""


                    for skill in skills:

                        safe_skill = html.escape(
                            str(skill).title()
                        )

                        skill_html += (
                            f'<span class="skill-chip">'
                            f'{safe_skill}'
                            f'</span>'
                        )


                    st.html(
                        f"""
<div class="skills-wrapper">
{skill_html}
</div>
                        """
                    )


                else:

                    st.info(
                        "No skills were detected in this resume."
                    )


                
                # RECOMMENDED JOBS
                

                st.html(
                    """
<div class="section-title">
Recommended jobs
</div>

<div class="section-subtitle">
Live opportunities selected from your resume profile.
</div>
                    """
                )


                if not jobs:

                    st.info(
                        "No matching jobs were found for this search."
                    )


                else:

                    for index, job in enumerate(jobs):


                        
                        # JOB DATA
                        
                        title = job.get(
                            "title",
                            "Unknown Job"
                        )


                        company = job.get(
                            "company",
                            "Unknown Company"
                        )


                        job_location = job.get(
                            "location",
                            "Location unavailable"
                        )


                        description = job.get(
                            "description",
                            ""
                        )


                        score = job.get(
                            "match_score"
                        )


                        url = job.get(
                            "url"
                        )


                        
                        # ESCAPE API TEXT
                       
                        safe_title = html.escape(
                            str(title)
                        )


                        safe_company = html.escape(
                            str(company)
                        )


                        safe_location = html.escape(
                            str(job_location)
                        )


                        safe_description = html.escape(
                            str(description)
                        )


                        
                        # DESCRIPTION LIMIT
                       
                        short_description = (
                            safe_description[:550]
                        )


                        if len(safe_description) > 550:

                            short_description += "..."


                        # MATCH SCORE
                        

                        score_html = ""


                        if score is not None:

                            safe_score = html.escape(
                                str(score)
                            )

                            score_html = f"""
<div class="match-badge">
{safe_score}% Match
</div>
"""


                       
                        # JOB CARD
                        

                        st.html(
                            f"""
<div class="job-card">

<div class="job-number">
Recommendation {index + 1}
</div>

<div class="job-title">
{safe_title}
</div>

<div class="job-meta">
 <b>{safe_company}</b>
</div>

<div class="job-meta">
 {safe_location}
</div>

{score_html}

<div class="job-description">
{short_description}
</div>

</div>
                            """
                        )


                        
                        # APPLY BUTTON
                       

                        if url:

                            st.link_button(
                                "View Job & Apply →",
                                url,
                                use_container_width=False
                            )


                        st.write("")


            
            # ERROR HANDLING
            

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to the backend. "
                    "Make sure FastAPI is running on port 8000."
                )


            except requests.exceptions.Timeout:

                st.error(
                    "The backend took too long to respond. "
                    "Please try again."
                )


            except requests.exceptions.RequestException as e:

                st.error(
                    f"Backend request failed: {e}"
                )


            except Exception as e:

                st.error(
                    f"Unexpected error: {e}"
                )



# FOOTER


st.html(
    """
<div class="footer-text">
@ find AI Resume Screening &amp; Job Recommendation System
</div>
    """
)