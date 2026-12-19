# Candidate information
candidate = {
    "name": "Dara",
    "age": 24,
    "email": "dara@gmail.com",
    "skills": ["Python", "FastAPI", "SQL"],
    "location": ("Phnom Penh", "Cambodia")
}

# Display candidate information
print("=== Candidate Profile ===")

print("Name:", candidate["name"])
print("Age:", candidate["age"])
print("Email:", candidate["email"])

# Display skills
print("\n=== Skills ===")

for skill in candidate["skills"]:
    print("-", skill)

# Display location using tuple unpacking
city, country = candidate["location"]

print("\nLocation:", city, country)

# Add a new skill
candidate["skills"].append("Docker")

print("\nUpdated Skills:")

for skill in candidate["skills"]:
    print("-", skill)

print("\nTotal Skills:", len(candidate["skills"]))