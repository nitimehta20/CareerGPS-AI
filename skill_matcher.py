def detect_skills(text):

    skills = [
        "Python",
        "SQL",
        "Excel",
        "Power BI",
        "Tableau",
        "Machine Learning",
        "Statistics",
        "Pandas",
        "NumPy",
        "R"
    ]

    found_skills = []

    for skill in skills:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    return found_skills