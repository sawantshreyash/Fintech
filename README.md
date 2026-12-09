# Fintech — RecoverIQ

## AI-Powered Debt Collections Platform for Banks and NBFCs

RecoverIQ is a mobile-first platform that turns overdue-account data and field activity into actionable recovery priorities, then coordinates recovery through field and digital channels with case visibility and an auditable activity trail.

### Technology stack

- **Frontend:** React
- **Backend:** Python + FastAPI
- **Database:** PostgreSQL
- **Risk intelligence:** Python + scikit-learn

### Architecture and project structure

See **[RecoverIQ Architecture](docs/ARCHITECTURE.md)** for the proposed repository tree, system-flow diagram, core data entities, API surface, team responsibilities, build sequence and security guidance.

### Development approach

The hackathon implementation is planned as a modular monolith: a single FastAPI backend, PostgreSQL database, React frontend and an ML package used by the backend. The architecture document describes the target structure; individual modules should be added as they are implemented.

### Team workflow

- `main` is the integration branch.
- Use `backend` and `frontend` for the respective workstreams, or short-lived feature branches.
- Agree on API request/response contracts before parallel frontend/backend implementation.
- Use synthetic data for development and demos. Do not commit customer data, credentials or local `.env` files.
