import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader

# Configure Gemini API
genai.configure(api_key="AIzaSyBqypvau0FIqpnbETRxQR0o4AYWrY2Hva8")

# Load Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Streamlit UI
st.title("📄 AI Resume Analyzer")

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type="pdf"
)

# Job Description
job_description = st.text_area(
    "Paste Job Description"
)

if uploaded_file is not None:

    # Read PDF
    pdf_reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in pdf_reader.pages:
        resume_text += page.extract_text()

    st.success("Resume Uploaded Successfully!")

    if job_description:

        # Prompt
        prompt = f"""
        You are an ATS Resume Analyzer.

        Analyze this resume according to the job description.

        Resume:
        {resume_text}

        Job Description:
        {job_description}

        Give:
        1. ATS Match Score
        2. Missing Skills
        3. Resume Improvement Suggestions
        4. Final Feedback
        """

        # Generate Response
        response = model.generate_content(prompt)

        st.subheader("Analysis Result")
        st.write(response.text)