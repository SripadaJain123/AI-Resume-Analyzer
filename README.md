# 📄 AI Resume Analyzer

An AI-powered Resume Analyzer built using **Streamlit** and **Google Gemini AI** that evaluates resumes according to job descriptions, calculates ATS match scores, identifies missing skills, and provides resume improvement suggestions.

---

# 🚀 Project Overview

The AI Resume Analyzer helps users improve their resumes by comparing them with job descriptions using Generative AI. The system extracts text from uploaded PDF resumes and analyzes the content intelligently using Google Gemini AI.

---

# 🎯 Objective

The main objective of this project is to develop an intelligent AI-based Resume Analyzer capable of evaluating resumes according to job descriptions using Google Gemini AI.

The project aims to:

- Automate resume screening
- Improve ATS compatibility
- Help users optimize resumes
- Identify missing skills
- Demonstrate AI integration in recruitment systems



# ✨ Features

- 📄 Upload Resume in PDF Format
- 🤖 AI-Powered Resume Analysis
- 📊 ATS Match Score Calculation
- 🛠️ Missing Skills Detection
- 💡 Resume Improvement Suggestions
- 📝 Final Feedback Generation
- ⚡ Simple and Interactive Streamlit UI

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| Streamlit | Web Application Framework |
| Google Gemini AI | AI Model for Resume Analysis |
| PyPDF | PDF Text Extraction |
| Generative AI | Intelligent Response Generation |

---

# 📂 Project Structure

```bash
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── .env
├── sample.pdf
└── README.md
```

---

# ⚙️ Installation Guide

## Step 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/AI-Resume-Analyzer.git
```

---

## Step 2️⃣ Navigate to the Project Directory

```bash
cd AI-Resume-Analyzer
```

---

## Step 3️⃣ Create Virtual Environment

### Windows

```bash
python -m venv venv
```

### Activate Virtual Environment

```bash
venv\Scripts\activate
```

---

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Required Libraries

```bash
pip install -r requirements.txt
```

---

# 📌 Required Dependencies

```txt
streamlit
pypdf
google-generativeai
```

---

# 🔑 Configure Google Gemini API Key

## Step 1️⃣ Create `.env` File

Create a file named `.env` inside the project folder.

---

## Step 2️⃣ Add Your API Key

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## Step 3️⃣ Get API Key

Generate your API key from:

https://aistudio.google.com/app/apikey

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🧠 How the System Works

## Step 1️⃣ Upload Resume

The user uploads a resume in PDF format.

↓

## Step 2️⃣ Extract Resume Text

The system extracts text from the PDF using PyPDF.

↓

## Step 3️⃣ Enter Job Description

The user pastes the desired job description.

↓

## Step 4️⃣ AI Analysis

Google Gemini AI analyzes the resume according to the job description.

↓

## Step 5️⃣ Generate ATS Score

The system calculates the ATS compatibility score.

↓

## Step 6️⃣ Identify Missing Skills

The AI detects missing technical and soft skills.

↓

## Step 7️⃣ Provide Suggestions

The system provides improvement suggestions and final feedback.

---

# 🖼️ Workflow Diagram

```text
Resume Upload
      ↓
PDF Text Extraction
      ↓
Job Description Input
      ↓
Google Gemini AI Analysis
      ↓
ATS Match Score
      ↓
Missing Skills Detection
      ↓
Suggestions & Final Feedback
```

---

# 📸 Application Demo

Add screenshots of your application here.

Example:

```bash
screenshots/homepage.png
```

---

# 📚 Example Analysis

The AI Resume Analyzer provides:

- ATS Match Percentage
- Missing Keywords
- Skill Gap Analysis
- Resume Optimization Tips
- Final Hiring Readiness Feedback

---

---

# ✅ Conclusion

The AI Resume Analyzer successfully demonstrates how Artificial Intelligence and Generative AI can automate resume evaluation and job matching processes. By integrating Streamlit and Google Gemini AI, the system provides intelligent feedback, ATS scoring, and personalized suggestions for improving resumes.

This project showcases the practical implementation of AI in recruitment systems and serves as a strong foundation for advanced hiring and career guidance applications.

---

# 🔮 Future Enhancements

- Multiple Resume Comparison
- Resume Ranking System
- Job Recommendation Feature
- Downloadable PDF Reports
- Authentication System
- Better UI/UX Design
- Cloud Deployment
- Resume Keyword Optimization

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit changes
4. Push changes
5. Create Pull Request

---

# 📄 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

### Sripada Jain

---

# ⭐ Support

If you found this project useful, please give it a ⭐ on GitHub.
