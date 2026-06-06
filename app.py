from flask import Flask, render_template, request
from parser import extract_text
from analyzer import *

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/analyze', methods=['POST'])
def analyze():

    uploaded_file = request.files['resume']

    file_path = f"uploads/{uploaded_file.filename}"

    uploaded_file.save(file_path)

    resume_text = extract_text(file_path)

    # Job Description
    job_description = request.form.get(
        "job_description",
        ""
    )

    # Resume Skills
    skills = find_skills(resume_text)

    # Job Description Skills
    jd_skills = find_skills(job_description)

    # Matching Skills
    matching_skills = []

    for skill in skills:

        if skill in jd_skills:

            matching_skills.append(skill)

    if len(jd_skills) > 0:

        match_score = round(
            (len(matching_skills) /
             len(jd_skills)) * 100
        )

    else:

        match_score = 0

    # ATS Score
    ats_score = calculate_ats_score(skills)

    missing = get_missing_skills(skills)

    sections = detect_sections(
        resume_text
    )

    feedback = generate_professional_feedback(
        ats_score,
        skills,
        missing,
        sections
    )

    # ATS Rating

    if ats_score >= 80:
        ats_level = "Excellent"

    elif ats_score >= 60:
        ats_level = "Good"

    elif ats_score >= 40:
        ats_level = "Average"

    else:
        ats_level = "Needs Improvement"

    # Career Recommendations

    career_paths = []

    if "Python" in skills:
        career_paths.append("Python Developer")

    if "Machine Learning" in skills:
        career_paths.append("Machine Learning Engineer")

    if "Artificial Intelligence" in skills:
        career_paths.append("AI Engineer")

    if "SQL" in skills:
        career_paths.append("Data Analyst")

    if len(career_paths) == 0:

        career_paths = [
            "Software Developer",
            "Data Analyst",
            "AI Engineer"
        ]

    # Strengths

    strengths = []

    if "Python" in skills:
        strengths.append("Strong Python Programming")

    if "Machine Learning" in skills:
        strengths.append("Machine Learning Knowledge")

    if "GitHub" in skills:
        strengths.append("Version Control Experience")

    # Areas to Improve

    improvements = missing[:5]

    return render_template(
        'result.html',
        score=ats_score,
        skills=skills,
        missing=missing,
        sections=sections,
        feedback=feedback,
        ats_level=ats_level,
        career_paths=career_paths,
        strengths=strengths,
        improvements=improvements,
        match_score=match_score,
        matching_skills=matching_skills,
        skills_found=len(skills),
        missing_count=len(missing)
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)