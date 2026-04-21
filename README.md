# ⏱ ChronoMind — AI Time & Task Management Assistant
### Final Year Project | Python (Flask) + ML + NLP

---

## 📁 Project Structure

```
ai_task_manager/
├── app.py                    # Flask app factory & entry point
├── requirements.txt          # All dependencies
│
├── models/
│   └── models.py             # SQLAlchemy DB models (User, Task, StudySession, BehaviorLog, Reminder)
│
├── routes/
│   ├── auth.py               # Register / Login / Logout endpoints
│   ├── tasks.py              # Task CRUD + NLP creation + AI scoring
│   ├── ai_engine.py          # AI features: analyze, study-plan, stats, reminders
│   └── dashboard.py          # Serves the SPA HTML page
│
├── utils/
│   └── ai_engine.py          # CORE AI MODULE:
│                             #   NLPParser, TaskPrioritizer, BehaviorAnalyzer,
│                             #   StudyPlanner, ReminderScheduler
│
└── templates/
    └── index.html            # Full SPA dashboard (dark luxe design)
```

---

## 🚀 Setup & Run

```bash
# 1. Create virtual environment
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
# → Open http://localhost:5000
```

---

## 🤖 AI Features (All in utils/ai_engine.py)

### 1. NLP Parser
Converts natural language into structured task data.
```
Input:  "Submit math assignment tomorrow, high priority, 2 hours"
Output: {title, due_date, priority='high', category='study', estimated_mins=120}
```

### 2. Task Prioritizer (ML Scoring)
Computes a 0–1 urgency score using weighted features:
- Time pressure (40%) — days until deadline
- User priority label (30%) — low/medium/high/urgent
- Category importance (15%) — study/work/health/personal
- Task effort (15%) — estimated duration

### 3. Behavior Analyzer
Processes BehaviorLog records to extract:
- Peak productivity hours (heatmap)
- Most productive days of the week
- Procrastination risk score
- AI-generated personal recommendations

### 4. Study Planner
Builds a Pomodoro-based weekly study schedule:
- Considers pending study tasks sorted by AI priority
- Distributes across days at peak hours
- Inserts 5-min breaks (15-min every 4 sessions)

### 5. Reminder Scheduler
Generates smart, personalised reminders:
- Timing based on user's peak hours
- Lead time scales with task priority
- Friendly NLP reminder messages

---

## 🗄 API Endpoints

### Auth
| Method | Endpoint         | Description        |
|--------|------------------|--------------------|
| POST   | /auth/register   | Create account     |
| POST   | /auth/login      | Sign in            |
| POST   | /auth/logout     | Sign out           |
| GET    | /auth/me         | Current user info  |

### Tasks
| Method | Endpoint                    | Description              |
|--------|-----------------------------|--------------------------|
| GET    | /api/tasks/                 | List all tasks           |
| POST   | /api/tasks/                 | Create task (NLP or form)|
| GET    | /api/tasks/<id>             | Get single task          |
| PUT    | /api/tasks/<id>             | Update task              |
| DELETE | /api/tasks/<id>             | Delete task              |
| POST   | /api/tasks/reprioritize     | Bulk AI re-score         |

### AI Features
| Method | Endpoint             | Description                   |
|--------|----------------------|-------------------------------|
| GET    | /api/ai/analyze      | Behavior analysis report      |
| POST   | /api/ai/study-plan   | Generate study schedule       |
| POST   | /api/ai/parse        | NLP parse preview             |
| GET    | /api/ai/stats        | Dashboard statistics          |
| GET    | /api/ai/reminders    | Upcoming reminders            |

---

## 📊 Database Models

| Model        | Key Fields                                            |
|--------------|-------------------------------------------------------|
| User         | username, email, password_hash                        |
| Task         | title, category, priority, ai_priority, due_date      |
| StudySession | subject, duration, focus_score                        |
| BehaviorLog  | event_type, hour_of_day, day_of_week                 |
| Reminder     | message, remind_at, is_ai_gen                         |

---

## 🔬 Upgrading the AI (Production)

The `NLPParser` uses rule-based patterns. To upgrade to real ML:

```python
# In utils/ai_engine.py, replace NLPParser.parse() with:
import spacy
nlp = spacy.load("en_core_web_sm")
doc = nlp(text)
# Extract entities: DATE, TIME, PRIORITY from doc.ents
```

For `TaskPrioritizer`, train a real Random Forest:
```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
# Features: days_until_due, priority_encoded, category_encoded, duration
# Labels: actual completion time (from BehaviorLog)
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)
```

---

## 🏫 Academic Objectives Covered

| Objective                        | Implementation                          |
|----------------------------------|-----------------------------------------|
| Design tracking system           | Task + BehaviorLog models               |
| Analyze user behavior            | BehaviorAnalyzer (peak hours, patterns) |
| NLP-based reminders              | NLPParser + ReminderScheduler           |
| Task prioritization (ML)         | TaskPrioritizer (weighted feature model)|
| Study planning support           | StudyPlanner (Pomodoro scheduling)      |
| Evaluate system usability        | Dashboard stats + completion rates      |

---

## 👨‍💻 Tech Stack

- **Backend**: Python 3.11, Flask 3.0
- **Database**: SQLite (dev) → PostgreSQL (production)
- **ORM**: Flask-SQLAlchemy
- **Auth**: Flask-Login + Werkzeug password hashing
- **AI/ML**: Custom rule-based NLP → upgradeable to spaCy/scikit-learn
- **Frontend**: Vanilla JS SPA, no framework dependency

---

*ChronoMind — Built as a Final Year Project demonstrating AI-powered personal productivity systems.*
