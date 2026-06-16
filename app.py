import streamlit as st
import pandas as pd
import plotly.express as px

from resume_parser import extract_text
from skill_matcher import detect_skills
from resume_score import calculate_resume_score
from career_predictor import predict_career
from roadmap import generate_roadmap
from job_readiness import job_readiness
from report_generator import generate_report
from skill_gap import get_skill_gap

st.set_page_config(
    page_title="CareerGPS AI",
    page_icon="🚀",
    layout="wide"
)

# ==========================
# SIDEBAR
# ==========================

st.sidebar.title("🚀 CareerGPS AI")

st.sidebar.info("""
Career Guidance Platform

#Features:
✅ Resume Analysis
✅ Career Prediction
✅ Learning Roadmap
✅ Skill Gap Analysis
✅ Career Report
""")

# ==========================
# MAIN PAGE
# ==========================

st.title("🚀 CareerGPS AI")
st.subheader("Your Personal Career Guidance Platform")

name = st.text_input("Enter your name")

if name:
    st.success(f"Welcome {name}! CareerGPS AI is ready.")

st.divider()

uploaded_file = st.file_uploader(
    "📄 Upload Your Resume",
    type=["pdf"]
)

if uploaded_file:

    st.success("Resume uploaded successfully!")

    # Resume Parsing
    text = extract_text(uploaded_file)

    # Skill Detection
    skills = detect_skills(text)

    # Resume Score
    score = calculate_resume_score(skills)

    # Career Recommendation
    career = predict_career(skills)

    # Roadmap
    roadmap = generate_roadmap(career)

    # Skill Gap
    missing_skills = get_skill_gap(career, skills)

    # Job Readiness
    readiness = job_readiness(score)

    # ==========================
    # DASHBOARD METRICS
    # ==========================

    st.subheader("📊 Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Resume Score", f"{score}/100")

    with col2:
        st.metric("Skills Found", len(skills))

    with col3:
        st.metric("Missing Skills", len(missing_skills))

    st.progress(score / 100)

    # ==========================
    # DETECTED SKILLS
    # ==========================

    st.subheader("🧠 Detected Skills")

    if skills:
        for skill in skills:
            st.success(skill)
    else:
        st.warning("No known skills detected.")

    # ==========================
    # JOB READINESS
    # ==========================

    st.subheader("🚦 Job Readiness")

    st.success(readiness)

    # ==========================
    # CAREER RECOMMENDATION
    # ==========================

    st.subheader("🎯 Recommended Career")

    st.success(career)

    # ==========================
    # SKILL GAP ANALYSIS
    # ==========================

    st.subheader("🎯 Skill Gap Analysis")

    if missing_skills:

        for skill in missing_skills:
            st.error(f"Missing: {skill}")

    else:

        st.success("No skill gaps detected!")

    # ==========================
    # LEARNING ROADMAP
    # ==========================

    st.subheader("🛣️ Learning Roadmap")

    for step in roadmap:
        st.info(step)

    # ==========================
    # ANALYTICS
    # ==========================

    st.subheader("📈 Skills Analytics")

    chart_data = pd.DataFrame({
        "Category": [
            "Detected Skills",
            "Missing Skills"
        ],
        "Count": [
            len(skills),
            len(missing_skills)
        ]
    })

    fig = px.pie(
        chart_data,
        names="Category",
        values="Count",
        title="Skill Analysis"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # ==========================
    # REPORT DOWNLOAD
    # ==========================

    st.subheader("📄 Download Career Report")

    report = generate_report(
        name,
        career,
        score,
        skills
    )

    st.download_button(
        label="⬇ Download Report",
        data=report,
        file_name="CareerGPS_Report.txt",
        mime="text/plain"
    )

    # ==========================
    # RESUME TEXT
    # ==========================

    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        text,
        height=300
    )

# ==========================
# ABOUT
# ==========================

st.divider()

st.subheader("ℹ️ About")

st.write("""
CareerGPS AI helps students analyze resumes,
identify missing skills, discover suitable careers,
and create personalized learning roadmaps.
""")