WEIGHTS = {
    "internship": 20,
    "skills": 20,
    "projects": 15,
    "cgpa": 10,
    "achievements": 10,
    "experience": 5,
    "extracurricular": 5
}

def score_resume(features):
    score = 0

    score += min(features["internships"] * 10, WEIGHTS["internship"])
    score += min(features["skills"] * 2, WEIGHTS["skills"])
    score += min(features["projects"] * 5, WEIGHTS["projects"])
    score += features.get("cgpa", 0)
    score += min(features["achievements"] * 5, WEIGHTS["achievements"])
    score += min(features["experience_years"] * 2, WEIGHTS["experience"])
    score += min(features["extracurricular"], WEIGHTS["extracurricular"])

    return min(score, 100)
