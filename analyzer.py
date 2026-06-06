skills_db = [
    "Python", "Java", "C", "C++", "HTML", "CSS", "JavaScript",
    "React", "Node.js", "SQL", "MySQL", "MongoDB",
    "Machine Learning", "Deep Learning", "Artificial Intelligence",
    "TensorFlow", "PyTorch", "Git", "GitHub", "AWS"
]


def find_skills(text):
    found_skills = []
    text_lower = text.lower()

    for skill in skills_db:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return found_skills


def calculate_ats_score(found_skills):
    if len(skills_db) == 0:
        return 0
    score = (len(found_skills) / len(skills_db)) * 100
    return round(score)


def get_missing_skills(found_skills):
    missing = []

    for skill in skills_db:
        if skill not in found_skills:
            missing.append(skill)

    return missing


def detect_sections(text):
    keywords = [
        "education", "skills", "projects",
        "experience", "certifications", "achievements"
    ]

    text_lower = text.lower()
    sections = []

    for section in keywords:
        if section in text_lower:
            sections.append(section)

    return sections


def generate_professional_feedback(score, skills, missing_skills, sections):

    feedback = f"""
📊 OVERALL ASSESSMENT

Your resume ATS score is {score}%.
"""

    if score >= 70:
        feedback += "Good profile with strong technical alignment.\n"
    elif score >= 40:
        feedback += "Moderate profile. Needs improvement in key skills.\n"
    else:
        feedback += "Beginner level resume. Needs major skill additions.\n"

    feedback += "\n💪 STRENGTHS\n"

    if skills:
        feedback += f"• {len(skills)} technical skills detected.\n"

    for skill in skills:
        feedback += f"• {skill} found in resume\n"

    feedback += "\n⚠ AREAS FOR IMPROVEMENT\n"

    for skill in missing_skills[:7]:
        feedback += f"• Learn {skill}\n"

    feedback += "\n📄 RESUME STRUCTURE REVIEW\n"

    if sections:
        for section in sections:
            feedback += f"✓ {section.title()} section present\n"
    else:
        feedback += "• Add proper resume sections (Skills, Projects, Experience)\n"

    feedback += """
🚀 RECOMMENDED ROADMAP

• Strengthen core programming (Python/Java)
• Learn DSA for placements
• Build 2–3 real projects
• Learn Git & GitHub properly
• Add SQL + backend basics

🎯 CAREER OPTIONS

• Python Developer
• AI/ML Engineer
• Data Analyst
• Full Stack Developer
"""

    return feedback


# MAIN FUNCTION (NO API REQUIRED)
def analyze_resume(resume_text):

    found_skills = find_skills(resume_text)
    score = calculate_ats_score(found_skills)
    missing_skills = get_missing_skills(found_skills)
    sections = detect_sections(resume_text)

    feedback = generate_professional_feedback(
        score, found_skills, missing_skills, sections
    )

    return {
        "ats_score": score,
        "found_skills": found_skills,
        "missing_skills": missing_skills,
        "sections": sections,
        "feedback": feedback
    }