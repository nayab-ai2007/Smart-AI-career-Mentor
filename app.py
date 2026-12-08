import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

print("==========================================")
print("🤖 SMART AI CAREER & STUDY MENTOR SYSTEM")
print("==========================================\n")

# 1. Pandas & Data Cleaning
raw_data = pd.DataFrame({
    "Practice_Hours": [1.0, None, 1.5, 2.0, 3.0, 3.5, 4.0, 5.0],
    "Projects_Built":list((0,1, 1,2,3,4,4,5)),
  
    "Job_Ready": [0, 0, 0, 0, 1, 1, 1, 1]
})
raw_data["Practice_Hours"] = raw_data["Practice_Hours"].fillna(raw_data["Practice_Hours"].mean())

X = raw_data.drop("Job_Ready", axis=1).values
y = raw_data["Job_Ready"].values

# 2. Train-Test Split & Random Forest AI
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
career_ai = RandomForestClassifier(n_estimators=100, random_state=42)
career_ai.fit(X_train, y_train)

acc = accuracy_score(y_test, career_ai.predict(X_test)) * 100
print(f"📊 AI Model Trained! Accuracy: {acc}%")

# 3. Model Deployment (Save & Load)
joblib.dump(career_ai, "nayab_career_ai.pkl")
deployed_ai = joblib.load("nayab_career_ai.pkl")

# 4. RAG Knowledge Base
study_notes = [
    "Python aur Pandas ki daily 2 ghante practice karne se data skills strong hoti hain.",
    "Random Forest aur Neural Networks seekh kar kam se kam 3 real projects banayein.",
    "RAG aur LLM APIs aajkal AI Engineer jobs ke liye sabse zaroori skills hain.",
    "Apne saare Python projects ko GitHub aur Resume mein zaroor add karein."
]

# 5. User Interaction
hours = float(input("1. Aap roz kitne ghante AI practice karti hain? (jaise 3): "))
projects = int(input("2. Aapne ab tak kitne projects banaye hain? (jaise 4): "))

prediction = deployed_ai.predict([[hours, projects]]).item()

if prediction == 1:
    print("🚀 Mubarak ho! Aap ek JOB-READY AI ENGINEER hain!")
else:
    print("📚 Abhi thodi aur practice aur projects ki zaroorat hai!")

topic = input("\n3. Aapko kis topic par AI tip chahiye? (python / projects / rag / resume): ")
vec = TfidfVectorizer()
all_vecs = vec.fit_transform(study_notes + [topic])
best_match = cosine_similarity(all_vecs[-1], all_vecs[:-1]).flatten().argmax()

print("💡 RAG AI Study Tip:", study_notes[best_match])
  
