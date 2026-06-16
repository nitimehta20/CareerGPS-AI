def recommend_jobs(career):

    jobs = {
        "📊 Data Analyst": [
            "Junior Data Analyst",
            "Business Analyst",
            "Reporting Analyst",
            "Power BI Developer"
        ],

        "🤖 Data Scientist": [
            "Data Scientist",
            "Machine Learning Engineer",
            "AI Engineer",
            "Research Analyst"
        ],

        "📈 Business Analyst": [
            "Business Analyst",
            "Process Analyst",
            "Operations Analyst",
            "Strategy Analyst"
        ],

        "🎯 Data Analytics Beginner": [
            "Data Analyst Intern",
            "MIS Executive",
            "Excel Analyst",
            "Junior Analyst"
        ]
    }

    return jobs.get(career, [])

    missing_skills = []

    for skill in required_skills:

        if skill not in skills:
            missing_skills.append(skill)

    return missing_skills