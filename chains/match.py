def match_and_score(data):
    required = ["Python", "ML", "NLP", "SQL"]

    matched = [s for s in data["skills"] if s in required]
    missing = [s for s in required if s not in data["skills"]]

    score = len(matched) * 25

    return {
        **data,
        "matched": matched,
        "missing": missing,
        "score": score
    }