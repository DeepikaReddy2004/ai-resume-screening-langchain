from langchain_core.runnables import RunnableLambda
from chains.extract import extract_info
from chains.match import match_and_score
from chains.explain import generate_explanation

# LangChain pipeline
pipeline = (
    RunnableLambda(extract_info)
    | RunnableLambda(match_and_score)
    | RunnableLambda(generate_explanation)
)

def run_and_print(resume, label):
    result = pipeline.invoke(resume)

    print(f"\n{label}")
    print({
        "Extracted": f"Skills: {result['skills']}, Experience: {result['experience']}",
        "Match": f"Matched: {result['matched']}, Missing: {result['missing']}, Score: {result['score']}",
        "Explanation": result["explanation"]
    })

# Data
resume_strong = "Python Machine Learning NLP SQL with 3 years experience"
resume_average = "Python ML with 1 year experience"
resume_weak = "C HTML fresher"

# Run
run_and_print(resume_strong, "🔵 STRONG CANDIDATE")
run_and_print(resume_average, "🟡 AVERAGE CANDIDATE")
run_and_print(resume_weak, "🔴 WEAK CANDIDATE")