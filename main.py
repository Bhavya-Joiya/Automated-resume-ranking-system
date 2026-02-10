from extractor.text_extractor import extract_text
from extractor.section_parser import split_sections
from scoring.scoring_rules import score_resume
from ranking.ranker import rank_resumes
import os

results = []

if not os.listdir("data/resumes"):
    raise ValueError("❌ No resumes found in data/resumes/")


for file in os.listdir("data/resumes"):
    text = extract_text(f"data/resumes/{file}")
    sections = split_sections(text)

    features = {
        "skills": len(sections.get("skills", "").split(",")),
        "projects": len(sections.get("projects", "").split(",")),
        "internships": text.count("intern"),
        "achievements": len(sections.get("achievements", "")),
        "experience_years": text.count("year"),
        "extracurricular": len(sections.get("extracurricular", ""))
    }

    score = score_resume(features)

    print(f"Processed {file} → Score: {score}")

    results.append({
        "name": file,
        "score": score
    })

# Rank resumes
ranked = rank_resumes(results)

# Ensure output directory exists
os.makedirs("data/output", exist_ok=True)

# Save output
ranked.to_csv("data/output/final_ranking.csv", index=False)

print("✅ Ranking complete. Check data/output/final_ranking.csv")
