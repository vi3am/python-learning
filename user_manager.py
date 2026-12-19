# Store users
users = []


# Function to create a user
def create_user(name, age, skills):

    user = {
        "name": name,
        "age": age,
        "skills": skills
    }

    users.append(user)

    return user


# Function to display users
def display_users():

    print("\n=== User List ===")

    for user in users:

        print("Name:", user["name"])
        print("Age:", user["age"])

        print("Skills:")

        for skill in user["skills"]:
            print("-", skill)

        print("----------------")


# Function to count users
def count_users():

    return len(users)


# Create users
create_user(
    "Visal",
    22,
    ["Python", "Java", "SQL"]
)

create_user(
    "Dara",
    24,
    ["Kotlin", "Android", "Firebase"]
)


# Display users
display_users()

print("Total users:", count_users())