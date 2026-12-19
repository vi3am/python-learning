def calculate_final_score(
    skills_score,
    experience_score,
    education_score
):
    final_score = (
        skills_score * 0.5
        + experience_score * 0.3
        + education_score * 0.2
    )

    return final_score


result = calculate_final_score(
    skills_score=90,
    experience_score=80,
    education_score=70
)

print("Final Score:", result)

candidates = [
    {"name": "Dara", "skills": 90, "experience": 80, "education": 70},
    {"name": "Sokha", "skills": 85, "experience": 90, "education": 80},
    {"name": "Visal", "skills": 75, "experience": 70, "education": 90}
]

def calculate_score(candidate):
    return (
        candidate["skills"] * 0.5
        + candidate["experience"] * 0.3
        + candidate["education"] * 0.2
    )

for candidate in candidates:
    score = calculate_score(candidate)

    print(candidate["name"], ":", score)