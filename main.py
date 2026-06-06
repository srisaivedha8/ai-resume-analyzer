from parser import extract_text
from analyzer import (
    find_skills,
    calculate_ats_score,
    get_missing_skills,
    detect_sections,
    generate_professional_feedback
)

resume_path = input("Enter Resume PDF Path: ")

print("\nReading Resume...\n")

resume_text = extract_text(resume_path)

skills = find_skills(resume_text)
score = calculate_ats_score(skills)
missing = get_missing_skills(skills)
sections = detect_sections(resume_text)

print("=" * 50)
print("ATS SCORE")
print(score, "%")
print("=" * 50)

print("\nDETECTED SKILLS\n")
for skill in skills:
    print("✓", skill)

print("\nMISSING SKILLS\n")
for skill in missing:
    print("-", skill)

print("\nSECTIONS FOUND\n")
for sec in sections:
    print("✓", sec.title())

# Offline feedback (NO API KEY)
print("\n" + "=" * 50)
print("DETAILED FEEDBACK")
print("=" * 50)

feedback = generate_professional_feedback(
    score,
    skills,
    missing,
    sections
)

print(feedback)