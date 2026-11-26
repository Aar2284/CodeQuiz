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

### Teacher Side (`ScreenShots/TeacherSide/`)

| Functionality | Preview |
| :--- | :---: |
| **Teacher Dashboard**<br>Overview of created quizzes, total questions, student attempts, quick actions, and performance chart. | ![Teacher Dashboard](ScreenShots/TeacherSide/Teacher%20Dashboard.png) |
| **Create Quiz**<br>Configure quiz title, description, time limit, negative marking, and publish status. | ![Teacher Create Quiz](ScreenShots/TeacherSide/Teacher%20Create%20Quiz.png) |
| **Student Analytics**<br>Filterable leaderboard, quiz average comparisons, and top-performing student charts. | ![Student Analytics](ScreenShots/TeacherSide/Student%20Analytics.png) |

### Student Side (`ScreenShots/StudentSide/`)

| Functionality | Preview |
| :--- | :---: |
| **Student Dashboard**<br>Personal stats, join-by-code input, score breakdown, and recent performance chart. | ![Student Dashboard](ScreenShots/StudentSide/Student%20Dashboard.png) |
| **Available Quizzes**<br>Browse all published quizzes ready to start. | ![Available Quizzes](ScreenShots/StudentSide/Available%20Quizzes.png) |
| **Quiz Attempt**<br>Timed assessment view with question cards and auto-submit countdown timer. | ![Quiz Attempt](ScreenShots/StudentSide/Quiz%20Attempt.png) |
| **After Quiz Result Pop-up**<br>Instant score, percentage, and rank modal shown upon submission. | ![After Quiz Result Pop-up](ScreenShots/StudentSide/After%20Quiz%20Result%20Pop-up.png) |
| **Attempted Quiz State**<br>Prevents duplicate attempts by marking completed quizzes as already attempted. | ![Attempted Quiz](ScreenShots/StudentSide/Attempted%20Quiz.png) |
| **Attempted Quiz History**<br>Full history of completed quizzes with marks, percentages, and ranks. | ![Attempted Quiz History](ScreenShots/StudentSide/Attempted%20Quiz%20History.png) |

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
├── ScreenShots/       # TeacherSide & StudentSide UI screenshots
├── .env.example       # Sample environment variables
├── requirements.txt   # Python dependencies
├── start.ps1          # Windows PowerShell setup & launch script
├── START PROJECT.bat  # Windows batch launcher for start.ps1
└── manage.py
```

## 🚀 How to Run Locally

> **Prerequisites:** Make sure **Python 3.x**, **pip**, and **Git** are installed and available on your `PATH`.

### ⚡ Option 1: One-Click Quick Start (Windows)

Ideal if you want everything installed, migrated, and launched automatically:

1. Clone the repository and open the folder:
   ```powershell
   git clone https://github.com/Aar2284/CodeQuiz.git
   cd CodeQuiz
   ```
2. Double-click **[START PROJECT.bat](START%20PROJECT.bat)** *(or run `.\start.ps1` in PowerShell)*.
   - Automatically installs packages from `requirements.txt`, runs `manage.py migrate`, and launches the server.
3. Open **http://127.0.0.1:8000/** in your browser.

---

### 🛠️ Option 2: Manual Setup (All Platforms)

#### 1. Clone & Enter the Project
```bash
git clone https://github.com/Aar2284/CodeQuiz.git
cd CodeQuiz
```

#### 2. Create & Activate a Virtual Environment
<details open>
<summary><strong>Windows (PowerShell / CMD)</strong></summary>

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1   # PowerShell (or: venv\Scripts\activate.bat in CMD)
```
</details>

<details>
<summary><strong>macOS / Linux</strong></summary>

```bash
python3 -m venv venv
source venv/bin/activate
```
</details>

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4. Set Up Environment Variables *(Optional for local dev)*
Copy `.env.example` to `.env` and customize `SECRET_KEY`, `DEBUG`, or `ALLOWED_HOSTS` if needed:
- **Windows (PowerShell):** `Copy-Item .env.example .env`
- **macOS / Linux:** `cp .env.example .env`

#### 5. Initialize Database & Run Server
```bash
python manage.py migrate
python manage.py createsuperuser   # Optional: creates an admin account for /admin/
python manage.py runserver
```

---

### 🌐 Useful Local URLs

| Page | URL |
| :--- | :--- |
| **Home / Login** | http://127.0.0.1:8000/login/ |
| **Create Account** | http://127.0.0.1:8000/register/ |
| **Django Admin** | http://127.0.0.1:8000/admin/ |

## 🤝 Contributing
Contributions, issues, and feature requests are welcome!

## 📝 License
This project is open-source and available under the MIT License.
