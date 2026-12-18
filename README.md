# 🎙️ AI Interviewer
### AI-Powered Interview Preparation & Evaluation Platform

An intelligent interview preparation platform that helps candidates practice real-world interviews through personalized AI-generated questions, interactive video interviews, and automated performance evaluation.

---

## 🚀 Project Overview

AI Interviewer is a Python-based web application built with Streamlit and powered by Large Language Models (LLMs).

The platform analyzes a candidate's resume and selected job role to generate personalized interview questions. Candidates can practice using text-based interviews or an AI-powered video interviewer.

After completing the interview, the system evaluates responses and generates a performance scorecard with actionable feedback.

## ✨ Features

### 🔐 User Authentication
- User registration and login.
- Password hashing using bcrypt.
- MongoDB-based user account storage.

### 📄 Resume Analysis
- PDF resume upload.
- Automatic text extraction.
- Identification of candidate skills, projects, and experience.

### 🤖 AI-Powered Question Generation
- Personalized questions based on resume content.
- Job-role-specific interview questions.
- LLM-powered question generation using Groq.

### 🎥 Interactive AI Video Interview
- AI video interviewer integration.
- Beyond Presence avatar integration.
- Interactive interview experience.

### 💬 Text-Based Interview
- Answer interview questions through text.
- Practice interview responses at your own pace.

### 📊 AI Performance Evaluation
- Individual answer scoring (0–10).
- Overall interview score (0–100).
- Resume-to-job-role fit score.
- Missing skills identification.
- Personalized improvement suggestions.
- Project recommendations.

## 🛠️ Technology Stack

| Technology | Application |
|---|---|
| Python | Core application development |
| Streamlit | Frontend and user interface |
| Groq API | LLM integration |
| GPT-OSS-120B | AI question generation and evaluation |
| Beyond Presence | AI video avatar |
| MongoDB | User account database |
| PyMongo | MongoDB connectivity |
| bcrypt | Password hashing |
| PyPDF | Resume PDF extraction |
| Requests | API communication |
| python-dotenv | Environment configuration |
| Git & GitHub | Version control |

## 🏗️ Project Structure

```text
AI-Interviewer/
│
├── app.py
├── auth.py
├── auth_ui.py
├── ai_helpers.py
├── avatar.py
├── utils.py
├── landing.py
│
├── .streamlit/
│   └── config.toml
│
├── .env.example
├── .gitignore
├── PRD.md
├── requirements.txt
└── README.md
```

### Main Modules

| File | Responsibility |
|---|---|
| app.py | Main application and interview workflow |
| auth.py | Authentication and database operations |
| auth_ui.py | Login and registration interface |
| ai_helpers.py | AI question generation and evaluation |
| avatar.py | Beyond Presence API integration |
| utils.py | Resume processing and utility functions |
| landing.py | Landing page |

## 🔄 Application Workflow

1. User creates an account or signs in.
2. Candidate enters their name and target job role.
3. Candidate uploads a PDF resume.
4. Resume content is extracted and processed.
5. Groq generates personalized interview questions.
6. Candidate selects text or video interview mode.
7. Candidate completes the interview.
8. AI evaluates the responses.
9. The application generates a detailed performance scorecard.

## 🧠 AI Evaluation System

The evaluation system provides:

- Answer-level scores.
- Overall interview performance.
- Resume relevance analysis.
- Missing technical skills.
- Personalized feedback.
- Suggested project ideas.

The application uses an LLM-based evaluation workflow to analyze interview responses.

## ⚙️ Installation Guide

### 1. Clone the repository

```bash
git clone https://github.com/Manoj-jr007/AI-Interviewer.git
cd AI-Interviewer
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate on Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
BEY_API_KEY=your_beyond_presence_api_key

MONGODB_URI=mongodb://localhost:27017/
MONGODB_DATABASE=ai_interviewer
```

Replace the example values with your own credentials.

### 5. Start MongoDB

Ensure MongoDB is running and accessible using the configured connection URI.

### 6. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## 🔒 Security

- Password hashing using bcrypt.
- API credentials stored in environment variables.
- Sensitive configuration excluded through `.gitignore`.
- MongoDB-based account management.

Never commit API keys, database passwords, or `.env` files.

## 🔮 Future Enhancements

- Interview history and user dashboard.
- Advanced resume-job matching.
- More interview difficulty levels.
- Detailed performance analytics.
- Multiple AI interviewer personalities.
- Cloud database integration.
- Production deployment.

## 👨‍💻 Developer

**GitHub:** [Manoj-jr007](https://github.com/Manoj-jr007)

**Project:** [AI Interviewer](https://github.com/Manoj-jr007/AI-Interviewer)

---

⭐ If you find this project useful, consider giving it a star!
