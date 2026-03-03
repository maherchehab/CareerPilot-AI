import streamlit as st
from google import genai
import os

# 1. Page Config
st.set_page_config(page_title="CareerPilot AI", page_icon="🚀")
st.title("🚀 CareerPilot: Your AI Job Matcher")

# 2. Setup Gemini
if "GEMINI_API_KEY" not in os.environ:
    st.error("Please set your GEMINI_API_KEY in your Terminal!")
else:
    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

    # 3. Sidebar for Resume Upload
    st.sidebar.header("Step 1: Upload Data")
    uploaded_file = st.sidebar.file_saver = st.sidebar.file_uploader("Upload Resume (PDF)", type="pdf")

    # 4. Main Area
    job_text = st.text_area("Step 2: Paste Job Description (to avoid login blocks)", height=200)

    if st.button("Analyze Match"):
        if uploaded_file and job_text:
            with st.spinner("🧠 AI Brain is calculating..."):
                # Upload PDF to Gemini
                # Note: We save locally briefly because the API needs a path
                with open("temp_resume.pdf", "wb") as f:
                    f.write(uploaded_file.getbuffer())
                
                resume_upload = client.files.upload(file='temp_resume.pdf')

                prompt = f"Analyze this job: {job_text} against my resume. Give a Match %, Missing Skills, and a Cover Letter Tip."
                
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=[resume_upload, prompt]
                )

                st.success("Analysis Complete!")
                st.markdown(response.text)
        else:
            st.warning("Please upload a resume and paste a job description!")
