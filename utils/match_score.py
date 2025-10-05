import re

def calculate_match(resume_skills, job_description):
    job_skills = re.findall(r'[A-Za-z\+]+', job_description)
    job_skills = [s.capitalize() for s in job_skills if len(s) > 2]
    job_skills = list(set(job_skills))

    matched = [skill for skill in resume_skills if skill in job_skills]
    match_percent = round((len(matched) / len(job_skills)) * 100, 2) if job_skills else 0
    missing = [skill for skill in job_skills if skill not in resume_skills]

    return match_percent, missing
