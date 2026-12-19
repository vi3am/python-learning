class Candidate:
    def __init__(self, name, email, experience_years):
        self.name = name
        self.email = email
        self.experience_years = experience_years
        self.skills = []

    def add_skill(self, skill):
        self.skills.append(skill)

    def add_skills(self, skills):
        self.skills.extend(skills)

    def display_candidate(self):
        print("-- Candidate Profile --")
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Experience: {self.experience_years} years")
        print(f"Skills: {', '.join(self.skills)}")


candidate1 = Candidate("Visal", "visal@example.com", 10)
candidate1.add_skills(["Python", "C++", "Java"])

candidate2 = Candidate("Dara", "dara@example.com", 5)
candidate2.add_skills(["UI Design", "Figma"])

candidates = [candidate1, candidate2]

for candidate in candidates:
    candidate.display_candidate()