SECTIONS = {
    "education": ["education", "academic background"],
    "skills": ["skills", "technical skills"],
    "experience": ["experience", "work experience", "internship"],
    "projects": ["projects", "academic projects"],
    "achievements": ["achievements", "awards"],
    "extracurricular": ["extra-curricular", "activities"]
}

def split_sections(text):
    sections = {}
    current_section = None

    for line in text.split("\n"):
        for sec, keywords in SECTIONS.items():
            if any(k in line for k in keywords):
                current_section = sec
                sections[current_section] = ""
        if current_section:
            sections[current_section] += line + " "

    return sections
