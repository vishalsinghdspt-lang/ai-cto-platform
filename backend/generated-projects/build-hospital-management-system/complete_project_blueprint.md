
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{'project_name': 'Enterprise Hospital Management System', 'overview': 'A comprehensive, scalable, and secure platform designed to streamline hospital operations, enhance patient care, and facilitate data-driven decision making. The system integrates patient registration, appointment scheduling, electronic medical records, billing, inventory, staff management, and analytics, ensuring compliance with healthcare regulations and industry best practices.', 'modules': ['Patient Management', 'Appointment Scheduling', 'Electronic Health Records (EHR)', 'Billing & Insurance', 'Pharmacy & Inventory', 'Staff & Role Management', 'Laboratory & Radiology', 'Reporting & Analytics', 'Security & Compliance', 'Integration & APIs'], 'functional_requirements': ['Register new patients and update demographic information', 'Schedule, reschedule, and cancel appointments with calendar integration', 'Maintain comprehensive patient medical histories, including diagnoses, medications, allergies, and lab results', 'Generate and process invoices, accept payments, and handle insurance claims', 'Track medication inventory, manage prescriptions, and control stock levels', 'Assign roles and permissions to staff, manage schedules, and track attendance', 'Record, analyze, and report laboratory and radiology test results', 'Provide real-time dashboards and KPI reports for administrators', 'Implement role-based access control, audit trails, and data encryption', 'Integrate with external systems (labs, pharmacies, insurance providers) via HL7/FHIR APIs'], 'non_functional_requirements': ['Scalability: support up to 10,000 concurrent users', 'Availability: 99.9% uptime with failover mechanisms', 'Performance: response time < 2 seconds for 95% of transactions', 'Security: OWASP Top 10 compliance, HIPAA/BREACH protection, data encryption at rest and in transit', 'Usability: intuitive UI, multi-language support, ADA compliance', 'Maintainability: modular architecture, automated testing, CI/CD pipelines', 'Extensibility: plugin framework for future modules', 'Backup & Recovery: daily incremental backups, 7-day retention, disaster recovery plan', 'Compliance: GDPR, HIPAA, ISO 27001, local health regulations'], 'user_stories': ['As a receptionist, I want to register a new patient quickly so that I can reduce waiting time for appointments.', 'As a doctor, I want to view a patient’s complete medical history before consultation to make informed decisions.', 'As a lab technician, I want to upload test results to the patient’s record so that they can be accessed by the treating physician.', 'As a billing clerk, I want to generate invoices and submit insurance claims automatically to reduce paperwork.', 'As a pharmacist, I want to check medication inventory levels before prescribing to avoid stockouts.', 'As an administrator, I want to generate monthly revenue reports to monitor financial performance.', 'As an IT manager, I want to audit user activities to ensure compliance with security policies.', 'As a nurse, I want to receive alerts for critical lab results to provide timely care.', 'As a system integrator, I want to expose secure APIs for third-party EHR integration.', 'As a patient, I want to view my appointment schedule and medical records online for convenience.']}

---

## Architecture

# Enterprise Hospital Management System – Architecture Blueprint  
*(Senior Software Architect – 2026)*  

---

## 1. Architecture Pattern  
**Hybrid Micro‑Service + Server‑Side Rendered (SSR) Monolith for Core Modules + Event‑Driven Integration Layer**

| Layer | Rationale | Key Technologies |
|-------|-----------|------------------|
| **Presentation** | SSR for highly regulated, data‑heavy pages (EHR, billing) to guarantee low latency and SEO‑friendly rendering. SPA for dynamic, high‑frequency interactions (appointment calendar, inventory dashboards). | React (Next.js), Angular (for legacy modules), SvelteKit (optional). |
| **API Gateway** | Central entry point, handles routing, rate‑limiting, API versioning, and cross‑cutting concerns (CORS, logging). | Kong, Istio, or AWS API Gateway. |
| **Micro‑services** | Each core domain (Patient, Appointment, Billing, Pharmacy, Lab, Staff, Reporting, Security) runs as an independent service. Enables independent scaling, CI/CD, and fault isolation. | Spring Boot, .NET Core, Node.js (NestJS), or Go. |
| **Event Bus** | Decouples services, supports eventual consistency, audit logging, and real‑time notifications. | Kafka (high‑throughput, durable), RabbitMQ (for low‑latency commands). |
| **Shared Libraries** | Domain models, validation, DTOs, and common utilities. | Maven/Gradle/ npm packages. |
| **Data Layer** | Polyglot persistence – relational for core transactional data, NoSQL for analytics, and time‑series DB for monitoring. | PostgreSQL + TimescaleDB, MongoDB, InfluxDB. |
| **Security & Compliance** | Dedicated security service for auth, audit, and encryption key rotation. | Keycloak, Vault, OpenID Connect, OAuth2.0. |
| **CI/CD & DevOps** | Automated pipelines for build, test, lint, security scanning, and blue‑green deployments. | GitHub Actions/Bitbucket Pipelines, Docker, Helm, ArgoCD. |

> **Why hybrid?**  
> • SSR guarantees fast first‑paint for critical pages (e.g., patient record lookup).  
> • SPA gives rich interactivity for modules that need real‑time updates (e.g., lab dashboards).  
> • Micro‑services enable scaling and resilience for high‑traffic domains (appointments, billing).  

---

## 2. Recommended Frontend

| Feature | Technology | Justification |
|---------|------------|---------------|
| **Framework** | **React + Next.js** (SSR + SSG) | Mature ecosystem, server‑side rendering, built‑in API routes, static export for public pages. |
| **State Management** | **Redux Toolkit** or **React Query** (for server state) | Predictable state, caching, optimistic updates, and built‑in devtools. |
| **Component Library** | **MUI (Material‑UI)** with custom theme + **Storybook** | ADA compliance, multi‑language support, reusable components, accessible out‑of‑the‑box. |
| **Internationalization** | **react-i18next** | Runtime language switching, pluralization, and date formatting. |
| **Accessibility** | **axe-core** + **@axe-core/react** | Automated accessibility checks in CI. |
| **Testing** | **Jest + React Testing Library** | Unit & integration tests. |
| **Analytics** | **Google Analytics 4** + **Amplitude** (with GDPR opt‑in) | Real‑time dashboards for administrators. |

> **Why React + Next.js?**  
> • SEO‑friendly SSR for compliance dashboards.  
> • Incremental Static Regeneration (ISR) for rarely changing data (e.g., staff directories).  
> • Rich ecosystem for accessibility and internationalization.  

---

## 3. Recommended Backend

| Domain | Language / Framework | Notes |
|--------|---------------------|-------|
| **Patient Service** | **Spring Boot (Java 21)** | Mature, strong type safety, integration with HL7/FHIR libraries. |
| **Appointment Service** | **NestJS (Node.js)** | Event‑driven, built‑in CQRS, WebSocket support for real‑time calendar updates. |
| **Billing Service** | **.NET 8 (C#)** | Strong support for financial calculations, built‑in support for HL7/CCD. |
| **Pharmacy Service** | **Go (Echo)** | Low latency, high concurrency for inventory checks. |
| **Lab & Radiology Service** | **Python (FastAPI)** | Easy integration with scientific libraries, async I/O for file uploads. |
| **Staff Service** | **Spring Boot** | Reuse of security libraries, role‑based access. |
| **Reporting & Analytics Service** | **Python (Airflow + Pandas)** | Batch jobs, scheduled reporting, data pipelines. |
| **Security & Compliance Service** | **Keycloak + Vault** | Central auth, SSO, encryption key rotation. |

> **Why polyglot?**  
> • Choose the right tool for the job: Java for heavy lifting, Go for high‑concurrency, Python for data science.  
> • Keeps services lightweight, reduces runtime footprint, and allows teams to pick their language stack.  

---

## 4. Database

| Data Domain | DB Type | Reason | Schema |
|-------------|---------|--------|--------|
| **Core Transactions** | **PostgreSQL 15 + TimescaleDB** | ACID, strong relational integrity, time‑series extension for audit logs. | ER diagram for Patients, Appointments, Billing, Inventory, Staff. |
| **EHR & Documents** | **MongoDB 7** | Flexible schema for unstructured clinical notes, imaging metadata. | Document store per patient, with reference to relational tables. |
| **Analytics** | **ClickHouse** | Columnar store for fast aggregation, KPI dashboards. | Materialized views for revenue, occupancy, lab turnaround. |
| **Cache** | **Redis 7** | Session store, rate limiting, real‑time notification cache. | Key‑value pairs for active appointments, inventory alerts. |
| **Search** | **Elasticsearch 8** | Full‑text search on clinical notes, prescriptions, lab reports. | Indexes for patient names, diagnosis codes. |

> **Data Governance**  
> • All data at rest encrypted (AES‑256) using Vault‑managed keys.  
> • Field‑level encryption for PHI in MongoDB.  
> • Regular schema migrations via Flyway (PostgreSQL) and Liquibase (MongoDB).  

---

## 5. Authentication & Authorization

| Layer | Technology | Role |
|-------|------------|------|
| **Identity Provider** | **Keycloak** (OpenID Connect, OAuth2) | Single Sign‑On (SSO) for web, mobile, and APIs. |
| **Access Control** | **Fine‑grained RBAC + ABAC** | Roles: Receptionist, Doctor, Lab Tech, Billing Clerk, Pharmacist, Administrator, IT Manager. |
| **Token Management** | **JWT** (short‑lived) + **Refresh Tokens** (rotated) | Stateless API auth, minimal server load. |
| **Multi‑Factor** | **TOTP + SMS / Email** | Optional MFA for privileged roles. |
| **Audit** | **Keycloak Audit Events** + **Kafka** | Immutable event stream for compliance. |
| **Client Credentials** | **OAuth2 Client Credentials** | Service‑to‑service calls (micro‑services). |

> **Compliance**  
> • All tokens signed with RSA‑PKCS#1 v1.5, rotated quarterly.  
> • GDPR consent flag stored per user.  

---

## 6. Security

| Area | Measures | Tools |
|------|----------|-------|
| **OWASP Top 10** | Input validation, CSRF tokens, CSP headers, secure headers, rate limiting | OWASP ZAP, Snyk, Helmet (Node), Spring Security |
| **HIPAA/Breach** | Encryption at rest & transit, audit trails, role‑based access, incident response plan | Vault, Keycloak, Splunk, PagerDuty |
| **Data Encryption** | AES‑256, TLS 1.3, HSM integration | HashiCorp Vault, AWS KMS |
| **Network** | VPC isolation, private subnets, NAT gateways, firewall rules | Terraform, AWS Security Groups |
| **Penetration Testing** | Quarterly external tests, bug bounty | HackerOne |
| **Compliance** | GDPR, ISO 27001, local regulations | ISO 27001 certification process, data residency controls |
| **Logging & Monitoring** | Centralized logs (ELK stack), metrics (Prometheus), alerts (Grafana) | Loki, Alertmanager |

> **Incident Response**  
> • 24/7 SOC with defined playbooks.  
> • Automated isolation of compromised services via Kubernetes NetworkPolicy.  

---

## 7. Deployment

| Environment | Platform | Orchestration | CI/CD | Observability |
|-------------|----------|---------------|-------|---------------|
| **Development** | Docker Desktop | Docker Compose | GitHub Actions | local Prometheus + Grafana |
| **Staging** | AWS EKS (Fargate) | Helm + ArgoCD | GitHub Actions

---

## Database Design

# Enterprise Hospital Management System – Database Design Documentation  
*(Senior Database Architect – 2026)*  

---

## 1. Overview

| Layer | Purpose | Technology | Notes |
|-------|---------|------------|-------|
| **Core Transactions** | Patient, Appointment, Billing, Inventory, Staff | **PostgreSQL 15 + TimescaleDB** | ACID, relational integrity, time‑series audit |
| **Clinical Documents** | EHR notes, imaging metadata | **MongoDB 7** | Schema‑flexible, field‑level encryption |
| **Analytics & Reporting** | KPI dashboards, ad‑hoc analytics | **ClickHouse** | Columnar, ultra‑fast aggregation |
| **Cache & Session** | Real‑time state, rate‑limiting | **Redis 7** | In‑memory, cluster‑enabled |
| **Search** | Full‑text search on clinical text | **Elasticsearch 8** | Distributed search, near‑real‑time |

The relational layer is the single source of truth for all **core domain** data.  All other stores are either **event‑driven replicas** (e.g., ClickHouse, Elasticsearch) or **document stores** (MongoDB) that reference the relational entities via stable identifiers (UUIDs).

---

## 2. Database Type & Rationale

| Domain | DB Type | Reason |
|--------|---------|--------|
| **Core Transactions** | **PostgreSQL 15 + TimescaleDB** | Mature ACID engine, powerful JSON/JSONB support, native time‑series extension for audit logs |
| **EHR & Documents** | **MongoDB 7** | Schema‑flexible, allows nested clinical notes, imaging metadata; field‑level encryption for PHI |
| **Analytics** | **ClickHouse** | Columnar OLAP, lightning‑fast aggregations for dashboards |
| **Cache** | **Redis** | Low‑latency key‑value store for session, rate‑limit, real‑time notifications |
| **Search** | **Elasticsearch** | Full‑text search, fuzzy matching, multi‑field indexing |

---

## 3. Schema Design

> **All relational tables use a surrogate **`UUID`** as the primary key.**  
> **Timestamps are stored in UTC** (`TIMESTAMP WITH TIME ZONE`).  
> **Soft‑delete** is handled via a `deleted_at` nullable column where needed.

### 3.1. Core Tables

| Table | Purpose | Primary Key | Foreign Keys | Notes |
|-------|---------|-------------|--------------|-------|
| **patients** | Master patient record | `patient_id` (UUID) | — | Holds demographics; immutable once created |
| **appointments** | Scheduled encounters | `appointment_id` (UUID) | `patient_id → patients`, `staff_id → staff`, `location_id → locations` | Partitioned by `appointment_date` |
| **staff** | Clinical & non‑clinical staff | `staff_id` (UUID) | — | `role` column (enum) |
| **locations** | Physical rooms / clinics | `location_id` (UUID) | — | `room_number` |
| **billing** | Charges & payments | `billing_id` (UUID) | `appointment_id → appointments`, `patient_id → patients` | Partitioned by `billing_date` |
| **inventory** | Pharmacy / lab supplies | `inventory_id` (UUID) | `supplier_id → suppliers` | `stock_level` |
| **suppliers** | Vendors for inventory | `supplier_id` (UUID) | — | |
| **audit_logs** | Timeseries audit of critical actions | `log_id` (BIGSERIAL) | `patient_id → patients (nullable)`, `staff_id → staff (nullable)` | TimescaleDB hypertable |
| **roles** | RBAC definitions | `role_id` (UUID) | — | |
| **permissions** | Fine‑grained permissions | `permission_id` (UUID) | `role_id → roles` | |
| **patient_documents** | Reference to MongoDB documents | `doc_id` (UUID) | `patient_id → patients` | Stores `mongo_ref` (ObjectId) |

### 3.2. Relationships

```
patients (1) ──< appointments (many) >── staff (1)
patients (1) ──< billing (many) >── appointments (1)
appointments (1) ──< billing (1)
staff (1) ──< appointments (many)
staff (1) ──< roles (many)
roles (1) ──< permissions (many)
inventory (1) ──< inventory_transactions (many)
suppliers (1) ──< inventory (many)
audit_logs (many) ──< patients (optional)
audit_logs (many) ──< staff (optional)
```

### 3.3. Primary Keys

| Table | PK | Type | Generation |
|-------|----|------|------------|
| patients | `patient_id` | `UUID` | `gen_random_uuid()` |
| appointments | `appointment_id` | `UUID` | `gen_random_uuid()` |
| staff | `staff_id` | `UUID` | `gen_random_uuid()` |
| locations | `location_id` | `UUID` | `gen_random_uuid()` |
| billing | `billing_id` | `UUID` | `gen_random_uuid()` |
| inventory | `inventory_id` | `UUID` | `gen_random_uuid()` |
| suppliers | `supplier_id` | `UUID` | `gen_random_uuid()` |
| audit_logs | `log_id` | `BIGSERIAL` | Auto‑increment |
| roles | `role_id` | `UUID` | `gen_random_uuid()` |
| permissions | `permission_id` | `UUID` | `gen_random_uuid()` |
| patient_documents | `doc_id` | `UUID` | `gen_random_uuid()` |

### 3.4. Foreign Keys

| FK | Source | Target | On Delete | On Update |
|----|--------|--------|-----------|-----------|
| `appointments.patient_id` | `appointments` | `patients(patient_id)` | `RESTRICT` | `CASCADE` |
| `appointments.staff_id` | `appointments` | `staff(staff_id)` | `SET NULL` | `CASCADE` |
| `appointments.location_id` | `appointments` | `locations(location_id)` | `SET NULL` | `CASCADE` |
| `billing.appointment_id` | `billing` | `appointments(appointment_id)` | `RESTRICT` | `CASCADE` |
| `billing.patient_id` | `billing` | `patients(patient_id)` | `RESTRICT` | `CASCADE` |
| `inventory.supplier_id` | `inventory` | `suppliers(supplier_id)` | `SET NULL` | `CASCADE` |
| `patient_documents.patient_id` | `patient_documents` | `patients(patient_id)` | `CASCADE` | `CASCADE` |
| `roles.permission_id` | `permissions` | `roles(role_id)` | `CASCADE` | `CASCADE` |

> **Note**: All FK constraints are **deferred** where necessary to support bulk loads (e.g., patient import).  

### 3.5. Indexing Strategy

| Table | Index | Purpose | Type |
|-------|-------|---------|------|
| **patients** | `idx_patients_last_name` | Search by name | B‑tree |
|  | `idx_patients_dob` | Age‑based queries | B‑tree |
|  | `idx_patients_ssn` | Unique constraint | B‑tree (unique) |
| **appointments** | `idx_appointments_date` | Range scans for scheduling | B‑tree |
|  | `idx_appointments_patient_id` | Fast lookup per patient | B‑tree |
|  | `idx_appointments_staff_id` | Staff‑specific calendars | B‑

---

## UI/UX Design

# Enterprise Hospital Management System – UI/UX Documentation  
*(Prepared by a Senior UI/UX Designer)*  

> **Audience:** Product managers, developers, QA, stakeholders, and future designers.  
> **Format:** Markdown (ready for Confluence, Notion, or any documentation platform).  
> **Scope:** High‑level architecture + detailed design artifacts for the first release.  

---

## 1. Pages (Screen Inventory)

| Module | Page | Purpose / Key Features | Primary User(s) |
|--------|------|------------------------|-----------------|
| **Patient Management** | **Patient List** | View, search, filter, sort patients. | Receptionist, Doctor, Nurse |
| | **Patient Detail** | Full demographic, vitals, medical history, allergies, medications, lab results, appointments. | Receptionist, Doctor, Nurse |
| | **Patient Registration** | Form to capture new patient data, auto‑populate from ID, capture consent. | Receptionist |
| | **Patient Search** | Quick search bar with autocomplete. | Receptionist |
| **Appointment Scheduling** | **Calendar View** | Full‑calendar with drag‑drop rescheduling. | Receptionist, Doctor, Nurse |
| | **Appointment List** | List view of upcoming/past appointments. | Receptionist |
| | **Appointment Detail** | Slot details, patient, doctor, room, notes. | Receptionist, Doctor |
| **Electronic Health Records (EHR)** | **Medical History** | Timeline of diagnoses, procedures, medications. | Doctor, Nurse |
| | **Medication Prescriptions** | Prescribe, edit, renew, check inventory. | Doctor, Pharmacist |
| | **Allergies & Conditions** | Add/update patient allergies. | Doctor, Nurse |
| | **Lab & Radiology Results** | Upload, view, annotate results. | Lab Technician, Doctor |
| **Billing & Insurance** | **Invoice List** | View pending/paid invoices. | Billing Clerk |
| | **Invoice Detail** | Itemized charges, insurance claim status. | Billing Clerk |
| | **Insurance Claim** | Auto‑populate claim forms, submit, track status. | Billing Clerk |
| **Pharmacy & Inventory** | **Inventory Dashboard** | Stock levels, reorder alerts. | Pharmacist |
| | **Prescription Fulfilment** | Verify prescription, update stock. | Pharmacist |
| | **Medication Catalog** | Add/edit medication, batch, expiry. | Pharmacist |
| **Staff & Role Management** | **Staff Directory** | View staff profiles, roles, schedules. | Admin |
| | **Role Assignment** | Assign permissions, create custom roles. | Admin |
| | **Attendance Tracker** | Clock‑in/out, absentee reports. | Admin, HR |
| **Laboratory & Radiology** | **Lab Queue** | Pending tests, priority, status. | Lab Technician |
| | **Radiology Queue** | Pending scans, priority, status. | Radiology Technician |
| | **Result Upload** | Scan upload, OCR, auto‑populate results. | Lab Technician, Radiology Technician |
| **Reporting & Analytics** | **Dashboard (Admin)** | KPIs: revenue, occupancy, staff utilization. | Administrator |
| | **Custom Reports** | Filter by date, department, user. | Administrator |
| | **Export & Share** | CSV, PDF, email. | Administrator |
| **Security & Compliance** | **Audit Log** | User activity, changes, alerts. | IT Manager |
| | **Compliance Settings** | GDPR, HIPAA settings, consent logs. | IT Manager |
| **Integration & APIs** | **API Console** | Test, document, manage keys. | System Integrator |
| | **External Systems** | Manage connections (labs, insurers). | System Integrator |
| **Patient Portal** | **Patient Dashboard** | Appointments, test results, messages. | Patient |
| | **Profile Settings** | Update contact info, preferences. | Patient |
| | **Health Records** | Download PDFs, share with providers. | Patient |

> **Note**: All pages are responsive (desktop, tablet, mobile) and support multi‑language (English, Spanish, Arabic, etc.) and ADA compliance.

---

## 2. Navigation

### 2.1 Global Navigation (Desktop)

| Area | Component | Behavior |
|------|-----------|----------|
| **Top Bar** | • Logo (click → home) <br>• Global Search (patient/appointment) <br>• Notifications bell (alerts, lab results) <br>• User avatar + profile menu (settings, logout) | Persistent across all pages. |
| **Side Menu** | • Collapsible accordion <br>• Sections: Dashboard, Patients, Appointments, EHR, Pharmacy, Billing, Lab, Reports, Settings | Highlight current module, lazy load sub‑menus. |
| **Breadcrumb** | • Shows current path (e.g., “Patients > John Doe > Medical History”) | Clickable to navigate up. |
| **Footer** | • Quick links (Help, Privacy, Terms) <br>• Contact support | Fixed at bottom. |

### 2.2 Mobile Navigation

| Area | Component | Behavior |
|------|-----------|----------|
| **Hamburger Menu** | Opens side drawer with same structure as desktop. | Full‑screen overlay. |
| **Bottom Tab Bar** | • Dashboard <br>• Patients <br>• Appointments <br>• Messages <br>• Profile | Context‑aware icons (highlight active). |
| **Pull‑to‑Refresh** | For list pages (e.g., Appointment List). | Refresh data. |

### 2.3 Contextual Navigation

* **Patient Detail**: Tab bar inside page: Overview | History | Medications | Lab Results | Appointments |
* **Appointment Detail**: Actions button → Reschedule, Cancel, Add Notes.
* **Billing**: Tabs: Invoices | Claims | Payment History.

---

## 3. Dashboard Structure

### 3.1 Admin Dashboard (Default Landing)

| Widget | Description | Data Source | Refresh Interval |
|--------|-------------|-------------|------------------|
| **Revenue Snapshot** | Total revenue, pending, paid, overdue | Billing API | Live |
| **Patient Volume** | Daily/weekly/monthly patients | Patient DB | Live |
| **Bed Occupancy** | Current vs. capacity | Hospital Beds API | Live |
| **Staff Utilization** | Hours logged vs. scheduled | Attendance API | Live |
| **Alerts** | Critical lab results, inventory low | Event streams | Live |
| **Quick Actions** | New Patient, Schedule Appointment, Create Invoice | N/A | Static |

### 3.2 Doctor Dashboard

| Widget | Description |
|--------|-------------|
| **Today’s Schedule** | List of appointments with patient names, time, room. |
| **Pending Lab Results** | Auto‑highlight critical values. |
| **Patient Quick Access** | Search bar + recent patients. |
| **Messages** | Secure messaging with nurses, lab techs. |

### 3.3 Nurse Dashboard

| Widget | Description |
|--------|-------------|
| **Shift Summary** | Current shift, upcoming tasks. |
| **Vital Alerts** | Real‑time vitals, critical thresholds. |
| **Medication Administration** | Pending meds, patient list. |
| **Lab Results** | New results needing review. |

### 3.4 Pharmacist Dashboard

| Widget | Description |
|--------|-------------|
| **Inventory Levels** | Low stock alerts, reorder suggestions. |
| **Prescription Queue** | Pending prescriptions to dispense. |
| **Medication Alerts** | Drug interactions, allergies. |

### 3.5 Lab Technician Dashboard

| Widget | Description |
|--------|-------------|
| **Test Queue** | Pending tests, priority. |
| **Upload Results** | Quick upload panel. |
| **Instrument Status** | Real‑time machine health. |

### 3.6 Patient Portal Dashboard

| Widget | Description |
|--------|-------------|
| **Upcoming Appointments** | Calendar snippet. |
| **Recent Lab Results** | Summary with links to full reports. |
| **Messages** | Secure messaging with providers. |
| **Health Summary** | BMI, vitals trend. |

---

## 4. Components

> All components follow **Atomic Design** (Atoms → Molecules → Organisms → Templates → Pages).

### 4.1 Atoms

| Component | Description | Usage

---

## Backend Design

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

---

## Frontend Design

# Enterprise Hospital Management System – Front‑End Architecture  
> *A scalable, secure, and user‑friendly SPA built with React 17+ (or Next.js 13+), TypeScript, and modern tooling.*

---

## 1. Frontend Folder Structure

```
/src
 ├─ /assets
 │    ├─ images/
 │    ├─ icons/
 │    └─ styles/          # global SCSS / CSS modules
 ├─ /components          # reusable UI primitives
 │    ├─ Button/
 │    │   ├─ Button.tsx
 │    │   └─ Button.module.scss
 │    ├─ Input/
 │    ├─ Modal/
 │    ├─ Table/
 │    ├─ Card/
 │    ├─ Chart/
 │    ├─ Calendar/
 │    ├─ Form/
 │    ├─ Notification/
 │    └─ ...
 ├─ /features             # domain‑specific feature modules (ducks)
 │    ├─ patient/
 │    │   ├─ api.ts
 │    │   ├─ slice.ts
 │    │   ├─ selectors.ts
 │    │   ├─ types.ts
 │    │   └─ PatientPage.tsx
 │    ├─ appointment/
 │    ├─ ehr/
 │    ├─ billing/
 │    ├─ pharmacy/
 │    ├─ staff/
 │    ├─ lab/
 │    ├─ analytics/
 │    ├─ security/
 │    └─ integration/
 ├─ /hooks
 │    ├─ useAuth.ts
 │    ├─ useApi.ts
 │    └─ usePermissions.ts
 ├─ /layout
 │    ├─ AppLayout.tsx
 │    ├─ Sidebar.tsx
 │    ├─ Header.tsx
 │    └─ Footer.tsx
 ├─ /pages               # Next.js pages or React Router routes
 │    ├─ index.tsx
 │    ├─ login.tsx
 │    ├─ register.tsx
 │    ├─ dashboard/
 │    │    └─ index.tsx
 │    ├─ patient/
 │    │    ├─ [id]/
 │    │    │    └─ index.tsx
 │    │    └─ new.tsx
 │    ├─ appointment/
 │    ├─ ehr/
 │    ├─ billing/
 │    ├─ pharmacy/
 │    ├─ staff/
 │    ├─ lab/
 │    ├─ analytics/
 │    ├─ security/
 │    └─ integration/
 ├─ /services            # API client, auth, analytics
 │    ├─ apiClient.ts
 │    ├─ authService.ts
 │    └─ analyticsService.ts
 ├─ /store               # Redux Toolkit store & middleware
 │    ├─ configureStore.ts
 │    └─ rootReducer.ts
 ├─ /styles
 │    ├─ theme.ts
 │    ├─ global.scss
 │    └─ variables.scss
 ├─ /utils
 │    ├─ date.ts
 │    ├─ format.ts
 │    └─ validation.ts
 ├─ /i18n
 │    ├─ en.json
 │    ├─ es.json
 │    └─ index.ts
 └─ /types
      ├─ index.d.ts
      └─ api.d.ts
```

> *Why this structure?*  
> • **Feature‑centric** (`/features`) keeps domain logic together.  
> • **Reusable components** in `/components` keep UI consistent.  
> • **Pages** are thin wrappers that pull in feature components.  
> • **Hooks** expose cross‑cutting concerns.  
> • **Store** is a single source of truth with Redux Toolkit.  

---

## 2. Pages Required

| Page | Description | Path |
|------|-------------|------|
| **Login** | Auth form, MFA support | `/login` |
| **Register Patient** | Quick‑add form for receptionists | `/patient/new` |
| **Patient Detail** | Full medical history, tabs | `/patient/:id` |
| **Appointment Scheduler** | Calendar view, booking modal | `/appointment` |
| **EHR Overview** | Patient chart, labs, meds | `/ehr/:patientId` |
| **Billing & Insurance** | Invoice list, claim submit | `/billing` |
| **Pharmacy Inventory** | Stock dashboard, reorder alerts | `/pharmacy` |
| **Staff Management** | CRUD, role assignment | `/staff` |
| **Lab / Radiology** | Test upload, result view | `/lab` |
| **Analytics Dashboard** | KPI cards, charts | `/analytics` |
| **Security Audit** | Log viewer, user actions | `/security/audit` |
| **API Explorer** | Admin tool for integration | `/integration/api` |
| **Dashboard Home** | Landing page after login | `/dashboard` |
| **Profile / Settings** | User preferences, language | `/settings` |

> *Routing is nested under `/dashboard` for authenticated users; public routes (`/login`, `/register`) are guarded.*

---

## 3. Reusable Components

| Component | Props | Use‑Case |
|-----------|-------|----------|
| **Button** | `variant`, `size`, `icon`, `loading` | Primary actions, form submits |
| **Input** | `label`, `type`, `validation`, `autoComplete` | Forms across modules |
| **Modal** | `title`, `onClose`, `size`, `children` | Confirmation dialogs, form pop‑ups |
| **Table** | `columns`, `data`, `actions`, `pagination` | List views (patients, invoices, staff) |
| **Card** | `title`, `subtitle`, `actions` | Dashboard widgets |
| **Chart** | `type`, `data`, `options` | KPI graphs (Revenue, Bed Occupancy) |
| **Calendar** | `events`, `onSelectSlot`, `onEventClick` | Appointment scheduling |
| **Form** | `schema`, `onSubmit`, `initialValues` | Dynamic forms (patient registration, staff creation) |
| **Notification** | `type`, `message`, `duration` | Toasts, alerts |
| **Breadcrumb** | `items` | Navigation context |
| **LanguageSwitcher** | `current`, `options`, `onChange` | Multi‑language support |
| **ThemeToggle** | `current`, `onToggle` | Light/dark mode |

> All components are **type‑safe** (TS) and **styled** via CSS Modules or a utility‑first CSS framework (TailwindCSS) for rapid theming.

---

## 4. Routing Structure

Using **React Router v6** (or Next.js file‑based routing):

```
/login                -> PublicRoute
/register             -> PublicRoute
/dashboard            -> AuthRoute
   /dashboard          -> DashboardHome
   /patient
      /new             -> PatientRegisterPage
      /:id             -> PatientDetailPage
   /appointment
      /new             -> AppointmentForm
      /:id             -> AppointmentDetail
   /ehr/:patientId     -> EHRPage
   /billing
   /pharmacy
   /staff
   /lab
   /analytics
   /security/audit
   /integration/api
/settings              -> AuthRoute
```

**Route Guards**  
- `AuthRoute` checks JWT & permissions via `useAuth`.  
- `RoleRoute` (e.g., `AdminRoute`) ensures role‑based access for admin pages.

**Lazy Loading**  
- Use `React.lazy` + `Suspense` for feature modules to reduce bundle size.

---

## 5. State Management Approach

| Layer | Responsibility | Tool | Reason |
|-------|----------------|------|--------|
| **Global Store** | User auth, permissions, theme, language | **Redux Toolkit** (RTK) + `createAsyncThunk` | Predictable state, devtools, time‑travel |
| **Feature Slices** | CRUD data (patients, appointments, invoices, etc.) | RTK slices | Keeps reducers local, auto‑generated actions |
| **Side Effects** | API calls, websockets | RTK Query (built into RTK) | Caching, optimistic updates, polling |
| **Local UI State** | Modals, form errors, UI toggles | **React Context** or component state | Avoids bloating global store |
| **Real‑Time** | Lab alerts, inventory changes | **Socket.io** or **SignalR** client | Push notifications |

> **Example** – `patientSlice.ts`

```ts
export const
