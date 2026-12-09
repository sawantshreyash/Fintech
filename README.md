# Fintech — RecoverIQ

## AI-Powered Debt Collections Platform for Banks and NBFCs

RecoverIQ is a mobile-first platform that turns overdue-account data and field activity into actionable recovery priorities, then coordinates recovery through field and digital channels with case visibility and an auditable activity trail.

### Technology stack

- **Frontend:** React + Vite
- **Backend:** Python + FastAPI
- **Database:** PostgreSQL
- **Risk intelligence:** Python + scikit-learn

### Repository architecture

- `frontend/` — React client and API helper
- `backend/` — FastAPI app, configuration, database connection and feature modules
- `ml/` — risk model preparation, training, evaluation and inference
- `database/` — schema and synthetic seed-data workspace
- `docs/ARCHITECTURE.md` — full repository tree, system-flow diagram, entities, API plan, roles and roadmap

The initial scaffold contains a working API health route and a React starter dashboard. Feature modules are placeholders until implemented.

### Run locally

**1. Start PostgreSQL**

From the repository root:

```bash
docker compose up -d db
```

**2. Start the FastAPI backend**

```bash
cd backend
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

API health: `http://localhost:8000/health`  
Interactive API docs: `http://localhost:8000/docs`

**3. Start the React frontend in a second terminal**

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open `http://localhost:5173`.

> The current scaffold is a starting point, not a complete recovery system. The PostgreSQL container is provided, but database tables, authentication, business APIs and the ML model still need to be implemented. The default database credentials are for local development only.

### Team workflow

- `main` is the integration branch.
- Use `backend` and `frontend` for the respective workstreams, or short-lived feature branches.
- Agree on API request/response contracts before parallel frontend/backend implementation.
- Use synthetic data for development and demos. Do not commit customer data, credentials or local `.env` files.
