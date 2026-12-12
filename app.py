import streamlit as st

st.set_page_config(page_title="Smart AI Career Mentor", page_icon="🚀")

st.title("🚀 Smart AI Career & Study Mentor")
st.write("Apne skills aur interest ke hisaab se sahi AI Career path aur study roadmap paayein!")

name = st.text_input("Aapka Naam kya hai?", "Nayab")
interest = st.selectbox(
    "Aapko sabse zyada kya pasand hai?",
    ["Data & Numbers (Data Analyst)", "AI & Coding (Machine Learning Engineer)", "Web & Apps (Python Developer)"]
)
hours = st.slider("Roz kitne ghante padhai/practice kar sakte hain?", 1, 8, 2)

if st.button("Mera Career Roadmap Banayein ✨"):
    st.success(f"Shabaash {name}! Roz {hours} ghante dene se aap 3-4 mahine mein job-ready ban sakti hain.")
    
    if "Data Analyst" in interest:
        st.subheader("📊 Roadmap: Data Analyst")
        st.write("1. **Month 1:** Python Basics, Excel aur SQL")
        st.write("2. **Month 2:** Pandas, NumPy aur Data Cleaning")
        st.write("3. **Month 3:** Power BI / Matplotlib se Charts & Live Projects")
    elif "Machine Learning" in interest:
        st.subheader("🤖 Roadmap: AI / ML Engineer")
        st.write("1. **Month 1:** Python, Pandas aur Basic Math/Stats")
        st.write("2. **Month 2:** Scikit-Learn (Regression, Classification)")
        st.write("3. **Month 3:** Streamlit par AI Apps banana aur GitHub Portfolio")
    else:
        st.subheader("💻 Roadmap: Python App Developer")
        st.write("1. **Month 1:** Python Functions, Loops aur APIs")
        st.write("2. **Month 2:** Streamlit aur FastAPI se Web Apps")
        st.write("3. **Month 3:** Database connection aur Cloud Deployment")
        
  
