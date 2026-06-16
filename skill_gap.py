def get_skill_gap(career, skills):

    requirements = {
        "📊 Data Analyst": [
            "Python",
            "SQL",
            "Excel",
            "Power BI",
            "Statistics"
        ],

        "🤖 Data Scientist": [
            "Python",
            "SQL",
            "Machine Learning",
            "Statistics",
            "Deep Learning"
        ],

        "📈 Business Analyst": [
            "Excel",
            "SQL",
            "Power BI",
            "Communication"
        ]
    }

    required = requirements.get(career, [])

    missing = []

    for skill in required:
        if skill not in skills:
            missing.append(skill)

    return missing