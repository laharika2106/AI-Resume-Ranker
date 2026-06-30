# 🤖 TalentMatch AI - Intelligent Resume Screening & Candidate Ranking

## 📌 Project Overview

TalentMatch AI is a Flask-based web application that helps recruiters screen multiple resumes automatically by comparing candidate skills with a job description.

The application extracts skills from uploaded PDF resumes, matches them with the required job skills using a weighted scoring algorithm, ranks candidates, and generates a professional Excel report.

---

# 🚀 Features

- 📄 Upload multiple PDF resumes
- 🧠 Automatic skill extraction
- ⚖️ Weighted skill matching algorithm
- 🏆 Candidate ranking based on matching score
- 📊 Dashboard showing:
  - Total Candidates
  - Highest Score
  - Average Score
  - Best Candidate
- 📥 Download ranked candidates as an Excel report
- 🎨 Modern and responsive user interface

---

# 💻 Tech Stack

### Frontend
- HTML5
- CSS3

### Backend
- Python
- Flask

### Libraries
- Pandas
- PyPDF2
- OpenPyXL

---

# 📂 Project Structure

```
AI-Resume-Ranker/
│
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
├── static/
│   └── style.css
├── uploads/
└── output/
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/laharika2106/AI-Resume-Ranker.git
```

Move into the project

```bash
cd AI-Resume-Ranker
```

Create virtual environment

```bash
python -m venv venv
```

Activate virtual environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

# 📖 How It Works

1. Enter the Job Description.
2. Upload one or more PDF resumes.
3. The application extracts text from each resume.
4. Skills are identified using a predefined skill dictionary.
5. Candidate skills are compared with required job skills.
6. A weighted score is calculated.
7. Candidates are ranked based on the score.
8. Results are displayed in the dashboard.
9. Download the Excel report.

---

# 📊 Output

The application displays:

- Candidate Ranking
- Skills Found
- Matching Skills
- Skill Match Percentage
- Overall Score

It also generates a formatted Excel report.

---

# 🎯 Future Improvements

- Resume parsing using NLP
- AI-powered semantic similarity using LLMs
- Candidate recommendation summaries
- Resume keyword highlighting
- Recruiter login system
- Job description management
- Email notifications
- Cloud deployment

---

# 👨‍💻 Author

**Rayudu Laharika**

---

This project is created for educational purposes and Hack2Skill submission.
