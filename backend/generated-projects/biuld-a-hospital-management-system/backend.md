## 1. Backend Folder Structure

Below is a **micro‑services‑first** folder layout that keeps each core domain isolated while sharing common utilities, contracts, and infrastructure scripts.  
The structure is agnostic to the runtime language (Node / NestJS, Python / FastAPI, Go, etc.) – just replace the language‑specific files accordingly.

```
medicareplus-backend/
├── services/                     # One folder per domain service
│   ├── patient-service/
│   │   ├── src/
│   │   │   ├── controllers/
│   │   │   ├── services/
│   │   │   ├── models/
│   │   │   ├── routes/
│   │   │   ├── middleware/
│   │   │   └── config/
│   │   ├── tests/
│   │   ├── Dockerfile
│   │   └── package.json (or pyproject.toml, go.mod, etc.)
│   ├── appointment-service/      # … repeat pattern for each service
│   ├── ehr-service/
│   ├── billing-service/
│   ├── pharmacy-service/
│   ├── lab-service/
│   ├── staff-service/
│   ├── reporting-service/
│   └── auth-service/            # Central OAuth2 / OIDC provider
├── shared/                       # Contracts, utilities, SDKs
│   ├── contracts/                # OpenAPI/Protobuf schemas shared across services
│   ├── models/                   # DTOs, enums, validation schemas
│   ├── middleware/               # Logging, rate‑limiting, auth helpers
│   ├── utils/                    # Common helpers (e.g., uuid, hashing)
│   └── tests/
├── infra/                        # IaC, Docker, CI/CD
│   ├── docker/
│   │   ├── docker-compose.yml
│   │   ├── nginx/
│   │   │   └── nginx.conf
│   │   └── keycloak/            # (optional) local Keycloak instance
│   ├── k8s/                      # Helm charts / manifests
│   ├── ci-cd/
│   │   ├── .github/workflows/
│   │   └── .gitlab-ci.yml
│   └── scripts/                  # DB migrations, seeders
├── docs/
│   ├── architecture.md
│   ├── api-specs/
│   │   ├── patient.yaml
│   │   ├── appointment.yaml
│   │   └── …                     # One spec per service
│   ├── compliance/
│   │   ├── hipaa.md
│   │   ├── gdpr.md
│   │   └── audit-log.md
│   └── dev-guide.md
├── .env
├── .gitignore
└── README.md
```

### Why this layout?

| Layer | Purpose | Benefit |
|-------|---------|---------|
| **services/** | Domain‑driven micro‑services | Loose coupling, independent scaling, team autonomy |
| **shared/** | Contracts & helpers | Eliminates duplication, ensures API consistency |
| **infra/** | Deployment & ops | One‑click Docker, Kubernetes, CI/CD |
| **docs/** | Knowledge base | Centralized compliance, API docs, dev onboarding |

> **Tip** – If you start with a monolith, keep the same folder layout; just merge all services into a single repo and split later when you’re ready.

---

## 2. Main API Endpoints

Below is a *high‑level* set of RESTful endpoints for each service, expressed in OpenAPI‑style pseudo‑notation.  
All endpoints are **HTTPS** and expect a `Bearer <JWT>` header unless otherwise noted.

### 2.1 Auth Service (OAuth2 / OIDC)

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/oauth/token` | Resource Owner Password Credentials / Client Credentials grant |
| `POST` | `/oauth/authorize` | Authorization Code flow (interactive) |
| `POST` | `/oauth/revoke` | Revoke access/refresh tokens |
| `GET` | `/oauth/introspect` | Token introspection (for API gateways) |
| `GET` | `/oauth/userinfo` | OpenID Connect user profile |
| `POST` | `/auth/mfa/setup` | Register TOTP / Push device |
| `POST` | `/auth/mfa/verify` | Verify MFA code |

> **Security** – All token endpoints are protected by TLS. The auth service issues **signed JWTs** (HS256 or RS256) with scopes and roles.

### 2.2 Patient Service

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/patients` | Register new patient (demographics, insurance, QR‑ID) |
| `GET` | `/patients/{patientId}` | Retrieve patient profile |
| `PUT` | `/patients/{patientId}` | Update patient demographics |
| `DELETE` | `/patients/{patientId}` | Deactivate patient record |
| `GET` | `/patients/{patientId}/history` | Medical & family history |
| `POST` | `/patients/{patientId}/documents` | Upload patient documents (scans, PDFs) |
| `GET` | `/patients/{patientId}/documents/{docId}` | Download a document |

### 2.3 Appointment & Scheduling Service

| Method | Path | Description |
|--------|------|-------------|
| `POST` | `/appointments` | Book an appointment |
| `GET` | `/appointments/{appointmentId}` | Get appointment details |
| `PUT` | `/appointments/{appointmentId}` | Reschedule or update |
| `DELETE` | `/appointments/{appointmentId}` | Cancel appointment |
| `GET` | `/appointments?patientId=&doctorId=&date=` | Search/filter |
| `POST` | `/appointments/{appointmentId}/confirm` | Confirm by patient or staff |
| `POST` | `/appointments/{appointmentId}/cancel` | Cancel by patient or staff |

### 2.4 EHR Service

| Method | Path | Description |
|--------|------|-------------|
| `GET` | `/ehr/patients/{patientId}/records` | Full EHR (clinical notes, vitals, meds) |
| `POST` | `/ehr/p