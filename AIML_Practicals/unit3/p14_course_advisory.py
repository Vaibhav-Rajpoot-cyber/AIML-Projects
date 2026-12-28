COURSES = {
    "Machine Learning": {"topics": {"ai", "data", "maths"}, "skills": {"python", "statistics"}},
    "Deep Learning": {"topics": {"ai", "vision", "data"}, "skills": {"python", "maths"}},
    "Web Development": {"topics": {"web", "design", "software"}, "skills": {"javascript", "html"}},
    "Cloud Computing": {"topics": {"systems", "software", "networks"}, "skills": {"linux", "networking"}},
    "Cyber Security": {"topics": {"security", "networks", "systems"}, "skills": {"networking", "linux"}},
    "Data Visualisation": {"topics": {"data", "design"}, "skills": {"python", "statistics"}},
    "Robotics": {"topics": {"ai", "hardware", "vision"}, "skills": {"python", "electronics"}},
    "Mobile App Development": {"topics": {"software", "design"}, "skills": {"java", "javascript"}},
}


def score_course(course, interests, skills):
    topic_match = interests & course["topics"]
    skill_match = skills & course["skills"]
    missing = course["skills"] - skills
    score = 2 * len(topic_match) + len(skill_match)
    return score, topic_match, skill_match, missing


def recommend(interests, skills, top=3):
    interests = {i.lower() for i in interests}
    skills = {s.lower() for s in skills}
    ranked = []
    for name, course in COURSES.items():
        score, topics, matched, missing = score_course(course, interests, skills)
        if topics:
            ranked.append((score, name, topics, matched, missing))
    ranked.sort(key=lambda item: (-item[0], item[1]))
    return ranked[:top]


def show(student, interests, skills):
    print(f"Student: {student}")
    print(f"  Interests: {sorted(interests)}")
    print(f"  Skills: {sorted(skills)}")
    results = recommend(interests, skills)
    if not results:
        print("  No matching electives found")
        return
    for rank, (score, name, topics, matched, missing) in enumerate(results, 1):
        line = f"  {rank}. {name} (score {score}) - matches interests {sorted(topics)}"
        if missing:
            line += f"; skills to build: {sorted(missing)}"
        else:
            line += "; all required skills present"
        print(line)
    print()


if __name__ == "__main__":
    show("Asha", {"ai", "data"}, {"python", "statistics", "maths"})
    show("Ravi", {"web", "design"}, {"javascript", "html"})
    show("Meera", {"networks", "security"}, {"linux"})
    show("Karan", {"astronomy"}, {"python"})
