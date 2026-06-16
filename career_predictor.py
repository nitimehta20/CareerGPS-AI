def predict_career(skills):

    skills = [skill.lower() for skill in skills]

    if (
        "python" in skills and
        "sql" in skills and
        "power bi" in skills
    ):
        return "📊 Data Analyst"

    elif (
        "python" in skills and
        "machine learning" in skills and
        "statistics" in skills
    ):
        return "🤖 Data Scientist"

    elif (
        "sql" in skills and
        "excel" in skills
    ):
        return "📈 Business Analyst"

    else:
        return "🎯 Data Analytics Beginner"