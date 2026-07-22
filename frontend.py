import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Resume Screener", page_icon="📄", layout="wide")

st.title("📄 AI Resume Screener & Matcher")
st.markdown("Upload resumes and rank them against your job descriptions in real time.")

# Sidebar for Job Descriptions
st.sidebar.header("1. Job Description")
job_title = st.sidebar.text_input("Job Title", "Backend Developer")
job_text = st.sidebar.text_area("Job Requirements", "Python, FastAPI, SQL, Docker...")

if st.sidebar.button("Save Job Description"):
    res = requests.post(f"{API_URL}/job-description", json={"title": job_title, "text": job_text})
    if res.status_code == 200:
        st.sidebar.success(f"Saved! Job ID: {res.json()['id']}")

# Main area for Uploads
st.header("2. Candidate Upload")
uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=["pdf", "docx"])

if uploaded_file and st.button("Analyze Resume"):
    files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
    res = requests.post(f"{API_URL}/upload-resume", files=files)
    if res.status_code == 200:
        data = res.json()
        st.success(f"Parsed `{data['filename']}` successfully!")
        st.write("**Extracted Skills:**", ", ".join(data['extracted_skills']))

# Scoring Section
st.header("3. Match & Rank Candidates")
col1, col2 = st.columns(2)
with col1:
    resume_id = st.number_input("Resume ID", min_value=1, step=1)
with col2:
    job_id = st.number_input("Job ID", min_value=1, step=1)

if st.button("Score Match"):
    res = requests.post(f"{API_URL}/score/{resume_id}/{job_id}")
    if res.status_code == 200:
        data = res.json()
        st.metric(label="Match Score", value=f"{data['match_percentage']}%")
        st.write("✅ **Matched Skills:**", ", ".join(data['matched_skills']))
        st.write("❌ **Missing Skills:**", ", ".join(data['missing_skills']))