# CodeQuiz (Coding MCQ) — Web-Based Assessment System

![Django](https://img.shields.io/badge/django-%23092E20.svg?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)
![SQLite](https://img.shields.io/badge/sqlite-%2307405e.svg?style=for-the-badge&logo=sqlite&logoColor=white)

A full-stack online quiz and assessment platform built with Django. **CodeQuiz** enables teachers to create timed, code-accessible quizzes and analyze student performance, while students can join assessments, view instant results, and track their progress.

## ✨ Features

* **Role-Based Access Control (RBAC):** Separate registration, authentication, and dedicated dashboards for **Teachers** and **Students**, plus Django Admin support.
* **Quiz Creation & Join Codes:** Teachers can create quizzes with configurable time limits, negative marking, publish status, and auto-generated 6-character join codes, and add multiple-choice questions and options.
* **Timed Quiz Interface:** Students can browse published quizzes or join directly via quiz code, complete assessments with a live auto-submitting countdown timer, and are prevented from duplicate attempts.
* **Automated Grading & Ranking:** Instant scoring on submission (respecting negative marking, clamped at `0`) with automatic per-quiz leaderboard ranking.
* **Analytics & PDF Reports:**
  * Interactive Chart.js dashboards for teachers (`analytics` app) with per-quiz filtering, top attempts, and consistent top performers.
  * User analytics summary (`/analytics/`) with Matplotlib performance and pass/fail charts.
  * Downloadable PDF result summaries (`/download-results/`) generated with ReportLab.

## 📸 Screenshots

### Teacher Dashboard
![Teacher Dashboard](ScreenShots/teacher_dashboard.png)

### Create Quiz Interface
![Create Quiz](ScreenShots/teacher_create_quiz.png)

### Student Dashboard
![Student Dashboard](ScreenShots/student_dashboard.png)

### Analytics Dashboard
![Analytics Dashboard](ScreenShots/teacher_analytics.png)

## 🛠️ Tech Stack

* **Backend:** Python 3, Django (`Django>=3.2`)
* **Database:** SQLite (`db.sqlite3` for local development)
* **Frontend:** HTML, CSS, JavaScript (Django Templates, Bootstrap 5, Bootstrap Icons)
* **Charts & Exports:** Chart.js, Matplotlib, ReportLab
* **Environment Config:** `python-dotenv` (`.env` / `.env.example`)

## 📁 Project Structure

```text
CodeQuiz/
├── accounts/          # Custom User model (teacher/student roles), auth, dashboards, analytics view
├── analytics/         # Teacher analytics dashboard and metrics
├── quiz/              # Quiz, Question, Option, Attempt models, quiz taking, PDF export
├── quizz/             # Django project settings, root URL routing, WSGI/ASGI
├── reports/           # Scaffolded reporting app
├── templates/         # Dark-themed Django HTML templates
├── ScreenShots/       # UI screenshots
├── .env.example       # Sample environment variables
├── requirements.txt   # Python dependencies
├── start.ps1          # Windows PowerShell setup & launch script
├── START PROJECT.bat  # Windows batch launcher for start.ps1
└── manage.py
```

## 🚀 How to Run Locally

### Prerequisites
* Python 3.x installed and available on `PATH`
* `pip` (Python package manager)

### Option 1: Quick Start (Windows)
Run [START PROJECT.bat](START%20PROJECT.bat) (or execute `.\start.ps1` in PowerShell) to install dependencies from `requirements.txt`, run migrations, and start the development server.

### Option 2: Manual Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Aar2284/CodeQuiz.git
   cd CodeQuiz
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   # On Windows (PowerShell):
   Copy-Item .env.example .env
   # On macOS/Linux:
   cp .env.example .env
   ```
   Update `SECRET_KEY`, `DEBUG`, and `ALLOWED_HOSTS` in `.env` as needed.

5. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional, for `/admin/`):**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

8. **Open the application:**
   Navigate to `http://127.0.0.1:8000/` in your browser.

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📝 License
This project is open-source and available under the MIT License.
