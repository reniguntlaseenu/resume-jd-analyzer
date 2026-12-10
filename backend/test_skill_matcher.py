from app.services.skill_matcher import match_skills


resume_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "CNN",
    "EDA",
    "TensorFlow"
]

jd_skills = [
    "Programming",
    "AI/ML",
    "Convolutional Neural Networks",
    "Exploratory Data Analysis",
    "Python",
    "SQL"
]


result = match_skills(
    resume_skills,
    jd_skills
)


print("\n========== SKILL MATCHING ==========\n")

print("Matched skills:")
for skill in result["matched"]:
    print("-", skill)

print("\nMissing skills:")
for skill in result["missing"]:
    print("-", skill)

print("\nExtra skills:")
for skill in result["extra"]:
    print("-", skill)
