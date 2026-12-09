## 1. Backend Folder Structure

> **Guidelines**
> * Keep every domain (module) isolated → **Domain‑Driven Design**.
> * Use a **layered architecture**: `controllers → services → repositories`.
> * Separate **configuration** (env, database, security) from **application logic**.
> * Provide a **common utilities layer** (logging, error handling, validation, etc.).
> * Include a **dev‑ops** folder for Docker, CI/CD, monitoring.

```
/enterprise-hospital-backend
├─ .github/                    # GitHub Actions workflows
├─ .env                        # Development environment variables
├─ .env.example                # Template for env vars
├─ docker-compose.yml          # Orchestrates services (db, redis, api)
├─ Dockerfile                  # API container
├─ package.json / pyproject.toml
├─ README.md
├─ LICENSE
├─ tsconfig.json / pyproject.toml
├─ src/
│  ├─ config/                  # config files, env loader
│  │  ├─ index.ts
│  │  ├─ database.ts
│  │  ├─ auth.ts
│  │  └─ logger.ts
│  ├─ common/
│  │  ├─ errors/              # custom error classes
│  │  ├─ middleware/
│  │  │  ├─ auth.ts           # JWT + RBAC
│  │  │  ├─ rateLimiter.ts
│  │  │  ├─ requestLogger.ts
│  │  │  └─ errorHandler.ts
│  │  ├─ utils/               # helper functions (hash, uuid, etc.)
│  │  └─ validators/          # Joi / Zod schemas
│  ├─ modules/
│  │  ├─ patient/
│  │  │  ├─ controllers/
│  │  │  │  └─ patient.controller.ts
│  │  │  ├─ services/
│  │  │  │  └─ patient.service.ts
│  │  │  ├─ repositories/
│  │  │  │  └─ patient.repository.ts
│  │  │  ├─ models/
│  │  │  │  └─ patient.model.ts
│  │  │  └─ routes.ts
│  │  ├─ appointment/
│  │  │  └─ … (same pattern)
│  │  ├─ ehr/
│  │  │  └─ …
│  │  ├─ billing/
│  │  │  └─ …
│  │  ├─ pharmacy/
│  │  │  └─ …
│  │  ├─ staff/
│  │  │  └─ …
│  │  ├─ lab/
│  │  │  └─ …
│  │  ├─ reporting/
│  │  │  └─ …
│  │  ├─ compliance/
│  │  │  └─ …
│  │  └─ auth/                 # Auth domain (login, MFA, token refresh)
│  │     ├─ controllers/
│  │     │  └─ auth.controller.ts
│  │     ├─ services/
│  │     │  └─ auth.service.ts
│  │     ├─ repositories/
│  │     │  └─ user.repository.ts
│  │     ├─ models/
│  │     │  └─ user.model.ts
│  │     └─ routes.ts
│  ├─ app.ts                    # Express/ Fastify app bootstrap
│  ├─ server.ts                 # HTTP server entry point
│  ├─ migrations/               # DB schema migrations
│  ├─ seeds/                    # Sample data
│  └─ tests/
│     ├─ unit/
│     └─ integration/
├─ docs/
│  ├─ api/
│  │  └─ swagger.yaml          # OpenAPI spec
│  └─ architecture.md
├─ scripts/
│  ├─ db-migrate.sh
│  └─ seed-db.sh
└─ monitoring/
   ├─ prometheus/
   └─ grafana/
```

> **Why this structure?**  
> * **Modularity** – each domain can evolve independently.  
> * **Testability** – unit tests target services/repositories; integration tests hit the router.  
> * **Scalability** – micro‑service‑ready; you can later split modules into separate services.  
> * **Observability** – common middleware for logging, metrics, and error handling.

---

## 2. Main API Endpoints

> **Base URL**: `/api/v1`  
> **Authentication**: All routes (except `/auth/*`) are protected via JWT + RBAC.  
> **Versioning**: `v1` – keep backward compatible until major change.

| Module | HTTP Method | Path | Description | Required Role(s) |
|--------|-------------|------|-------------|------------------|
| **Auth** | POST | `/auth/login` | User login (email + password). Returns access & refresh JWTs. | — |
| | POST | `/auth/refresh` | Refresh access token. | — |
| | POST | `/auth/logout` | Revoke refresh token. | — |
| | POST | `/auth/mfa/setup` | Generate TOTP secret & QR code. | User |
| | POST | `/auth/mfa/verify` | Verify TOTP during login or 2FA setup. | User |
| | POST | `/auth/password-reset/request` | Send password‑reset link. | — |
| | POST | `/auth/password-reset/confirm` | Reset password with token. | — |
| **Patient** | POST | `/patients` | Register new patient. | Admin, Receptionist |
| | GET | `/patients/:id` | Get patient demographics & EHR summary. | All staff |
| | PATCH | `/patients/:id` | Update patient demographics. | Admin, Receptionist |
| | GET | `/patients` | List/search patients (with pagination). | All staff |
| | DELETE | `/patients/:id` | Soft‑delete patient record. | Admin |
| **Appointment** | POST | `/appointments` | Schedule appointment. | Receptionist, Staff |
| | GET | `/appointments/:id` | Get appointment details. | All staff |
| | PATCH | `/appointments/:id` | Reschedule/cancel appointment. | Receptionist, Staff |
| | GET | `/appointments` | List appointments by filters (date, doctor, patient). | All staff |
| **EHR** | POST | `/ehr/:patientId/notes` | Add clinical note. | Doctor, Nurse |
| | GET | `/ehr/:patientId/notes` | List notes. | All staff |
| | POST | `/ehr/:patientId/vitals` | Record vital signs. | Nurse |
| | GET | `/ehr/:patientId/vitals` | Retrieve vitals. | All staff |
| | POST | `/ehr/:patientId/imaging` | Upload imaging (FHIR media). | Radiology |
| | GET | `/ehr/:patientId/imaging` | List imaging records. | All staff |
| **Billing & Insurance** | POST | `/billing/invoices` | Create invoice. | Billing Staff |
| | GET | `/billing/invoices/:id` | Retrieve invoice. | All staff |
| | PATCH | `/billing/invoices/:id/paid` | Mark invoice as paid. | Billing Staff |
| | POST | `/billing/claims` | Submit insurance claim. | Billing Staff |
| | GET | `/billing/claims/:id` | Claim status. | All staff |
| **Pharmacy & Inventory** | POST | `/pharmacy/prescriptions` | Create prescription. | Doctor |
| | GET | `/pharmacy/prescriptions/:id` | Prescription details. | Pharmacist, Doctor |
| | PATCH | `/pharmacy/prescriptions/:id/dispense` | Mark as dispensed, decrement inventory. | Pharmacist |
| | GET | `/pharmacy/inventory` | List inventory, low‑stock alerts. | Pharmacist, Admin |
| | POST | `/pharmacy/inventory` | Add new stock. | Pharmacist |
| **Staff & Shift** | POST | `/staff/shifts` | Create shift assignment. |