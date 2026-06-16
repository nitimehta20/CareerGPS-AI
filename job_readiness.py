def job_readiness(score):

    if score >= 80:
        return "🟢 Job Ready"

    elif score >= 50:
        return "🟡 Almost Ready"

    else:
        return "🔴 Need More Skills"