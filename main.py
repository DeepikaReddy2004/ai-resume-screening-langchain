
# =========================
# 🔹 LangSmith Setup (MUST BE FIRST)
# =========================
import os

os.environ["LANGCHAIN_TRACING_V2"] = "true"

os.environ["LANGCHAIN_PROJECT"] = "resume-screening"


# =========================
# 🔹 Imports
# =========================
from langchain_core.runnables import RunnableLambda, RunnableSequence
from langsmith import Client

client = Client()


# =========================
# 🔹 Rule-Based Extraction
# =========================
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


# =========================
# 🔹 Matching + Scoring
# =========================
def match_and_score(data):
    skills = data["skills"]
    required = ["Python", "ML", "NLP", "SQL"]

    matched = [s for s in skills if s in required]
    missing = [s for s in required if s not in skills]

    score = len(matched) * 25

    return {
        "skills": skills,
        "experience": data["experience"],
        "matched": matched,
        "missing": missing,
        "score": score
    }


# =========================
# 🔹 Explanation Logic
# =========================
def generate_explanation(data):
    score = data["score"]

    if score >= 80:
        explanation = "Strong candidate with all required skills and sufficient experience."
    elif score >= 50:
        explanation = "Average candidate with some matching skills but missing key requirements."
    else:
        explanation = "Weak candidate with insufficient skills and experience."

    data["explanation"] = explanation
    return data


# =========================
# 🔹 Wrap Steps (LangChain)
# =========================
extract_chain = RunnableLambda(extract_info)
match_chain = RunnableLambda(match_and_score)
explain_chain = RunnableLambda(generate_explanation)


# =========================
# 🔹 Full Pipeline (Tracked Properly)
# =========================
pipeline = RunnableSequence(
    first=extract_chain,
    middle=[match_chain],
    last=explain_chain
)


# =========================
# 🔹 Data
# =========================
resume_strong = "Python Machine Learning NLP SQL with 3 years experience"
resume_average = "Python ML with 1 year experience"
resume_weak = "C HTML fresher"


# =========================
# 🔹 Run Function
# =========================
def run_pipeline(resume, label):
    result = pipeline.invoke(resume)

    print(f"\n{label}")
    print({
        "Extracted": f"Skills: {result['skills']}, Experience: {result['experience']}",
        "Match": f"Matched: {result['matched']}, Missing: {result['missing']}, Score: {result['score']}",
        "Explanation": result["explanation"]
    })


# =========================
# 🔹 Execute (IMPORTANT)
# =========================
run_pipeline(resume_strong, "🔵 STRONG CANDIDATE")
run_pipeline(resume_average, "🟡 AVERAGE CANDIDATE")
run_pipeline(resume_weak, "🔴 WEAK CANDIDATE")


# =========================
# 🔹 Force LangSmith Upload
# =========================
client.flush()

import time
time.sleep(3)