from app.services.skill_extractor import normalize_skill


skills = [
    "python",
    "SQL",
    "machine learning",
    "AI/ML",
    "data structures",
    "DBMS",
    "cloud computing",
    "cybersecurity",
    "teaching",
    "communication",
]


print("========== NORMALIZED SKILLS ==========\n")

for skill in skills:
    normalized = normalize_skill(skill)
    print(f"{skill}  ->  {normalized}")
