# Practical 14: Course Advisory System

COURSES = {
    "Machine Learning": {"ai", "maths", "python"},
    "Web Development": {"web", "design", "javascript"},
    "Cyber Security": {"networking", "security", "linux"},
    "Data Analytics": {"maths", "statistics", "python"},
}


def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in COURSES.items()}
    return sorted((c for c in scores if scores[c]), key=lambda c: -scores[c])


for interests in ({"python", "maths", "ai"}, {"design", "web"}, {"music"}):
    print(sorted(interests), "->", recommend(interests) or "No matching elective")
