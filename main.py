import os
import PyPDF2

# clear terminal (optional)
os.system("clear")

print("AI Resume Screening System - Phase 2\n")

# ask user for required skills
skills_input = input("Enter required skills (comma separated): ")

# convert skills into list
required_skills = [skill.strip().lower() for skill in skills_input.split(",")]

# read resume from PDF
with open("resume.pdf", "rb") as file:
    reader = PyPDF2.PdfReader(file)
    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            resume_text += text

resume_text = resume_text.lower()
matched_skills = []

# check matching skills
for skill in required_skills:
    if skill in resume_text:
        matched_skills.append(skill)

# calculate score
if len(required_skills) > 0:
    score = (len(matched_skills) / len(required_skills)) * 100
else:
    score = 0

# classify strength
if score >= 80:
    status = "Strong Match"
elif score >= 50:
    status = "Moderate Match"
else:
    status = "Weak Match"

print("\nMatched Skills:", matched_skills)
print(f"Resume Score: {score:.2f}%")
print("Match Strength:", status)