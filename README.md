<div align="center">

# ⚡ CodeQuiz · Coding MCQ

### *A Modern, Dark-Themed Assessment & Analytics Platform Built with Django*

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-3.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Default%20DB-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white)
![Chart.js](https://img.shields.io/badge/Chart.js-Analytics-FF6384?style=for-the-badge&logo=chartdotjs&logoColor=white)

<br>

**CodeQuiz** empowers teachers to build timed, code-protected quizzes and inspect live performance analytics, while giving students a distraction-free quiz interface with instant grading and global leaderboards.

<br>

[**✨ Features**](#-features) · [**🔄 Workflow**](#-platform-workflow) · [**📸 Screenshots**](#-screenshots) · [**🛠️ Tech Stack**](#-tech-stack) · [**🚀 Run Locally**](#-how-to-run-locally) · [**🧭 Routes**](#-api--route-reference)

</div>

<br>

| 🔐 Role-Based Access | ⏱️ Timed Assessments | 📊 Analytics & Reports |
| :---: | :---: | :---: |
| Separate **Teacher** & **Student** portals with dedicated dashboards and access guards. | Sticky countdown timer with **1-minute alert**, **negative marking**, and **auto-submit**. | Interactive **Chart.js** leaderboards, **Matplotlib** charts, and **ReportLab PDF** exports. |

---

## ✨ Features

| 👨‍🏫 Teacher Capabilities | 👨‍🎓 Student Capabilities |
| :--- | :--- |
| **Quiz Builder:** Configure title, description, timer, negative marking, and publish toggle. | **Flexible Entry:** Browse live quizzes or join directly with a 6-character quiz code. |
| **Auto-Generated Join Codes:** Unique 6-character uppercase code created for every quiz. | **Timed Assessment UI:** Sticky countdown timer with 1-minute warning & auto-submit. |
| **Question Management:** Add multi-option MCQs with custom per-question marks. | **Duplicate-Attempt Guard:** Prevents re-attempts once a quiz has been submitted. |
| **Analytics Dashboard:** Chart.js leaderboards, quiz filter, and top-performing students. | **Instant Grading & Rank:** Immediate score modal (`score >= 0`) and per-quiz rank. |
| **PDF Reports:** Export student attempt summaries via ReportLab (`/download-results/`). | **Progress Tracking:** Personal analytics view (`/analytics/`) and full attempt history. |

---

## 🔄 Platform Workflow

```mermaid
flowchart LR
    A["🔐 Login / Register"] --> B{"User Role?"}
    B -->|Teacher| T1["📋 Teacher Dashboard"]
    T1 --> T2["📝 Create Quiz & Code"]
    T2 --> T3["❓ Add Questions & Options"]
    T3 --> T4["📊 Analytics & PDF Export"]

    B -->|Student| S1["🎓 Student Dashboard"]
    S1 --> S2["🔎 Browse or Enter Code"]
    S2 --> S3["⏱️ Timed Quiz Attempt"]
    S3 --> S4["🏆 Instant Score, Rank & History"]

    style A fill:#111827,stroke:#6366F1,color:#F1F5F9
    style B fill:#1E293B,stroke:#94A3B8,color:#F1F5F9
    style T1 fill:#111827,stroke:#6366F1,color:#F1F5F9
    style T2 fill:#111827,stroke:#6366F1,color:#F1F5F9
    style T3 fill:#111827,stroke:#6366F1,color:#F1F5F9
    style T4 fill:#111827,stroke:#06B6D4,color:#F1F5F9
    style S1 fill:#111827,stroke:#10B981,color:#F1F5F9
    style S2 fill:#111827,stroke:#10B981,color:#F1F5F9
    style S3 fill:#111827,stroke:#10B981,color:#F1F5F9
    style S4 fill:#111827,stroke:#06B6D4,color:#F1F5F9
```

---

## 📸 Screenshots

> [!TIP]
> Click either role header below to collapse or expand its screenshot gallery.

<details open>
<summary><strong>👨‍🏫 Teacher Side (<code>ScreenShots/TeacherSide/</code>)</strong></summary>

<br>

| Functionality | Preview |
| :--- | :---: |
| **Teacher Dashboard**<br>Overview of created quizzes, total questions, student attempts, quick actions, and performance chart. | ![Teacher Dashboard](ScreenShots/TeacherSide/Teacher%20Dashboard.png) |
| **Create Quiz**<br>Configure quiz title, description, time limit, negative marking, and publish status. | ![Teacher Create Quiz](ScreenShots/TeacherSide/Teacher%20Create%20Quiz.png) |
| **Student Analytics**<br>Filterable leaderboard, quiz average comparisons, and top-performing student charts. | ![Student Analytics](ScreenShots/TeacherSide/Student%20Analytics.png) |

</details>

<details open>
<summary><strong>👨‍🎓 Student Side (<code>ScreenShots/StudentSide/</code>)</strong></summary>

<br>

| Functionality | Preview |
| :--- | :---: |
| **Student Dashboard**<br>Personal stats, join-by-code input, score breakdown, and recent performance chart. | ![Student Dashboard](ScreenShots/StudentSide/Student%20Dashboard.png) |
| **Available Quizzes**<br>Browse all published quizzes ready to start. | ![Available Quizzes](ScreenShots/StudentSide/Available%20Quizzes.png) |
| **Quiz Attempt**<br>Timed assessment view with question cards and auto-submit countdown timer. | ![Quiz Attempt](ScreenShots/StudentSide/Quiz%20Attempt.png) |
| **After Quiz Result Pop-up**<br>Instant score, percentage, and rank modal shown upon submission. | ![After Quiz Result Pop-up](ScreenShots/StudentSide/After%20Quiz%20Result%20Pop-up.png) |
| **Attempted Quiz State**<br>Prevents duplicate attempts by marking completed quizzes as already attempted. | ![Attempted Quiz](ScreenShots/StudentSide/Attempted%20Quiz.png) |
| **Attempted Quiz History**<br>Full history of completed quizzes with marks, percentages, and ranks. | ![Attempted Quiz History](ScreenShots/StudentSide/Attempted%20Quiz%20History.png) |

</details>

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python 3, Django (`Django>=3.2`) |
| **Database** | SQLite (`db.sqlite3` for local development) |
| **Frontend** | Django Templates, HTML5, CSS3, JavaScript, Bootstrap 5, Bootstrap Icons |
| **Data & Exports** | Chart.js, Matplotlib (`Agg` backend), ReportLab |
| **Config** | `python-dotenv` (`.env` / `.env.example`) |

<details>
<summary><strong>📁 Project Structure (Click to expand)</strong></summary>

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

</details>

---

## 🚀 How to Run Locally

> [!NOTE]
> **Prerequisites:** Ensure **Python 3.x**, **pip**, and **Git** are installed and available on your `PATH`.

### ⚡ Option 1: One-Click Quick Start (Windows)

Ideal if you want dependencies installed, migrations applied, and the server launched automatically:

1. Clone the repository and enter the folder:
   ```powershell
   git clone https://github.com/Aar2284/CodeQuiz.git
   cd CodeQuiz
   ```
2. Double-click **[START PROJECT.bat](START%20PROJECT.bat)** *(or run `.\start.ps1` in PowerShell)*.
   - Installs packages from `requirements.txt`, runs `manage.py migrate`, and starts the server.
3. Open **http://127.0.0.1:8000/** in your browser.

---

### 🛠️ Option 2: Manual Setup (All Platforms)

#### 1️⃣ Clone & Enter the Project
```bash
git clone https://github.com/Aar2284/CodeQuiz.git
cd CodeQuiz
```

#### 2️⃣ Create & Activate a Virtual Environment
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

#### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

#### 4️⃣ Set Up Environment Variables *(Optional for local dev)*
Copy `.env.example` to `.env` and customize `SECRET_KEY`, `DEBUG`, or `ALLOWED_HOSTS` if needed:
- **Windows (PowerShell):** `Copy-Item .env.example .env`
- **macOS / Linux:** `cp .env.example .env`

#### 5️⃣ Initialize Database & Run Server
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

---

## 🧭 API & Route Reference

<details>
<summary><strong>View all application routes & environment variables</strong></summary>

<br>

| Role / Area | Route | Purpose |
| :--- | :--- | :--- |
| **Auth** | `/register/`, `/login/`, `/logout/` | Account registration, login, and logout |
| **Teacher** | `/teacher/` | Teacher dashboard & quiz overview |
| **Teacher** | `/create/`, `/<quiz_id>/add-question/`, `/add-option/` | Create quizzes and manage MCQ questions/options |
| **Teacher** | `/publish/<quiz_id>/`, `/results/`, `/view-attempts/` | Publish quizzes and review student attempts |
| **Teacher** | `/analytics/teacher/`, `/download-results/` | Interactive analytics dashboard and PDF export |
| **Student** | `/student/`, `/available/`, `/enter-code/`, `/join-quiz/` | Student dashboard, browse quizzes, or join by code |
| **Student** | `/attempt/<quiz_id>/`, `/result/<attempt_id>/`, `/past-attempts/` | Take quiz, view result summary, and check history |
| **Shared** | `/analytics/` | User-scoped Matplotlib analytics summary |

**Environment variables (`.env.example`):** `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `DATABASE_URL`

</details>

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

<div align="right">

[⬆ Back to Top](#-codequiz--coding-mcq)

</div>
