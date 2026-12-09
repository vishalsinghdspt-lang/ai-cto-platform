## 1. Backend Folder Structure

Below is a **clean, modular, and production‑ready folder layout** that scales to the 10 000‑user target, supports CI/CD, and keeps each domain isolated.  
The stack is **Node.js + TypeScript + NestJS** (or Express if you prefer). NestJS gives you a solid module‑service‑controller pattern out of the box, but the same structure works for any framework.

```
/enterprise-hospital-backend
├─ src
│   ├─ main.ts                        # NestJS bootstrap
│   ├─ app.module.ts                  # Root module
│   ├─ config                         # Runtime config (dotenv, env‑vars)
│   │   ├─ config.service.ts
│   │   └─ validation.ts
│   ├─ common
│   │   ├─ decorators                # e.g. @Roles()
│   │   ├─ guards                     # AuthGuard, RBAC guard, rate‑limit guard
│   │   ├─ interceptors               # Logging, error handling, response formatting
│   │   ├─ pipes                      # ValidationPipe, TransformPipe
│   │   ├─ filters                    # HttpExceptionFilter, ValidationFilter
│   │   └─ utils                      # JWT util, encryption helpers, email sender
│   ├─ modules
│   │   ├─ patient
│   │   │   ├─ patient.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ patient.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ patient.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ patient.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ patient.dto.ts
│   │   │   └─ repositories
│   │   │       └─ patient.repository.ts
│   │   ├─ appointment
│   │   │   ├─ appointment.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ appointment.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ appointment.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ appointment.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ appointment.dto.ts
│   │   │   └─ repositories
│   │   │       └─ appointment.repository.ts
│   │   ├─ ehr
│   │   │   ├─ ehr.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ ehr.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ ehr.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ medical_history.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ medical_history.dto.ts
│   │   │   └─ repositories
│   │   │       └─ medical_history.repository.ts
│   │   ├─ billing
│   │   │   ├─ billing.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ billing.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ billing.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ invoice.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ invoice.dto.ts
│   │   │   └─ repositories
│   │   │       └─ invoice.repository.ts
│   │   ├─ pharmacy
│   │   │   ├─ pharmacy.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ pharmacy.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ pharmacy.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ medication.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ medication.dto.ts
│   │   │   └─ repositories
│   │   │       └─ medication.repository.ts
│   │   ├─ staff
│   │   │   ├─ staff.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ staff.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ staff.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ staff.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ staff.dto.ts
│   │   │   └─ repositories
│   │   │       └─ staff.repository.ts
│   │   ├─ lab
│   │   │   ├─ lab.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ lab.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ lab.service.ts
│   │   │   ├─ entities
│   │   │   │   └─ lab_result.entity.ts
│   │   │   ├─ dtos
│   │   │   │   └─ lab_result.dto.ts
│   │   │   └─ repositories
│   │   │       └─ lab_result.repository.ts
│   │   ├─ reporting
│   │   │   ├─ reporting.module.ts
│   │   │   ├─ controllers
│   │   │   │   └─ reporting.controller.ts
│   │   │   ├─ services
│   │   │   │   └─ reporting.service.ts
│   │   │   └─ dtos
│   │   │       └─ report.dto.ts
│   │   ├─ security
│   │   │   ├─ security.module.ts
│   │   │   ├─ services
│   │   │   │   └─ auth.service.ts
│   │   │   ├─ strategies
│   │   │   │   ├─ jwt.strategy.ts
│   │   │   │   └─ oauth.strategy.ts
│   │   │   └─ entities
│   │   │       └─ user.entity.ts
│   │   └─ integration
│   │       ├─ integration.module.ts
│   │       ├─ services
│   │       │   └─ fhir.service.ts
│   │       └─ dtos
│   │           └─ fhir.dto.ts
│   ├─ database
│   │   ├─ migrations
│   │   │   └─ 20241001-create-tables.ts
│   │   ├─ seeders
│   │   │   └─ 20241001-seed-users.ts
│   │   └─ ormconfig.ts
│   ├─ logger
│   │   └─ winston-logger.ts
│   └─ test
│       ├─ e2e
│       └─ unit
├─ scripts
│   ├─ db
│   │   └─ migrate.sh
│   └─ deploy
│       └─ docker-compose.yml
├─ .env.example
├─ .eslintrc.js
├─ .prettierrc
├─ docker-compose.yml
├─ Dockerfile
├─ jest.config.js
├─ tsconfig.json
└─ README.md
```

**Why this layout?**

| Layer | Purpose | Example |
|-------|---------|---------|
| **common** | Reusable code (decorators, guards, pipes, utils) | `@Roles()` decorator, `AuthGuard` |
| **modules** | Domain‑specific logic | `patient`, `appointment`, `ehr` |
| **database** | Migration/seed scripts | `migrations/20241001-create-tables.ts` |
| **logger** | Central logging (Winston, Elastic‑