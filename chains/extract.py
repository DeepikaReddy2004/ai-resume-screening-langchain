def extract_info(resume):
    resume = resume.lower()
    skills = []

    if "python" in resume:
        skills.append("Python")
    if "machine learning" in resume or " ml " in f" {resume} ":
        skills.append("ML")
    if "nlp" in resume:
        skills.append("NLP")
    if "sql" in resume:
        skills.append("SQL")

    if "3 year" in resume:
        exp = "3 years"
    elif "1 year" in resume:
        exp = "1 year"
    else:
        exp = "Fresher"

    return {"skills": skills, "experience": exp}