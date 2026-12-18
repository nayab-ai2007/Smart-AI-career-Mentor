
  import streamlit as st

st.set_page_config(page_title="Smart AI Career Mentor", page_icon="🚀")

st.title("🚀 Smart AI Career & Study Mentor")
st.write("Get a personalized AI career path and study roadmap based on your skills, interests, and daily schedule!")

name = st.text_input("What is your name?", "Nayab")
interest = st.selectbox(
    "What do you enjoy the most?",
    [
        "Data & Numbers (Data Analyst)",
        "AI & Coding (Machine Learning Engineer)",
        "Web & Apps (Python Developer)",
    ],
)
hours = st.slider("How many hours can you study/practice daily?", 1, 8, 2)

# Calculate realistic timeline (assuming ~240 total focused hours to get job-ready)
total_target_hours = 240
estimated_months = max(1, round(total_target_hours / (hours * 30)))

if st.button("Generate My Career Roadmap ✨"):
    clean_name = name.strip() if name.strip() else "Learner"
    
    st.success(
        f"Great job, {clean_name}! Studying **{hours} hour(s) daily** (~{hours * 30} hrs/month) "
        f"can make you job-ready in about **{estimated_months} month(s)**."
    )

    if "Data Analyst" in interest:
        role = "Data Analyst"
        icon = "📊"
        steps = [
            "Phase 1 (Foundations): Python Basics, Excel, and SQL",
            "Phase 2 (Data Wrangling): Pandas, NumPy, and Data Cleaning",
            "Phase 3 (Visualization & Portfolio): Power BI / Matplotlib for Charts & Live Projects",
        ]
    elif "Machine Learning" in interest:
        role = "AI / ML Engineer"
        icon = "🤖"
        steps = [
            "Phase 1 (Foundations): Python, Pandas, and Basic Math/Stats",
            "Phase 2 (Core ML): Scikit-Learn (Regression, Classification, Model Evaluation)",
            "Phase 3 (Deployment & Portfolio): Building AI Apps on Streamlit and GitHub Portfolio",
        ]
    else:
        role = "Python App Developer"
        icon = "💻"
        steps = [
            "Phase 1 (Foundations): Python Functions, Loops, OOP, and REST APIs",
            "Phase 2 (Web Frameworks): Building Web Apps with Streamlit and FastAPI",
            "Phase 3 (Production & Portfolio): Database Connection and Cloud Deployment",
        ]

    st.subheader(f"{icon} Roadmap: {role}")
    for i, step in enumerate(steps, start=1):
        st.write(f"{i}. **{step}**")

    # Prepare downloadable text file
    roadmap_text = (
        f"PERSONALIZED CAREER ROADMAP FOR {clean_name.upper()}\n"
        f"{'=' * 45}\n"
        f"Target Role: {role}\n"
        f"Daily Commitment: {hours} hour(s)/day\n"
        f"Estimated Job-Ready Timeline: ~{estimated_months} month(s)\n\n"
        f"STUDY PLAN:\n"
        + "\n".join(f"{i}. {step}" for i, step in enumerate(steps, start=1))
    )

    st.download_button(
        label="📥 Download My Roadmap (.txt)",
        data=roadmap_text,
        file_name=f"{clean_name.lower().replace(' ', '_')}_career_roadmap.txt",
        mime="text/plain",
    )

