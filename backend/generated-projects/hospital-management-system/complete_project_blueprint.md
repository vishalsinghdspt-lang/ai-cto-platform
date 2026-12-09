
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{'project_name': 'Enterprise Hospital Management System', 'overview': 'A comprehensive, scalable, and secure platform designed to streamline hospital operations, improve patient care, and ensure regulatory compliance. The system integrates patient management, clinical workflows, finance, pharmacy, and analytics into a unified, user-friendly interface.', 'modules': ['Patient Management', 'Appointment Scheduling', 'Electronic Health Records', 'Billing & Insurance', 'Pharmacy & Inventory', 'Staff & Shift Management', 'Laboratory & Imaging', 'Reporting & Analytics', 'Compliance & Security'], 'functional_requirements': ['Register and update patient demographics', 'Schedule, reschedule, and cancel appointments', 'Maintain comprehensive electronic health records (EHR) with clinical notes, vitals, and imaging', 'Generate and process invoices, insurance claims, and payments', 'Manage prescriptions, dispense medication, and track inventory levels', 'Allocate and manage staff shifts, roles, and permissions', 'Order, receive, and analyze laboratory and imaging tests', 'Produce real‑time operational, financial, and clinical reports', 'Enforce role‑based access control and audit trails', 'Integrate with external systems (lab, pharmacy, insurance) via HL7/FHIR'], 'non_functional_requirements': ['Performance: <2s response time for 95% of transactions', 'Scalability: Support up to 10,000 concurrent users with horizontal scaling', 'Security: End‑to‑end encryption, MFA, and regular penetration testing', 'Compliance: HIPAA, GDPR, and local health regulations', 'Usability: Intuitive UI with accessibility (WCAG 2.1 AA)', 'Availability: 99.9% uptime with automated failover', 'Maintainability: Modular architecture, CI/CD pipeline, automated testing', 'Data Integrity: ACID compliance and transactional consistency', 'Backup & Recovery: Daily full backups, point‑in‑time restore within 15 minutes'], 'user_stories': [{'role': 'Doctor', 'scenario': 'As a doctor, I want to quickly view a patient’s full medical history so that I can make informed treatment decisions.'}, {'role': 'Nurse', 'scenario': 'As a nurse, I want to update vital signs in real time so that the care team receives up‑to‑date information.'}, {'role': 'Receptionist', 'scenario': 'As a receptionist, I want to schedule appointments and send automated reminders to reduce no‑shows.'}, {'role': 'Pharmacist', 'scenario': 'As a pharmacist, I want to verify prescriptions and check drug interactions before dispensing.'}, {'role': 'Patient', 'scenario': 'As a patient, I want to access my test results and communicate securely with my care team.'}, {'role': 'Administrator', 'scenario': 'As an administrator, I want to generate compliance reports and audit logs to meet regulatory requirements.'}]}

---

## Architecture

# Enterprise Hospital Management System (EHMS) – Architecture Blueprint

> **Audience:** Architects, Solution Engineers, DevOps, Compliance & Security Teams  
> **Scope:** High‑level design that satisfies functional, non‑functional, and regulatory requirements while enabling future growth.

---

## 1. Architecture Pattern

| Pattern | Rationale | Key Benefits |
|---------|-----------|--------------|
| **Micro‑service + Domain‑Driven Design (DDD)** | Each business domain (Patient, Appointment, EHR, Billing, Pharmacy, etc.) can evolve independently, match team skill‑sets, and isolate failures. | • Independent deployment & scaling<br>• Clear bounded contexts<br>• Easier compliance isolation |
| **Event‑Driven (Kafka/AMQP)** | Decouples services, enables auditability, and supports eventual consistency where appropriate. | • Loose coupling<br>• Real‑time analytics & notifications<br>• Replayability for audit |
| **API Gateway + Service Mesh** | Centralizes cross‑cutting concerns (auth, rate‑limit, circuit‑breakers) while giving fine‑grained control via service mesh. | • Consistent policy enforcement<br>• Observability (tracing, metrics)<br>• Traffic routing & canary releases |

> **Diagram (textual)**  
> ```
>  +---------------------+      +---------------------+      +---------------------+
>  |  Frontend (React)   |<--->|  API Gateway (Kong) |<--->|  Service Mesh (Istio)|
>  +---------------------+      +---------------------+      +---------------------+
>          ^  ^  ^                           ^  ^  ^                 ^  ^  ^
>          |  |  |                           |  |  |                 |  |  |
>  +---------------------+      +---------------------+      +---------------------+
>  |  Patient Service    |      |  Billing Service    |      |  Pharmacy Service  |
>  +---------------------+      +---------------------+      +---------------------+
>          |  |  |                           |  |  |                 |  |  |
>  +---------------------+      +---------------------+      +---------------------+
>  |  PostgreSQL (Rel)   |      |  PostgreSQL (Rel)   |      |  PostgreSQL (Rel)   |
>  +---------------------+      +---------------------+      +---------------------+
>          ^  ^  ^                           ^  ^  ^                 ^  ^  ^
>          |  |  |                           |  |  |                 |  |  |
>  +---------------------+      +---------------------+      +---------------------+
>  |  Kafka (Event Bus)  |      |  Kafka (Event Bus)  |      |  Kafka (Event Bus)  |
>  +---------------------+      +---------------------+      +---------------------+
> ```
> *All services expose a **REST** or **gRPC** endpoint via the API Gateway. The Service Mesh handles secure mTLS traffic and observability.*

---

## 2. Recommended Frontend

| Technology | Reasoning | Key Features |
|------------|-----------|--------------|
| **React 18 + TypeScript** | Mature, component‑centric, strong ecosystem, large talent pool. |
| **Next.js** | Server‑Side Rendering (SSR) for SEO & performance, API routes for lightweight services. |
| **React‑Query / TanStack Query** | Handles data fetching, caching, optimistic updates. |
| **Material‑UI (MUI)** | Accessible components (WCAG 2.1 AA), themeable, ready‑made UI patterns. |
| **React Hook Form + Yup** | Declarative forms, validation, integration with TypeScript. |
| **WebSocket / Socket.IO** | Real‑time vitals, notifications. |
| **Auth0 / Okta SPA SDK** | Handles OAuth2/OIDC, MFA, role‑based UI gating. |

> **Architecture**  
> - **Client‑side routing** via Next.js `pages` or `app` router.  
> - **State management**: minimal, using React Context + TanStack Query.  
> - **Internationalization**: `react-i18next`.  
> - **Testing**: Jest + React Testing Library.  

---

## 3. Recommended Backend

| Layer | Technology | Why |
|-------|------------|-----|
| **Service Layer** | **Spring Boot 3.2 (Java 21)** | Mature, strong enterprise ecosystem, built‑in support for JPA, Kafka, gRPC, OpenAPI. |
| **API Gateway** | **Kong** (Open‑source) or **AWS API Gateway** | Handles routing, rate‑limit, auth, CORS, metrics. |
| **Service Mesh** | **Istio** (Kubernetes) | mTLS, traffic shaping, policy, tracing (Jaeger). |
| **Message Bus** | **Apache Kafka** | Durable, high‑throughput, event replay. |
| **gRPC** | **Protobuf** | For internal micro‑service calls (low latency). |
| **OpenAPI** | **Springdoc** | Auto‑generate spec, Swagger UI. |
| **CI/CD** | **GitHub Actions** + **Argo CD** | GitOps, automated deployments. |
| **Observability** | **Prometheus + Grafana**, **Jaeger**, **Elastic Stack** | Metrics, tracing, logs. |

> **Domain Services (example)**  
> - **Patient Service**: CRUD, demographics, demographic enrichment (e.g., address validation).  
> - **Appointment Service**: Calendar integration, conflict detection, reminder scheduler.  
> - **EHR Service**: Clinical notes, vitals, imaging metadata, HL7/FHIR bridge.  
> - **Billing Service**: Invoice generation, insurance claim workflow, payment gateway integration.  
> - **Pharmacy Service**: Prescription validation, drug interaction checks, inventory.  
> - **Laboratory Service**: Order, receive, report, HL7/FHIR integration.  

---

## 4. Database

| Domain | Primary DB | Secondary / Cache | Rationale |
|--------|------------|-------------------|-----------|
| **Core transactional data** | **PostgreSQL 15** (ACID, JSONB) | **Redis** (in‑memory cache, session store) | Reliable, open‑source, strong relational integrity. |
| **EHR & imaging metadata** | **PostgreSQL** (JSONB) | **MinIO** (object storage) | Stores imaging files; S3‑compatible API, scalable. |
| **Event Store** | **Kafka** | — | Durable event log for audit & replay. |
| **Analytics** | **ClickHouse** or **Snowflake** | — | OLAP, real‑time dashboards. |
| **Search** | **Elasticsearch** | — | Full‑text search on clinical notes, prescriptions. |

> **Backup & Recovery**  
> - Daily full backups to S3 (or equivalent).  
> - Point‑in‑time restore via WAL archiving (PostgreSQL) within 15 min.  
> - Disaster‑recovery cluster in a separate AZ.  

---

## 5. Authentication & Authorization

| Component | Implementation | Notes |
|-----------|----------------|-------|
| **Identity Provider** | **Keycloak 24** (Open‑source) | Supports OAuth2, OIDC, SAML, MFA (TOTP, U2F). |
| **API Gateway** | **Kong** plugin for JWT validation | Enforces scopes & roles per endpoint. |
| **Service Mesh** | Istio AuthorizationPolicies | Fine‑grained mTLS & request‑level RBAC. |
| **Role‑Based Access Control** | Domain‑specific role matrix (Doctor, Nurse, Admin, etc.) | Stored in Keycloak; mapped to internal permissions via `@PreAuthorize`. |
| **Audit** | **OpenTelemetry** + **Elastic** | Log every auth event, token issuance, revocation. |

> **MFA**  
> - TOTP (Authenticator app) for all clinical staff.  
> - U2F / WebAuthn for administrators.  

---

## 6. Security

| Area | Controls | Tools |
|------|----------|-------|
| **Network** | VPC, private subnets, bastion host, NACLs | AWS/VPC, Terraform |
| **Transport** | mTLS (Istio), HTTPS (API Gateway) | Istio, Let's Encrypt |
| **Data at Rest** | AES‑256 encryption (PostgreSQL, MinIO) | pgcrypto, MinIO server‑side encryption |
| **Data in Transit** | TLS 1.3 | HTTPS, mTLS |
| **Secrets Management** | HashiCorp Vault or AWS Secrets Manager | Vault KV, dynamic credentials |
| **Vulnerability Management** | Snyk, Dependabot, OW

---

## Database Design

# Enterprise Hospital Management System (EHMS) – Database Design & Scaling Blueprint  

> **Audience:** Database Architects, Backend Engineers, DevOps & Compliance Teams  
> **Scope:** Logical & physical design for a PostgreSQL‑centric data layer that satisfies the functional, regulatory (HIPAA, GDPR, ISO 27001) and future‑growth requirements of the EHMS.  

---

## 1. Database Type & Rationale  

| Technology | Version | Why it fits EHMS |
|------------|---------|------------------|
| **PostgreSQL** | 15.3+ | • ACID compliance & strong relational integrity for core transactional data (patients, appointments, billing). <br>• JSONB support for semi‑structured EHR and imaging metadata. <br>• Advanced indexing (GIN, GiST) for full‑text search & array handling. <br>• Native logical replication & PITR for DR. |
| **Redis** | 7.x | In‑memory cache for session tokens, frequently‑accessed lookup tables (e.g., drug catalog). |
| **MinIO** | 2024.1+ | S3‑compatible object store for imaging files, PDFs, and other large blobs. |
| **Kafka** | 3.x | Durable event log for audit, replay, and cross‑service communication. |
| **ClickHouse / Snowflake** | Optional | OLAP layer for real‑time analytics & reporting. |

> **Physical Deployment**  
> • Primary cluster in a single AZ for low latency.  
> • Read‑replica cluster in a second AZ for high‑availability and read‑scaling.  
> • Backup snapshots to an object store (MinIO + S3).  

---

## 2. Logical Schema – Tables & Columns  

> **Notation** – `PK` = Primary Key, `FK` = Foreign Key, `NN` = NOT NULL, `UNIQUE`, `DEFAULT`.  
> **Data types** follow PostgreSQL 15 syntax.  

### 2.1 Core Domain Tables  

| Table | Purpose | Key Columns | PK | FK | Indexes |
|-------|---------|-------------|----|----|---------|
| **patient** | Demographics & identity | `patient_id` UUID, `first_name`, `last_name`, `dob`, `gender`, `phone`, `email`, `address_json` JSONB, `created_at`, `updated_at` | `patient_id` | – | B‑tree on `patient_id`; GIN on `address_json` (for address search). |
| **appointment** | Scheduling & calendar | `appointment_id` UUID, `patient_id` UUID, `doctor_id` UUID, `clinic_id` UUID, `scheduled_start` TIMESTAMPTZ, `scheduled_end` TIMESTAMPTZ, `status` TEXT, `created_at`, `updated_at` | `appointment_id` | `patient_id` → patient, `doctor_id` → staff, `clinic_id` → clinic | B‑tree on `(patient_id, scheduled_start)`, `(doctor_id, scheduled_start)`, GIST on `scheduled_start`/`scheduled_end` for overlap queries. |
| **staff** | Users of the system (doctors, nurses, admins) | `staff_id` UUID, `first_name`, `last_name`, `role` TEXT, `email`, `phone`, `created_at` | `staff_id` | – | B‑tree on `email`; index on `role`. |
| **clinic** | Physical or virtual locations | `clinic_id` UUID, `name`, `address_json` JSONB, `phone`, `created_at` | `clinic_id` | – | GIN on `address_json`. |
| **billing_invoice** | Financial records | `invoice_id` UUID, `patient_id` UUID, `billing_date` DATE, `total_amount` NUMERIC(12,2), `status` TEXT, `created_at`, `updated_at` | `invoice_id` | `patient_id` → patient | B‑tree on `patient_id`, `billing_date`. |
| **billing_line_item** | Line items per invoice | `line_item_id` UUID, `invoice_id` UUID, `description`, `quantity` INT, `unit_price` NUMERIC(12,2), `total_price` NUMERIC(12,2) | `line_item_id` | `invoice_id` → billing_invoice | B‑tree on `invoice_id`. |
| **pharmacy_prescription** | Prescribed drugs | `prescription_id` UUID, `patient_id` UUID, `doctor_id` UUID, `issued_at` TIMESTAMPTZ, `status` TEXT, `created_at`, `updated_at` | `prescription_id` | `patient_id` → patient, `doctor_id` → staff | B‑tree on `patient_id`, `issued_at`. |
| **pharmacy_prescription_item** | Drugs in a prescription | `item_id` UUID, `prescription_id` UUID, `drug_code` TEXT, `dosage` TEXT, `frequency` TEXT, `duration_days` INT, `notes` TEXT | `item_id` | `prescription_id` → pharmacy_prescription | B‑tree on `prescription_id`. |
| **lab_order** | Lab test orders | `order_id` UUID, `patient_id` UUID, `ordered_by` UUID, `ordered_at` TIMESTAMPTZ, `status` TEXT, `created_at`, `updated_at` | `order_id` | `patient_id` → patient, `ordered_by` → staff | B‑tree on `patient_id`, `ordered_at`. |
| **lab_result** | Results for a lab order | `result_id` UUID, `order_id` UUID, `test_code` TEXT, `value` TEXT, `units` TEXT, `reference_range` TEXT, `resulted_at` TIMESTAMPTZ | `result_id` | `order_id` → lab_order | B‑tree on `order_id`. |
| **ehr_record** | Clinical notes & vitals | `record_id` UUID, `patient_id` UUID, `author_id` UUID, `created_at` TIMESTAMPTZ, `type` TEXT, `content_json` JSONB | `record_id` | `patient_id` → patient, `author_id` → staff | GIN on `content_json`; B‑tree on `patient_id`, `created_at`. |
| **ehr_attachment** | Imaging / PDF metadata | `attachment_id` UUID, `record_id` UUID, `filename` TEXT, `mime_type` TEXT, `object_key` TEXT (MinIO key), `created_at` | `attachment_id` | `record_id` → ehr_record | B‑tree on `record_id`. |

### 2.2 Lookup & Reference Tables  

| Table | Purpose | Key Columns | PK | Indexes |
|-------|---------|-------------|----|---------|
| **drug_catalog** | Master list of drugs | `drug_code` TEXT, `name` TEXT, `manufacturer` TEXT, `ndc` TEXT, `pharmacopoeia` TEXT | `drug_code` | B‑tree on `ndc`. |
| **insurance_provider** | Payers | `provider_id` UUID, `name` TEXT, `contact` TEXT | `provider_id` | B‑tree on `name`. |
| **billing_status** | Enum | `status_code` TEXT, `description` TEXT | `status_code` | – |
| **appointment_status** | Enum | `status_code` TEXT, `description` TEXT | `status_code` | – |

---

## 3. Relationships (Foreign Keys)  

| Child | Parent | FK Constraint | On Delete | Notes |
|-------|--------|---------------|-----------|-------|
| `appointment.patient_id` | `patient.patient_id` | `fk_appointment_patient` | CASCADE | A patient may have many appointments. |
| `appointment.doctor_id` | `staff.staff_id` | `fk_appointment_doctor` | SET NULL | A doctor may have many appointments. |
| `appointment.clinic_id` | `clinic.clinic_id` | `fk_appointment_clinic` | SET NULL | |
| `billing_invoice.patient_id` | `patient.patient_id` | `fk_invoice_patient` | CASCADE | |
| `billing_line_item.invoice_id` | `billing_invoice.invoice_id` | `fk_lineitem_invoice` | CASCADE | |
| `pharmacy_prescription.patient_id

---

## UI/UX Design

# Enterprise Hospital Management System – UI/UX Design Documentation  

> **Audience** – Product Managers, Developers, QA, Accessibility & Compliance teams  
> **Version** – 1.0 (2026‑12‑07)  
> **Author** – Senior UI/UX Designer  

---

## 1. Page Inventory  

| # | Page | Module(s) | Primary User(s) | Key Actions |
|---|------|-----------|-----------------|-------------|
| 1 | **Login / MFA** | All | All | Enter credentials, 2FA, password reset |
| 2 | **Forgot Password** | All | All | Email verification, new password |
| 3 | **Dashboard – Home** | All | Admin, Doctor, Nurse, Receptionist, Pharmacist, Patient | Overview cards, quick‑links, alerts |
| 4 | **Patient List** | Patient Management | Doctor, Nurse, Receptionist | Search, filter, sort, view patient |
| 5 | **Patient Detail** | Patient Management | Doctor, Nurse, Receptionist | Edit demographics, add notes, view history |
| 6 | **Appointment Calendar** | Appointment Scheduling | Receptionist, Doctor, Nurse | Book, reschedule, cancel, view |
| 7 | **Appointment Detail** | Appointment Scheduling | Receptionist, Doctor, Nurse | Edit, add notes, send reminders |
| 8 | **EHR – Clinical Notes** | Electronic Health Records | Doctor, Nurse | Create, edit, sign notes |
| 9 | **Vitals Dashboard** | Electronic Health Records | Nurse | Real‑time vitals, alerts |
| 10 | **Lab & Imaging Orders** | Laboratory & Imaging | Doctor, Lab Tech | Order tests, view results |
| 11 | **Billing & Insurance** | Billing & Insurance | Accountant, Receptionist | Create invoice, submit claim, track status |
| 12 | **Pharmacy – Inventory** | Pharmacy & Inventory | Pharmacist | View stock, dispense, reorder |
| 13 | **Prescription** | Pharmacy & Inventory | Pharmacist | Verify, dispense, check interactions |
| 14 | **Staff & Shift Schedule** | Staff & Shift Management | Admin | Assign shifts, view roster |
| 15 | **Compliance & Audit** | Compliance & Security | Administrator | View logs, generate reports |
| 16 | **Reporting & Analytics** | Reporting & Analytics | Administrator, Manager | KPI dashboards, export data |
| 17 | **Settings** | All | Administrator | System config, user roles, security |
| 18 | **Help & Support** | All | All | Knowledge base, contact support |
| 19 | **Patient Portal** | All | Patient | View test results, messages, appointments |
| 20 | **Messaging / Chat** | All | Doctor, Nurse, Patient | Secure messaging |
| 21 | **Notifications Center** | All | All | Alerts, reminders, system messages |
| 22 | **Audit Log Viewer** | Compliance & Security | Administrator | Search, filter, export logs |
| 23 | **Error / 404** | All | All | Friendly error page |
| 24 | **Maintenance / Downtime** | All | All | Service status, estimated time |

> *Pages 1‑3 are shared across all roles; the rest are role‑specific or accessible via role‑based access control.*

---

## 2. Navigation Architecture  

### 2.1 Global Navigation (Top Bar)

| Element | Function | Notes |
|---------|----------|-------|
| **Logo + System Title** | Home link | Sticky, accessible |
| **Primary Nav Tabs** | Dashboard, Patients, Appointments, EHR, Lab, Pharmacy, Staff, Billing, Reports, Settings | Highlight active tab; collapsed into hamburger on mobile |
| **Global Search** | Search across patients, appointments, staff, etc. | Instant suggestions, filters by category |
| **Notifications Icon** | Badge for unread alerts | Dropdown preview |
| **User Profile** | Avatar, role badge, settings, logout | Dropdown with quick‑access links |

### 2.2 Secondary Navigation (Side Bar)

| Section | Sub‑items | Visibility |
|---------|-----------|------------|
| **Patients** | List, Add Patient, Import | Doctor, Nurse, Receptionist |
| **Appointments** | Calendar, Past, Upcoming | Receptionist, Doctor, Nurse |
| **EHR** | Notes, Vitals, Imaging | Doctor, Nurse |
| **Lab** | Orders, Results | Doctor, Lab Tech |
| **Pharmacy** | Inventory, Prescriptions | Pharmacist |
| **Staff** | Roster, Roles, Permissions | Administrator |
| **Billing** | Invoices, Claims, Payments | Accountant, Receptionist |
| **Reports** | KPIs, Custom Reports | Administrator, Manager |
| **Compliance** | Logs, Reports | Administrator |
| **Settings** | System, Security, Integrations | Administrator |

> *Responsive design: on ≤ 768 px, the side bar collapses into a hamburger menu; the top bar remains sticky.*

### 2.3 Breadcrumbs

- Displayed under the top bar on all pages except the Dashboard.
- Format: `Dashboard > Patients > [Patient Name] > Details`
- Allows 3‑level navigation; deeper levels use a “Back” button.

### 2.4 Contextual Actions

- **Floating Action Button (FAB)**: e.g., “+ Add Patient” on the Patients page, “+ New Appointment” on the Calendar page.
- **Inline Action Buttons**: Edit, Delete, View, Send Reminder on lists and tables.

---

## 3. Dashboard Structure  

> **Goal** – Provide a concise, role‑appropriate snapshot of the system’s health and pending tasks.

### 3.1 Layout Grid

| Section | Width | Height | Content |
|---------|-------|--------|---------|
| **Header** | 12 | 80 px | Logo, nav, notifications |
| **Sidebar** | 3 | full | Nav tabs |
| **Main** | 9 | full | Dashboard widgets |

### 3.2 Widget Types

| Widget | Data | Interaction |
|--------|------|-------------|
| **Card** | Key metrics (e.g., Patients Today, Appointments Booked, Pending Lab Results) | Click to drill‑down |
| **Timeline** | Upcoming events (shifts, appointments) | Scrollable, hover details |
| **Chart** | KPI trends (Revenue, Utilization) | Tooltip, filter by period |
| **Alert** | Critical alerts (e.g., low inventory, overdue billing) | Dismiss, view details |
| **Quick Actions** | Buttons for common tasks (Schedule Appointment, Add Prescription) | Immediate navigation |

### 3.3 Role‑Specific Dashboards

| Role | Key Widgets |
|------|-------------|
| **Doctor** | Patient Queue, Upcoming Appointments, Lab Results, Prescription Pending |
| **Nurse** | Vitals Dashboard, Shift Roster, Medication Admin |
| **Receptionist** | Appointment Calendar, No‑Show Alerts, Patient Intake |
| **Pharmacist** | Inventory Levels, Dispense Queue, Interaction Alerts |
| **Administrator** | System Health, Compliance Alerts, Audit Summary |
| **Patient** | Upcoming Appointments, Test Results, Messages |

> *All dashboards are fully responsive; widgets can be rearranged via drag‑and‑drop for power users.*

---

## 4. Component Library  

| Category | Component | Variants | Accessibility Notes |
|----------|-----------|----------|---------------------|
| **Form Controls** | Text Input, Textarea, Select, Radio, Checkbox, Date/Time Picker, File Upload | Inline error, read‑only, disabled | `aria-label`, `aria-describedby`, high contrast |
| **Buttons** | Primary, Secondary, Tertiary, Icon, FAB | Loading, Disabled | Keyboard focus, `role="button"` |
| **Cards** | Simple, Media, Action | Header, Footer, Expandable | Semantic HTML, ARIA `role="region"` |
| **Tables** | Data Table, Paginated, Sortable, Filterable | Row Actions | Keyboard navigation, `scope="col"`, `aria-sort` |
| **Modals** | Confirmation, Form, Alert | Fullscreen | Focus trap, `aria-modal="true"` |
| **Notifications** | Toast, Banner, Badge | Success, Error, Warning, Info | `role="alert"` |
| **Charts** | Line, Bar, Pie, Donut, Heatmap | Tooltip, Legend | Accessible labels, `role="img"` |
| **Navigation** | Top Bar, Side Bar, Breadcrumbs, Tabs | Collapsible | Keyboard navigation, `aria-controls` |
| **Messaging** | Chat Bubble, Message Thread, Attachment | Read/Unread indicator | Screen reader friendly |
| **Progress** | Linear, Circular | Indeterminate | `aria-valuenow`, `aria-valuemax` |
| **

---

## Backend Design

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

---

## Frontend Design

# Enterprise Hospital Management System – Frontend Architecture & Design Blueprint  

> **Audience:** Front‑end Engineering Team, Product Owner, UX/UI Designer, QA & DevOps  
> **Version:** 1.0 – 2026‑12‑07  
> **Scope:** Complete, production‑ready architecture for the **Enterprise Hospital Management System (EHMS)**

---

## 1. Frontend Folder Structure

```
/src
├─ /assets
│   ├─ /images
│   ├─ /icons
│   └─ /fonts
├─ /components
│   ├─ /common          # Buttons, inputs, modals, loaders, etc.
│   ├─ /layout          # Header, Footer, Sidebar, Drawer
│   ├─ /charts          # Reusable chart wrappers (Chart.js, Recharts, ApexCharts)
│   ├─ /tables          # DataTable, EditableTable, PivotTable
│   ├─ /forms           # Formik/Yup or React Hook Form wrappers
│   ├─ /auth            # Login, MFA, Password Reset
│   ├─ /notifications   # Toasts, Snackbars, Alerts
│   ├─ /dialogs         # Confirmation, Info, Error dialogs
│   └─ /widgets         # Small reusable UI blocks (e.g., KPI cards)
├─ /features
│   ├─ /patient
│   │   ├─ /components
│   │   ├─ /pages
│   │   ├─ /hooks
│   │   ├─ /services
│   │   └─ /store
│   ├─ /appointment
│   ├─ /ehr
│   ├─ /billing
│   ├─ /pharmacy
│   ├─ /staff
│   ├─ /lab
│   ├─ /reporting
│   └─ /compliance
├─ /hooks
│   ├─ useAuth.ts
│   ├─ usePermissions.ts
│   └─ useTheme.ts
├─ /pages
│   ├─ /auth
│   ├─ /dashboard
│   ├─ /404.tsx
│   └─ /500.tsx
├─ /router
│   ├─ index.tsx
│   └─ routes.tsx
├─ /store
│   ├─ index.ts
│   ├─ rootReducer.ts
│   └─ middleware.ts
├─ /styles
│   ├─ global.css
│   ├─ theme.ts
│   └─ variables.scss
├─ /utils
│   ├─ api.ts
│   ├─ constants.ts
│   ├─ helpers.ts
│   └─ validation.ts
├─ /tests
│   ├─ /unit
│   ├─ /integration
│   └─ /e2e
├─ /config
│   ├─ env.ts
│   └─ constants.ts
└─ index.tsx
```

**Why this layout?**

| Layer | Responsibility | Benefits |
|-------|----------------|----------|
| `assets` | Static files | Centralised, versioned, easy to purge |
| `components` | UI primitives | Reusability, isolation |
| `features` | Domain‑specific modules | Keeps business logic encapsulated, supports lazy‑loading |
| `pages` | Route‑level containers | Keeps routing logic separate |
| `router` | Centralised route definitions | Easier to audit, guard, and test |
| `store` | Global state | Single source of truth, middleware for logging & auth |
| `styles` | Theme & global CSS | Consistent design tokens |
| `utils` | Helpers & API clients | DRY, testable utilities |
| `tests` | Test suites | Structured coverage |
| `config` | Environment & constants | Clear separation of dev/prod config |

---

## 2. Pages Required

| Page | Path | Owner | Description |
|------|------|-------|-------------|
| **Login** | `/login` | Auth | MFA, social logins, password reset |
| **Register** | `/register` | Auth | Self‑service patient registration |
| **Dashboard** | `/` | Core | Role‑based home screen |
| **Patient List** | `/patients` | Patient | Search, filter, pagination |
| **Patient Detail** | `/patients/:id` | Patient | Full medical history, vitals, imaging |
| **Appointment Scheduler** | `/appointments` | Appointment | Calendar view, booking flow |
| **Appointment Detail** | `/appointments/:id` | Appointment | Status, notes, reminders |
| **EHR Overview** | `/ehr/:patientId` | EHR | Clinical notes, lab results |
| **Billing** | `/billing` | Billing | Invoices, claims, payments |
| **Pharmacy Inventory** | `/pharmacy/inventory` | Pharmacy | Stock levels, reorder points |
| **Prescription** | `/pharmacy/prescriptions/:id` | Pharmacy | Verify, dispense, interaction check |
| **Staff Shifts** | `/staff/shifts` | Staff | Shift calendar, assignment |
| **Lab Orders** | `/lab/orders` | Lab | Order, receive, analyze |
| **Reports** | `/reports` | Reporting | Real‑time dashboards, export |
| **Compliance** | `/compliance` | Compliance | Audit logs, access reports |
| **Profile** | `/profile` | Core | Personal settings, MFA, password |
| **404** | `*` | Core | Not found |
| **500** | `/500` | Core | Server error |

**Navigation Flow**  
- **Doctor** → Dashboard → Patient List → Patient Detail → EHR → Lab Orders
- **Nurse** → Dashboard → Patient Detail → Vitals Update
- **Receptionist** → Dashboard → Appointment Scheduler
- **Pharmacist** → Dashboard → Pharmacy Inventory → Prescription
- **Patient** → Dashboard → My Appointments → My EHR → Secure Messaging
- **Admin** → Dashboard → Compliance → Reports

---

## 3. Reusable Components

| Category | Component | Props / Usage |
|----------|-----------|---------------|
| **Layout** | `Header`, `Sidebar`, `Drawer`, `Footer`, `Breadcrumbs` | `isOpen`, `onClose`, `currentRoute` |
| **Auth** | `LoginForm`, `RegisterForm`, `MFAForm` | `onSubmit`, `errors` |
| **Forms** | `Input`, `Select`, `DatePicker`, `FileUpload`, `FormGroup`, `FormError` | `label`, `value`, `onChange`, `validation` |
| **Tables** | `DataTable`, `EditableTable`, `ExportableTable` | `columns`, `data`, `onEdit`, `onDelete` |
| **Charts** | `LineChart`, `BarChart`, `PieChart`, `HeatMap` | `data`, `options`, `onHover` |
| **Dialogs** | `ConfirmationDialog`, `InfoDialog`, `ErrorDialog` | `title`, `message`, `onConfirm` |
| **Notifications** | `Toast`, `Snackbar`, `AlertBanner` | `type`, `message`, `duration` |
| **Widgets** | `KPICard`, `ProgressBar`, `StatusBadge`, `Avatar` | `value`, `label`, `status` |
| **Utilities** | `Loader`, `Skeleton`, `EmptyState`, `Pagination`, `SearchBar` | `size`, `text`, `onPageChange` |
| **Access** | `ProtectedRoute`, `RoleGate` | `requiredRoles`, `fallback` |
| **Theming** | `ThemeProvider`, `useTheme` | `theme`, `toggleTheme` |

> **Tip:** All UI primitives use **Tailwind CSS** (or **styled‑components** if you prefer CSS‑in‑JS) to keep styling consistent and highly customizable.

---

## 4. Routing Structure

```tsx
// src/router/routes.tsx
import { lazy } from 'react';
import { Navigate } from 'react-router-dom';
import { RoleGate } from '@/components/auth/ProtectedRoute';

const Login = lazy(() => import('@/pages/auth/Login'));
const Register = lazy(() => import('@/pages/auth/Register'));
const Dashboard = lazy(() => import('@/pages/dashboard/Dashboard'));
const PatientList = lazy(() => import('@/features/patient/pages/PatientList'));
const PatientDetail = lazy(() => import('@/features/patient/pages/PatientDetail'));
const AppointmentScheduler = lazy(() => import('@/features/appointment/pages/AppointmentScheduler'));
const AppointmentDetail = lazy(() => import('@/features/appointment/pages/AppointmentDetail'));
const Billing = lazy(() => import('@/features/billing/pages/Billing'));
const PharmacyInventory = lazy(() => import('@/features/pharmacy/pages/PharmacyInventory'));


## Database Schema



---

## Testing Strategy


TESTING STRATEGY

Unit Testing
- Service Layer Tests
- Repository Tests
- Utility Tests

Integration Testing
- API Integration Tests
- Database Integration Tests

API Testing
- Postman Collection
- Swagger Validation

Performance Testing
- Load Testing
- Stress Testing

Security Testing
- Authentication Testing
- Authorization Testing
- OWASP Testing

User Acceptance Testing
- End User Validation
- Business Workflow Validation



## Backend Code

Below is a **ready‑to‑clone starter kit** for the “Enterprise Hospital Management System” backend built with **FastAPI**.  
It covers everything you asked for – folder structure, models, routers, authentication, and database integration – while staying modular enough to grow into a full‑fledged hospital platform.

> **TL;DR**  
> - `app/` contains the core FastAPI application.  
> - `app/core/` holds config, authentication, and database helpers.  
> - `app/models/` defines SQLAlchemy ORM tables.  
> - `app/schemas/` contains Pydantic DTOs.  
> - `app/router/` splits the API into domain‑specific modules.  
> - `app/main.py` wires everything together.  
> - `alembic/` keeps migrations.  
> - `tests/` contains a minimal test harness.  

---

## 1. Folder Structure

```
enterprise-hospital-backend/
├── alembic/                 # Alembic migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py          # Settings + environment vars
│   │   ├── security.py        # JWT, password hashing, role checks
│   │   ├── database.py        # Async engine + session
│   │   └── deps.py            # FastAPI dependencies
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base.py            # Declarative base + common mixins
│   │   ├── patient.py
│   │   ├── appointment.py
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── staff.py
│   │   ├── prescription.py
│   │   ├── lab.py
│   │   └── billing.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── patient.py
│   │   ├── appointment.py
│   │   ├── user.py
│   │   ├── role.py
│   │   ├── staff.py
│   │   ├── prescription.py
│   │   ├── lab.py
│   │   └── billing.py
│   ├── router/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── patient.py
│   │   ├── appointment.py
│   │   ├── ehr.py
│   │   ├── billing.py
│   │   ├── pharmacy.py
│   │   ├── staff.py
│   │   ├── lab.py
│   │   ├── reporting.py
│   │   └── compliance.py
│   └── services/              # Business‑logic layer (optional)
│       ├── __init__.py
│       └── patient_service.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_auth.py
├── .env.example
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

> *Why async?*  
> The hospital platform is expected to handle many concurrent users (up to 10 k). FastAPI + `asyncpg` gives us a non‑blocking stack that scales horizontally with minimal resource overhead.

---

## 2. Core Configuration (`app/core/config.py`)

```python
# app/core/config.py
from pydantic import BaseSettings, PostgresDsn, validator
from pathlib import Path

class Settings(BaseSettings):
    # ---------- General ----------
    PROJECT_NAME: str = "Enterprise Hospital Management System"
    ENV: str = "development"
    DEBUG: bool = True

    # ---------- Database ----------
    DATABASE_URL: PostgresDsn
    DATABASE_ECHO: bool = False

    # ---------- JWT ----------
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60  # 1 hour

    # ---------- Security ----------
    PASSWORD_HASH_SCHEME: str = "bcrypt"
    MFA_ENABLED: bool = False

    # ---------- Misc ----------
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

    @validator("JWT_SECRET_KEY")
    def secret_key_len(cls, v):
        if len(v) < 32:
            raise ValueError("JWT_SECRET_KEY must be at least 32 characters long")
        return v

settings = Settings()
```

> Put your secrets in a `.env` file (ignored by Git).  
> Example `.env.example`:

```
DATABASE_URL=postgresql+asyncpg://user:pass@db:5432/hospital
JWT_SECRET_KEY=supersecretkeythatshouldbe32ormorecharacters
```

---

## 3. Database Layer (`app/core/database.py`)

```python
# app/core/database.py
import asyncio
from sqlalchemy.ext.asyncio import AsyncEngine, AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from .config import settings

engine: AsyncEngine = create_async_engine(
    settings.DATABASE_URL,
    echo=settings.DATABASE_ECHO,
    future=True,
)

async_session = sessionmaker(
    engine, class_=AsyncSession, expire_on_commit=False
)

async def get_session() -> AsyncSession:
    async with async_session() as session:
        yield session
```

---

## 4. Security & Authentication (`app/core/security.py`)

```python
# app/core/security.py
import jwt
from datetime import datetime, timedelta
from passlib.context import CryptContext
from typing import Optional

from .config import settings

pwd_context = CryptContext(schemes=[settings.PASSWORD_HASH_SCHEME], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)

def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        return payload
    except jwt.PyJWTError:
        return {}
```

> **Role‑based access** – we’ll add a simple `has_role` dependency.

```python
# app/core/deps.py
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from typing import List

from .database import get_session
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.user import User
from ..schemas.user import UserOut
from ..core.security import decode_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

async def get_current_user(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_session)) -> User:
    payload = decode_token(token)
    if "sub" not in payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication credentials")
    user = await db.get(User, payload["sub"])
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return user

def has_role(required_roles: List[str]):
    async def role_checker(user: User = Depends(get_current_user)):
        if not any(role in user.roles for role in required_roles):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Insufficient permissions")
        return user
    return role_checker
```

> The `User` model (see below) contains a `roles` JSONB column storing an array of strings (`["doctor", "nurse", ...]`).

---

## 5. ORM Models (`app/models/`)

### Base + Mixins

---

## Frontend Code

Below is a **starter kit** that you can drop into a fresh Next.js project and start hacking on.  
It covers:

| Section | What you’ll find |
|---------|-----------------|
| **Folder structure** | A clean, modular layout that follows the new `app/` router. |
| **Pages** | One route per module + shared auth pages. |
| **Components** | Re‑usable UI building blocks, a layout wrapper, and a few page‑specific widgets. |
| **Tailwind styling** | A minimal Tailwind config + global styles + dark‑mode support. |
| **API integration** | A generic `apiClient.ts` wrapper that talks to your backend (FHIR/HL7 endpoints, etc.). |

> **Tip** – The repo is written in **TypeScript** and uses **ESLint + Prettier** out‑of‑the‑box.  
> Feel free to swap to JavaScript if you prefer.

---

## 1️⃣ Folder Structure

```
enterprise-hospital-frontend/
├─ app/                     # Next.js 13+ app router
│   ├─ layout.tsx           # Root layout – Sidebar + Header
│   ├─ page.tsx             # Home / Dashboard
│   ├─ api/                 # API route mocks (optional)
│   ├─ auth/                # Auth pages (login, register, forgot)
│   ├─ patient/             # Patient module
│   │   ├─ page.tsx
│   │   ├─ [id]/page.tsx
│   │   ├─ components/
│   │   │   ├─ PatientForm.tsx
│   │   │   └─ PatientCard.tsx
│   ├─ appointment/         # Appointment module
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ AppointmentForm.tsx
│   ├─ ehr/                 # Electronic Health Records
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ EHRCard.tsx
│   ├─ billing/             # Billing & Insurance
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ InvoiceTable.tsx
│   ├─ pharmacy/            # Pharmacy & Inventory
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ PrescriptionForm.tsx
│   ├─ staff/               # Staff & Shift Management
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ ShiftScheduler.tsx
│   ├─ lab/                 # Laboratory & Imaging
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ LabOrderForm.tsx
│   ├─ reporting/           # Reporting & Analytics
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ ReportChart.tsx
│   ├─ compliance/          # Compliance & Security
│   │   ├─ page.tsx
│   │   └─ components/
│   │       └─ AuditLogTable.tsx
│   └─ globals.css          # Tailwind + global styles
├─ components/              # Shared UI components
│   ├─ Header.tsx
│   ├─ Sidebar.tsx
│   ├─ Card.tsx
│   ├─ Table.tsx
│   ├─ Modal.tsx
│   └─ Avatar.tsx
├─ lib/                     # Utility code
│   ├─ apiClient.ts         # Generic fetch wrapper
│   ├─ auth.ts              # Auth helpers (token, role, etc.)
│   └─ types.ts             # Shared TS types
├─ public/                  # Static assets
│   └─ favicon.ico
├─ styles/                  # Tailwind config + global styles
│   ├─ tailwind.css
│   ├─ globals.css
│   └─ tailwind.config.js
├─ .eslintrc.json
├─ .prettierrc
├─ next.config.js
├─ tsconfig.json
└─ README.md
```

> **Why this layout?**  
> * `app/` keeps routing close to the component tree.  
> * Each module has its own sub‑folder → easy to scale, test, and ship.  
> * Shared UI lives in `components/`, while module‑specific widgets live next to their pages.

---

## 2️⃣ Pages

> Every page is a **React component** exported from `app/*/page.tsx`.  
> The root `layout.tsx` wraps every page with the sidebar and header.

### `app/layout.tsx`

```tsx
import { ReactNode } from 'react';
import Header from '@/components/Header';
import Sidebar from '@/components/Sidebar';
import '@/styles/globals.css';

export const metadata = {
  title: 'Enterprise Hospital Management System',
  description: 'A comprehensive, scalable, and secure platform for hospital operations.',
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en" className="dark">
      <body className="font-sans antialiased bg-gray-100 dark:bg-gray-900">
        <Header />
        <div className="flex">
          <Sidebar />
          <main className="flex-1 p-6">{children}</main>
        </div>
      </body>
    </html>
  );
}
```

### `app/page.tsx` (Dashboard)

```tsx
export default function Dashboard() {
  return (
    <section>
      <h1 className="text-2xl font-semibold mb-4">Welcome to EHRMS</h1>
      <p className="text-gray-600 dark:text-gray-300">
        Quick overview of hospital performance.
      </p>
      {/* Add cards/graphs here */}
    </section>
  );
}
```

### Module pages – e.g. `app/patient/page.tsx`

```tsx
import { useEffect, useState } from 'react';
import { fetchPatients } from '@/lib/apiClient';
import PatientCard from './components/PatientCard';
import PatientForm from './components/PatientForm';

export default function PatientList() {
  const [patients, setPatients] = useState([]);

  useEffect(() => {
    async function load() {
      const data = await fetchPatients();
      setPatients(data);
    }
    load();
  }, []);

  return (
    <section>
      <h2 className="text-xl font-semibold mb-4">Patients</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {patients.map((p: any) => (
          <PatientCard key={p.id} patient={p} />
        ))}
      </div>
      <PatientForm />
    </section>
  );
}
```

> Repeat similar structure for `appointment`, `ehr`, `billing`, `pharmacy`, `staff`, `lab`, `reporting`, and `compliance`.

---

## 3️⃣ Components

### `components/Header.tsx`

```tsx
import Link from 'next/link';
import { useAuth } from '@/lib/auth';

export default function Header() {
  const { user, logout } = useAuth();

  return (
    <header className="flex items-center justify-between bg-white dark:bg-gray-800 shadow px-4 py-3">
      <Link href="/" className="text-xl font-bold text-indigo-600">
        EHRMS
      </Link>
      <nav className="flex items-center space-x-4">
        {user ? (
          <>
            <span className="text-gray-700 dark:text-gray-200">
              {user.name}
            </span>
            <button
              onClick={logout}
              className="text-red-600 hover:text-red-800"
            >
              Logout
            </button>
          </>
        ) : (
          <Link href="/auth/login" className="text-indigo-600">
            Login
          </Link>
        )}
      </nav>
    </header>
  );
}
```

### `components/Sidebar.tsx`

```tsx
import Link from 'next/link';
import { usePathname } from 'next/navigation';

const links = [
  { href: '/', label: 'Dashboard' },
  { href: '/patient', label: 'Patients' },
  { href: '/appointment', label: 'Appointments' },
  { href: '/ehr', label: 'EHR' },
  { href: '/billing', label: 'Billing' },
  {

