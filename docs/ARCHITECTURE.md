# RecoverIQ — Repository Architecture

> **Status:** Proposed implementation structure for the hackathon. Directories and modules below are architectural guidance; they do not imply that those components have already been implemented.

## 1. Product overview

RecoverIQ is a mobile-first, AI-assisted debt recovery platform for lenders. It converts overdue-account data and field activity into actionable priorities, then coordinates recovery through field and digital channels with traceable case progress.

### Selected technology stack

| Layer | Technology | Responsibility |
|---|---|---|
| Web client | React | Responsive lender, operations and agent interfaces |
| API/backend | Python + FastAPI | Authentication, business rules, APIs and workflow orchestration |
| Database | PostgreSQL | Transactional application data |
| Data access/migrations | SQLAlchemy + Alembic (recommended) | ORM mapping and schema migrations |
| Validation | Pydantic | API request/response validation |
| Risk intelligence | Python + scikit-learn | Feature processing, model training, evaluation and inference |
| API contract | OpenAPI (FastAPI generated) | Frontend/backend integration |

For a three-person hackathon team, start with a **modular monolith**: one FastAPI application, one PostgreSQL database and an ML package imported by the backend. Avoid splitting the system into microservices until there is a demonstrated need.

## 2. Proposed repository tree

```text
Fintech/
├── frontend/                         # Advait — React application
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── common/
│   │   │   ├── dashboard/
│   │   │   ├── cases/
│   │   │   ├── agents/
│   │   │   └── analytics/
│   │   ├── pages/
│   │   │   ├── Login/
│   │   │   ├── Dashboard/
│   │   │   ├── Cases/
│   │   │   ├── Agent/
│   │   │   └── Reports/
│   │   ├── services/                 # FastAPI client/API calls
│   │   ├── hooks/
│   │   ├── context/
│   │   ├── layouts/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── .env.example
│
├── backend/                          # Shreyash — FastAPI application
│   ├── app/
│   │   ├── main.py                   # FastAPI app entry point
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── database.py
│   │   ├── api/
│   │   │   ├── dependencies.py
│   │   │   └── v1/
│   │   │       └── router.py
│   │   ├── models/                   # SQLAlchemy database models
│   │   ├── schemas/                  # Pydantic request/response schemas
│   │   ├── modules/
│   │   │   ├── auth/
│   │   │   ├── borrowers/
│   │   │   ├── loans/
│   │   │   ├── cases/
│   │   │   ├── risk_scoring/
│   │   │   ├── routing/
│   │   │   ├── agents/
│   │   │   ├── assignments/
│   │   │   ├── field_operations/
│   │   │   ├── digital_engagement/
│   │   │   ├── promises/
│   │   │   ├── payments/
│   │   │   ├── escalations/
│   │   │   ├── analytics/
│   │   │   └── audit_logs/
│   │   ├── services/
│   │   └── utils/
│   ├── migrations/                   # Alembic migrations
│   ├── tests/
│   ├── requirements.txt
│   └── .env.example
│
├── ml/                               # Risk model and ML workflow
│   ├── data/
│   │   ├── raw/                      # Keep private/customer data out of Git
│   │   └── processed/
│   ├── preprocessing/
│   ├── features/
│   ├── training/
│   ├── evaluation/
│   ├── models/                       # Versioned model artifacts as appropriate
│   ├── prediction/
│   └── README.md
│
├── database/
│   ├── schema/
│   ├── seeds/                        # Synthetic demo data only
│   └── README.md
│
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SYSTEM_FLOW.md
│   ├── DATABASE_SCHEMA.md
│   ├── API_DOCUMENTATION.md
│   └── TEAM_WORKFLOW.md
│
├── .env.example
├── .gitignore
├── docker-compose.yml                # Optional local development setup
└── README.md
```

**Keep the first implementation lean.** Create folders when the corresponding feature is being implemented; do not create empty modules just to match the diagram.

## 3. End-to-end system flow

```mermaid
flowchart TD
    A["Lender / Operations Admin / Field Agent"] --> B["React Web App"]
    B <-->|"HTTPS / JSON"| C["FastAPI Backend"]
    C --> D["Authentication & Role Access"]
    C --> E["Borrower, Loan & Case Management"]
    C --> F["Risk Scoring"]
    C --> G["Recovery Routing"]
    C --> H["Agent Assignment & Field Operations"]
    C --> I["Digital Engagement"]
    C --> J["Payments & Promise-to-Pay"]
    C --> K["Analytics & Audit Trail"]
    F --> L["Python / scikit-learn model"]
    G --> M{"Choose recovery channel"}
    M --> N["Digital follow-up"]
    M --> O["Field-agent follow-up"]
    N --> P["Interaction outcome"]
    O --> P
    P --> J
    D --> Q[("PostgreSQL")]
    E --> Q
    F --> Q
    G --> Q
    H --> Q
    I --> Q
    J --> Q
    K --> Q
    K --> B
```

### Workflow stages

1. **Ingest account data:** loan/account details, overdue amount, days past due and relevant repayment history.
2. **Prioritize:** calculate a risk/priority score and retain the score, category, model version and timestamp.
3. **Choose a channel:** apply transparent business rules to recommend digital follow-up, field follow-up or review by an authorized operator.
4. **Execute recovery:** send permitted digital reminders or assign a case to a field agent; record each attempt and outcome.
5. **Track resolution:** record payments, promise-to-pay (PTP) commitments, broken promises and case status changes.
6. **Monitor:** show portfolio and agent metrics with an audit trail of important actions.

The score should support prioritization, not make an unreviewable or discriminatory decision. Use only relevant, lawful features; document model limitations; retain human review and an override path.

## 4. Core data entities

A practical initial PostgreSQL schema can start with these entities:

| Entity | Important fields / relationships |
|---|---|
| users | id, name, email, password_hash, role, is_active |
| borrowers | id, name, phone, address (protect personal data) |
| loan_accounts | id, borrower_id, principal, outstanding_amount, overdue_amount, days_past_due, status |
| recovery_cases | id, account_id, priority, status, created_at, updated_at |
| risk_assessments | id, account_id, score, risk_band, model_version, assessed_at |
| agents | id, user_id, availability, assigned_area |
| assignments | id, case_id, agent_id, channel, status, assigned_at |
| field_visits | id, assignment_id, visit_date, remarks, outcome |
| digital_interactions | id, case_id, channel, template, delivery_status, sent_at |
| promises_to_pay | id, case_id, promised_amount, due_date, status |
| payments | id, account_id, amount, payment_date, status, reference |
| audit_logs | id, actor_user_id, action, entity_type, entity_id, timestamp |

Use foreign keys, indexes on frequently filtered fields (such as case status, days past due and assignment owner), timestamps, and database migrations. The exact schema should evolve with the API contract.

## 5. Suggested API surface

Use a versioned prefix such as `/api/v1`. These are proposed routes, not claims that endpoints already exist.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/login` | Authenticate a user |
| GET | `/dashboard/summary` | Portfolio and work-queue summary |
| GET / POST | `/borrowers` | List/create borrowers |
| GET / POST | `/accounts` | List/create loan accounts |
| GET | `/accounts/{id}` | Account and recovery context |
| GET / POST | `/cases` | List/create recovery cases |
| POST | `/risk/assessments` | Calculate/store risk assessment |
| POST | `/cases/{id}/route` | Recommend or record recovery channel |
| GET / POST | `/agents` | List/create agent records |
| POST | `/assignments` | Assign a case to an agent/channel |
| POST | `/field-visits` | Record a field visit and outcome |
| POST | `/digital-interactions` | Record/send a digital interaction |
| POST | `/promises-to-pay` | Record a PTP commitment |
| GET / POST | `/payments` | List/record payment status |
| GET | `/analytics/recovery` | Recovery and operational metrics |

Agree on request/response schemas and error formats with the frontend developer before parallel implementation. FastAPI's generated OpenAPI page can serve as the initial API reference.

## 6. Team responsibilities

| Team member | Main ownership | Shared integration points |
|---|---|---|
| Shreyash | FastAPI backend, PostgreSQL schema, authentication, APIs, routing and integration | API contract, risk-score interface, GitHub reviews |
| Advait | React UI, responsive layouts, dashboards, case/agent screens and API integration | OpenAPI contract, sample responses, UI testing |
| Third team member | Research, synthetic dataset preparation, scikit-learn experiments, evaluation, test cases and presentation material | Feature definitions, risk-model evaluation, demo flow |

Keep the risk-model input/output contract agreed between backend and ML work. The third member's exact implementation ownership can be adjusted by the team.

## 7. Build order for the hackathon

1. Confirm API contract, roles and a small synthetic dataset.
2. Bring up FastAPI and PostgreSQL; add health check and database connection.
3. Implement authentication and basic borrower/account/case CRUD.
4. Implement a baseline explainable risk score; compare it with the scikit-learn model.
5. Implement channel recommendation and agent assignment.
6. Add field activity, digital interaction, PTP and payment status tracking.
7. Connect React screens to the API and show useful loading/error/empty states.
8. Add dashboard metrics, tests, demo seed data and deployment configuration.

## 8. Security and repository hygiene

- Never commit real borrower data, credentials, API keys, database dumps or private model data.
- Commit `.env.example` with placeholder variable names only; keep actual `.env` files ignored.
- Use synthetic data in the demo and tests.
- Hash passwords; enforce role-based access and validate all input.
- Restrict access to personal and financial data; log access to sensitive workflows appropriately.
- Use HTTPS in deployment, parameterized ORM/database operations, and tested migrations.
- Review changes through pull requests into `main`; work on `backend` and `frontend` branches or short-lived feature branches.

## 9. Local environment variable examples

Keep secrets out of this file. Actual values belong in local, ignored environment files.

```dotenv
# Backend
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@localhost:5432/recoveriq
SECRET_KEY=replace_with_a_long_random_secret
CORS_ORIGINS=http://localhost:5173

# Frontend (Vite)
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## 10. Definition of a successful demo

A demo user can sign in, view a portfolio of synthetic overdue accounts, see risk-based prioritization, open a case, view its recommended recovery channel, assign or record a field/digital action, record a payment or promise-to-pay update, and see the dashboard reflect the change with an auditable case history.
