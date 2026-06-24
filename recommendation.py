# AI Recommendation Logic Project

courses = {
    "Python Programming": [
        "coding",
        "python",
        "technology",
        "programming"
    ],

    "Machine Learning": [
        "ai",
        "data",
        "technology",
        "machine learning"
    ],

    "Data Science": [
        "data",
        "statistics",
        "python",
        "analytics"
    ],

    "Web Development": [
        "html",
        "css",
        "javascript",
        "coding"
    ],

    "Artificial Intelligence": [
        "ai",
        "technology",
        "deep learning"
    ],

    "Cyber Security": [
        "security",
        "network",
        "technology"
    ],

    "Cloud Computing": [
        "cloud",
        "aws",
        "technology"
    ]
}

print("=" * 50)
print("AI COURSE RECOMMENDATION SYSTEM")
print("=" * 50)

user_input = input(
    "\nEnter your interests separated by commas:\n"
)

user_preferences = [
    interest.strip().lower()
    for interest in user_input.split(",")
]

recommendations = []

for course, tags in courses.items():

    score = 0

    for preference in user_preferences:

        if preference in tags:
            score += 1

    recommendations.append((course, score))

recommendations.sort(
    key=lambda x: x[1],
    reverse=True
)

print("\nRecommended Courses")
print("-" * 30)

found = False

for course, score in recommendations:

    if score > 0:
        print(f"{course} --> Match Score: {score}")
        found = True

if not found:
    print("No suitable recommendation found.")

print("\nThank You!")