# Student information
name = "Visal"
age = 22
is_student = True

# Student skills
skills = [
    "Python",
    "Java",
    "SQL",
    "Android Development"
]

# Display student information
print("=== Student Profile ===")

print("Name:", name)
print("Age:", age)
print("Student:", is_student)

# Display skills
print("\n=== My Skills ===")

for skill in skills:
    print("-", skill)

# Count skills
print("\nTotal skills:", len(skills))