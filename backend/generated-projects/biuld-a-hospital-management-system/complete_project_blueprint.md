
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{'project_name': 'MedicarePlus Hospital Management System', 'overview': 'MedicarePlus is a scalable, secure, and fully integrated enterprise platform designed to streamline all core hospital operations—from patient registration and electronic health records to billing, pharmacy, laboratory, staff management, and advanced analytics. Leveraging modern microservices architecture, the system supports real-time data exchange, compliance with global healthcare regulations (HIPAA, GDPR, HL7, FHIR), and delivers a unified, user-friendly experience for clinicians, administrators, and patients.', 'modules': ['Patient Management', 'Appointment & Scheduling', 'Electronic Health Records (EHR)', 'Billing & Insurance', 'Pharmacy & Inventory', 'Laboratory Management', 'Staff & HR', 'Reporting & Analytics', 'Security & Compliance', 'Integration & APIs'], 'functional_requirements': ['Patient registration and demographic capture', 'Medical history and family history management', 'Appointment booking, rescheduling, and cancellation', 'Doctor and department assignment', 'Prescription creation, e-prescribing, and refill tracking', 'Laboratory test ordering, result entry, and flagging', 'Inventory tracking, reordering, and expiration management', 'Billing generation, insurance claim submission, and payment reconciliation', 'Staff scheduling, shift management, and role-based access control', 'Audit trail logging for all critical actions', 'Customizable reporting dashboards and KPI tracking', 'Data import/export (CSV, XML, HL7, FHIR)', 'Multilingual UI and localization', 'Offline mode for areas with intermittent connectivity', 'Mobile-responsive web and native mobile access'], 'non_functional_requirements': ['Performance: <2s response time for 95% of requests', 'Scalability: support 10,000 concurrent users with horizontal scaling', 'Availability: 99.9% uptime with automated failover', 'Security: HIPAA & GDPR compliant, end-to-end encryption, MFA, RBAC', 'Backup & Disaster Recovery: daily incremental backups, 7-day retention, DR site replication', 'Usability: intuitive UI, role-based dashboards, accessibility WCAG 2.1 AA', 'Maintainability: modular microservices, automated CI/CD pipelines', 'Extensibility: plugin architecture for third-party integrations', 'Interoperability: HL7 v2.x, FHIR DSTU3/4, DICOM support', 'Compliance: audit logging, data retention policies, regulatory reporting'], 'user_stories': ['As a receptionist, I want to quickly register new patients and generate QR-coded IDs so that I can streamline check-in processes.', 'As a doctor, I want to access a patient’s full EHR, including lab results and medication history, to make informed treatment decisions.', 'As a billing clerk, I want to automatically generate insurance claims and track claim status to reduce manual errors and improve reimbursement cycles.', 'As a pharmacist, I want to monitor inventory levels and receive alerts for low stock to prevent medication shortages.', 'As a lab technician, I want to order tests from the patient portal and receive results instantly in the patient’s chart for timely diagnosis.', 'As an administrator, I want to generate real-time occupancy and revenue dashboards to support strategic planning.']}

---

## Architecture

# MedicarePlus Hospital Management System – Architecture Blueprint  

> **Audience** – Senior architects, product owners, compliance officers, and technical leads.  
> **Scope** – High‑level design that satisfies the functional and non‑functional requirements listed in the brief.  
> **Assumptions** – The system will be deployed in a hybrid cloud environment (public cloud + on‑premise DR) and must comply with HIPAA, GDPR, HL7/FHIR, and DICOM standards.

---

## 1. Architecture Pattern

| Layer | Responsibility | Justification |
|-------|----------------|---------------|
| **API Gateway** | Single entry point for all clients (web, mobile, partner APIs). Handles routing, rate‑limiting, JWT validation, request/response transformation, and protocol translation (REST ↔ gRPC). | Centralised control, simplifies client logic, enforces security, and supports protocol‑agnostic services. |
| **Service Mesh** (Istio / Linkerd) | Traffic management, mutual TLS, observability, and policy enforcement between micro‑services. | Enhances security and resilience without changing service code. |
| **Micro‑services** (Domain‑Driven Design) | One service per bounded context (Patient, Appointment, EHR, Billing, Pharmacy, Lab, Staff, Reporting, Security, Integration). | Enables independent scaling, deployment, and technology choice. |
| **Event Bus** (Kafka) | Asynchronous communication for state changes, audit events, and integration with external systems (insurance, pharmacy, labs). | Decouples services, supports eventual consistency, and provides replayability for compliance. |
| **API Aggregator / CQRS** | Read‑side projections (materialised views) for dashboards, analytics, and mobile clients. | Improves performance for read‑heavy workloads and simplifies complex queries. |
| **Data Lake / Warehouse** (Snowflake / BigQuery) | Long‑term analytics, reporting, and machine‑learning pipelines. | Enables fast ad‑hoc queries and supports the reporting & analytics module. |
| **Database per Service** (Poly‑glot persistence) | Each service owns its data store(s) – relational, NoSQL, or time‑series. | Avoids cross‑service locking, simplifies scaling, and supports data‑model evolution. |
| **Cache Layer** (Redis) | Session caching, frequently accessed lookup tables (departments, drug master). | Reduces database load and keeps response times < 2 s. |
| **Identity & Access Management** (Keycloak) | OAuth2.0 / OpenID Connect, MFA, RBAC, and SSO. | Centralised authentication, audit, and policy enforcement. |
| **Compliance & Audit** | Dedicated audit service that aggregates logs, writes to immutable storage, and supports regulatory reporting. | Meets HIPAA/ GDPR audit‑log requirements. |

> **Diagram (textual)**  
> ```
> Client (Web/Mobile) → API Gateway → Service Mesh → [Micro‑services]
>                                      ↘
>                                     Kafka (Events)
>                                      ↘
>                                   Data Lake / Warehouse
> ```
> (Each arrow indicates the direction of data flow; bi‑directional arrows represent bidirectional interactions such as request/response and event streams.)

---

## 2. Recommended Frontend

| Technology | Rationale |
|------------|-----------|
| **React 17+** + **TypeScript** | Mature ecosystem, component reuse, strong typing, and excellent developer productivity. |
| **Next.js 14** (Server‑Side Rendering + Static Generation) | SEO‑friendly, supports API routes for serverless functions, and offers built‑in internationalisation (i18n). |
| **Redux Toolkit** (or Zustand) | State management for complex UI flows (e.g., appointment wizard, medication refill). |
| **Material‑UI (MUI)** + **React‑i18next** | Accessible, WCAG 2.1 AA compliant components, and ready localisation support. |
| **React‑Query** | Declarative data fetching, caching, optimistic updates, and automatic refetching. |
| **PWA (Progressive Web App)** | Offline mode, background sync, and push notifications for low‑connectivity zones. |
| **Testing** – Jest + React Testing Library + Cypress | Unit, integration, and end‑to‑end coverage. |
| **Mobile‑First** – responsive layout with Flexbox/Grid; optional native wrappers (React Native / Expo) for iOS/Android if a dedicated app is required. |

> **UI Patterns**  
> • Role‑based dashboards (Receptionist, Doctor, Billing, Pharmacy, Lab, Administrator).  
> • QR‑code generation for patient IDs (react‑qrcode-svg).  
> • Drag‑and‑drop scheduling (react‑beautiful‑dnd).  
> • Real‑time notifications (WebSocket via Socket.IO or server‑sent events).

---

## 3. Recommended Backend

| Service | Stack | Key Libraries / Frameworks |
|---------|-------|----------------------------|
| **Patient Service** | **Spring Boot 3.2** (Java 21) | Spring Data JPA, Hibernate, Validation, Lombok |
| **Appointment Service** | **NestJS** (Node.js 18, TypeScript) | TypeORM, BullMQ (queue), Swagger |
| **EHR Service** | **Go 1.22** | Go‑Fiber, GORM, Protobuf, gRPC |
| **Billing Service** | **Spring Boot** | Spring Batch, FHIR SDK, HL7 v2.x parser |
| **Pharmacy & Inventory Service** | **Spring Boot** | Spring Data MongoDB, RedisCache |
| **Lab Service** | **NestJS** | TypeORM, HL7/FHIR connectors |
| **Staff & HR Service** | **Go** | Go‑Fiber, PostgreSQL, Casbin for RBAC |
| **Reporting & Analytics Service** | **Python** (FastAPI) | Pandas, SQLAlchemy, Apache Arrow |
| **Security & Compliance Service** | **Spring Boot** | Spring Security, Keycloak adapter |
| **Integration & APIs Service** | **Node.js** | Express, Axios, FHIR & HL7 libraries |

> **Why this mix?**  
> • **Java/Spring**: Mature for transactional domains (patient, billing).  
> • **Go**: High‑performance, low‑memory footprint for real‑time services (EHR, Lab).  
> • **Node/NestJS**: Rapid development for CRUD‑heavy services (appointments, pharmacy).  
> • **Python**: Powerful data‑science stack for analytics.  

All services expose **REST** (JSON) and **gRPC** endpoints; the API Gateway negotiates protocol translation.

---

## 4. Database

| Data Domain | Database | Justification |
|-------------|----------|---------------|
| **Core transactional data** (Patients, Appointments, Billing, Staff, Pharmacy) | **PostgreSQL 15** (primary) | ACID compliance, JSONB for flexible attributes, built‑in GIS for location. |
| **Document‑oriented data** (Lab orders, EHR notes, imaging metadata) | **MongoDB 7** | Schema‑flexible, high write throughput, built‑in sharding. |
| **Time‑series/analytics** (Vitals, occupancy metrics) | **TimescaleDB** (PostgreSQL extension) | Native time‑series support, down‑sampling, retention policies. |
| **Cache** | **Redis 7** (cluster) | Session cache, lookup tables, rate‑limiting. |
| **Search** | **Elasticsearch 8** | Full‑text search for free‑text EHR notes, lab results. |
| **Immutable audit logs** | **Cassandra** or **Apache Hudi** on S3/Blob | Write‑once, read‑many, scalable retention. |
| **Data Lake** | **Snowflake** / **BigQuery** | Long‑term analytics, BI, ML pipelines. |

> **Data Governance**  
> • **Data retention policies** enforced by scheduled jobs (e.g., 7‑year retention for PHI).  
> • **Encryption

---

## Database Design

Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per minute (TPM): Limit 8000, Used 6926, Requested 3912. Please try again in 21.285s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}

---

## UI/UX Design

# MedicarePlus Hospital Management System – UI/UX Design Documentation  
*(Senior UI/UX Designer – Final Deliverable – 2026‑12‑06)*  

> **Purpose** – This document serves as the definitive UI/UX reference for the MedicarePlus platform. It covers every visual, interaction, and content decision that will guide designers, developers, and stakeholders through the creation of a consistent, accessible, and high‑performance hospital management experience.

> **Audience** – Product Owners, UI/UX Designers, Front‑End Engineers, QA, Accessibility & Compliance teams, and the Executive Steering Committee.

---

## 1. High‑Level Architecture

| Layer | Responsibility |
|-------|----------------|
| **Pages** | Surface content for each role (Receptionist, Doctor, Billing, Pharmacy, Lab, Admin). |
| **Navigation** | Role‑based routing, breadcrumbs, and contextual actions. |
| **Dashboard** | Real‑time KPI widgets, alerts, and drill‑downs. |
| **Components** | Reusable UI atoms, molecules, organisms (forms, tables, modals, etc.). |
| **Design System** | Brand guidelines, tokens, accessibility rules, and pattern library. |
| **User Journeys** | End‑to‑end flows for core user stories. |
| **Offline Mode** | Data sync, caching, and graceful degradation. |
| **Security UI** | MFA prompts, audit logs, role badges, etc. |
| **Localization** | Multilingual support, RTL, date/time formats. |
| **Accessibility** | WCAG 2.1 AA compliance, keyboard navigation, screen‑reader support. |

---

## 2. Pages

| Page | Primary Role(s) | Core Functionality | Key UI Elements |
|------|-----------------|--------------------|-----------------|
| **Login / MFA** | All | Authentication, 2‑FA, password reset | Email/Phone input, QR‑code scanner, “Remember me” |
| **Dashboard** | Admin, Doctor, Receptionist, Billing, Pharmacy, Lab | Role‑specific KPI widgets, alerts, quick‑actions | Card grid, notification bell, quick‑add buttons |
| **Patient Registration** | Receptionist | Capture demographics, family history, generate QR‑ID | Form wizard, photo upload, QR generator |
| **Patient Profile** | All | Full EHR view, lab results, medication, notes | Tabs (Vitals, Labs, Medications, History, Notes) |
| **Appointment Scheduler** | Receptionist, Doctor | Book, reschedule, cancel appointments | Calendar view, drag‑and‑drop, time‑zone selector |
| **Prescription Management** | Doctor, Pharmacy | Create, edit, refill prescriptions | Prescription form, drug lookup, e‑signature |
| **Lab Test Ordering** | Doctor, Lab Technician | Order tests, view results | Test catalog, order form, result timeline |
| **Inventory Dashboard** | Pharmacy | Stock levels, low‑stock alerts | Table, bar chart, reorder button |
| **Billing & Claims** | Billing Clerk | Generate bills, submit claims, track status | Bill preview, claim status timeline, payment reconciliation |
| **Staff Management** | Admin | Schedule shifts, role assignments, onboarding | Calendar, role badges, user list |
| **Reports & Analytics** | Admin | Custom dashboards, KPI export | Drag‑and‑drop widgets, filter panel, export CSV |
| **Settings / Compliance** | Admin | Audit logs, user permissions, data retention | Audit table, RBAC matrix, policy editor |
| **Help / Support** | All | Knowledge base, live chat, ticketing | Search bar, FAQ accordion, chat widget |
| **Offline Sync Status** | All | Show sync progress, error logs | Progress bar, retry button |

> **Note:** All pages share a common layout shell: top‑bar (logo, search, user avatar, notifications), left‑hand side navigation, main content area, and a bottom‑bar for status & help.

---

## 3. Navigation

### 3.1 Global Navigation

| Element | Purpose | Interaction |
|---------|---------|-------------|
| **Logo** | Brand identity, home link | Click → Dashboard |
| **Search Bar** | Global search (patients, staff, documents) | Type → Instant results (typeahead) |
| **Notifications** | System alerts, appointments, claims | Dropdown → Mark as read |
| **User Avatar** | Profile, settings, logout | Dropdown menu |
| **Language Switcher** | Multilingual UI | Dropdown → Locale change |
| **Help Icon** | Quick access to support | Opens chat / FAQ |

### 3.2 Side‑Bar (Role‑Based)

| Role | Primary Items | Sub‑Items |
|------|----------------|-----------|
| **Receptionist** | Patients, Appointments, Check‑In, Reports | Patient Search, New Registration, QR Scanner |
| **Doctor** | Patients, Appointments, EHR, Prescriptions, Lab | Patient List, Today’s Appointments, Prescription Wizard |
| **Billing Clerk** | Claims, Billing, Reports | New Claim, Claim Status, Payment Reconciliation |
| **Pharmacist** | Inventory, Prescriptions, Reorders | Stock Overview, Refill Requests, Low Stock |
| **Lab Technician** | Orders, Results, Quality Control | Pending Orders, Result Entry, QC Checklist |
| **Admin** | Staff, Reports, Settings, Compliance | User Management, Role Assignment, Audit Logs |

**Navigation Patterns**

- **Collapsible Sidebar** – expand/collapse to save screen real‑time.  
- **Breadcrumbs** – show hierarchy (e.g., *Dashboard > Patients > John Doe > Lab Results*).  
- **Contextual Action Bar** – appears above content for bulk actions (select rows → delete, export).  

### 3.3 Mobile Navigation

- **Hamburger Menu** – opens full‑screen drawer with role‑based items.  
- **Bottom Tab Bar** – for most common actions (Dashboard, Search, Profile).  

---

## 4. Dashboard Structure

| Dashboard | Target Role | Main Widgets | Interaction |
|-----------|-------------|--------------|-------------|
| **Admin Dashboard** | Admin | 1️⃣ Hospital Occupancy, 2️⃣ Revenue Trend, 3️⃣ Claims Processing, 4️⃣ Staff Utilization, 5️⃣ System Health | Hover → Tooltips, Click → Drill‑down reports |
| **Doctor Dashboard** | Doctor | 1️⃣ Upcoming Appointments, 2️⃣ Pending Lab Results, 3️⃣ New Prescriptions, 4️⃣ Patient Summary Cards | Swipe → Next patient, Click → Patient EHR |
| **Receptionist Dashboard** | Receptionist | 1️⃣ Queue, 2️⃣ New Registrations, 3️⃣ Check‑In Status, 4️⃣ Appointment Calendar | Drag‑and‑drop → Reschedule |
| **Billing Dashboard** | Billing Clerk | 1️⃣ Outstanding Claims, 2️⃣ Reconciliation Status, 3️⃣ Payment Pipeline, 4️⃣ Claim Trends | Click → Claim Detail |
| **Pharmacy Dashboard** | Pharmacist | 1️⃣ Stock Levels, 2️⃣ Reorder Alerts, 3️⃣ Dispensing Queue, 4️⃣ Prescription Fulfillment | Click → Reorder / Dispense |
| **Lab Dashboard** | Lab Technician | 1️⃣ Pending Orders, 2️⃣ Results Turnaround, 3️⃣ QC Pass Rate, 4️⃣ Equipment Status | Click → Order Detail |

**Widget Design**

- **Card Layout** – 2–3 columns, responsive.  
- **Progress Bars** – for KPIs (e.g., 70% of claims processed).  
- **Mini‑Charts** – sparkline, bar, pie.  
- **Alerts** – color‑coded (red for critical).  

---

## 5. Component Library

> **Atoms** – Basic UI primitives.  
> **Molecules** – Combinations of atoms.  
> **Organisms** – Page‑level components.

### 5.1 Atoms

| Component | Description | States

---

## Backend Design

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

---

## Frontend Design

# MedicarePlus Frontend Architecture Documentation  

> **Project**: *MedicarePlus Hospital Management System*  
> **Goal**: Deliver a secure, performant, and extensible web experience that powers clinicians, administrators, and patients while meeting all regulatory constraints (HIPAA, GDPR, HL7/FHIR, DICOM).

---

## 1. Frontend Folder Structure

```
/src
├─ /assets
│  ├─ /images
│  ├─ /icons
│  └─ /i18n          # Localization files
├─ /components        # Reusable UI widgets
│  ├─ /atoms          # Buttons, inputs, icons
│  ├─ /molecules      # Form groups, cards
│  └─ /organisms      # Complex UI blocks (tables, dashboards)
├─ /containers        # Page‑level components (layout + state)
├─ /features          # Feature‑specific modules
│  ├─ /patient
│  ├─ /appointment
│  ├─ /ehr
│  ├─ /billing
│  ├─ /pharmacy
│  ├─ /lab
│  ├─ /staff
│  ├─ /reporting
│  ├─ /security
│  └─ /integration
├─ /hooks             # Custom hooks
├─ /services          # API wrappers, auth, websocket
├─ /store             # Redux/RTK store, slices
├─ /styles            # Global styles, theme
├─ /utils             # Helpers, validators, constants
├─ /router            # React Router v6 config
├─ /tests             # Unit & integration tests
├─ index.tsx
└─ App.tsx
```

> *Why this layout?*  
> * **Feature‑centric**: keeps logic, components, and tests for each domain together.  
> * **Scalable**: adding a new module only requires a new folder under `/features`.  
> * **Clear separation**: UI components (`/components`) vs page containers (`/containers`) vs domain logic (`/features`).  

---

## 2. Pages Required

| Page | URL | Purpose | Role(s) |
|------|-----|---------|---------|
| **Login** | `/login` | MFA‑enabled authentication | All |
| **Dashboard** | `/` | Role‑based landing page with key KPIs | Admin, Doctor, Nurse, Receptionist, Patient |
| **Patient Registration** | `/patients/new` | Create new patient record + QR ID | Receptionist, Admin |
| **Patient List** | `/patients` | Search, filter, pagination | Receptionist, Doctor, Nurse, Admin |
| **Patient Detail** | `/patients/:id` | Full EHR, appointments, prescriptions | Doctor, Nurse, Patient |
| **Appointment Scheduler** | `/appointments` | Book, reschedule, cancel | Receptionist, Patient |
| **Appointment Detail** | `/appointments/:id` | View status, notes | Doctor, Nurse |
| **Prescription Management** | `/prescriptions` | Create & track e‑prescriptions | Doctor, Pharmacist |
| **Lab Orders** | `/lab/orders` | Order tests, view results | Lab Technician, Doctor |
| **Inventory Overview** | `/inventory` | Stock levels, alerts | Pharmacist, Admin |
| **Billing & Claims** | `/billing` | Generate claims, track status | Billing Clerk, Admin |
| **Staff Scheduling** | `/staff/schedule` | Shift planning | HR, Admin |
| **Reports** | `/reports` | Custom KPI dashboards | Admin, Analyst |
| **Compliance & Audit** | `/audit` | Event logs | Admin, Security Officer |
| **Settings / Profile** | `/settings` | User preferences, localization | All |
| **Offline Mode** | `/offline` | Data entry when disconnected | All (fallback UI) |

*Each page is a container that pulls data from the store or services and composes organisms from `/components`.*

---

## 3. Reusable Components

| Category | Component | Usage |
|----------|-----------|-------|
| **Atoms** | `Button`, `IconButton`, `Input`, `Select`, `DatePicker`, `ToggleSwitch`, `Spinner`, `Alert`, `Tooltip`, `Badge` | Basic UI building blocks |
| **Molecules** | `FormField`, `SearchBar`, `Pagination`, `TableHeader`, `Modal`, `CardHeader`, `IconLabel`, `Breadcrumb`, `LanguageSwitcher` | Combined atoms for common patterns |
| **Organisms** | `PatientTable`, `AppointmentCalendar`, `PrescriptionCard`, `LabResultTable`, `InventoryCard`, `ReportChart`, `DashboardWidget`, `Sidebar`, `Header`, `Footer`, `OfflineBanner` | Complex UI sections |
| **Templates** | `PageLayout`, `AuthLayout`, `DashboardLayout` | Consistent page scaffolding |
| **Utilities** | `useForm`, `useTable`, `usePagination`, `useDebounce`, `useLocalStorage`, `useAuth`, `useTranslation` | Hook‑based helpers |

> *Why component‑first?*  
> • Faster iteration on UI changes.  
> • Easier theming and accessibility compliance.  
> • Reuse across modules reduces duplication.

---

## 4. Routing Structure

```tsx
// src/router/routes.tsx
import { createBrowserRouter, RouterProvider, Outlet } from "react-router-dom";
import { AuthLayout, DashboardLayout, PageLayout } from "../components/layouts";
import { LoginPage, DashboardPage, PatientNewPage, PatientListPage, PatientDetailPage,
         AppointmentPage, AppointmentDetailPage, PrescriptionPage, LabOrdersPage,
         InventoryPage, BillingPage, StaffSchedulePage, ReportsPage, AuditPage,
         SettingsPage, OfflinePage } from "../containers";
import { RequireAuth, RequireRole } from "../hooks";

const router = createBrowserRouter([
  {
    path: "/login",
    element: <AuthLayout />,
    children: [{ index: true, element: <LoginPage /> }],
  },
  {
    path: "/",
    element: <RequireAuth><DashboardLayout /></RequireAuth>,
    children: [
      { index: true, element: <DashboardPage /> },

      // Patient Module
      { path: "patients", element: <PageLayout />, children: [
          { index: true, element: <PatientListPage /> },
          { path: "new", element: <RequireRole role="Receptionist"><PatientNewPage /></RequireRole> },
          { path: ":id", element: <PatientDetailPage /> },
        ] },

      // Appointment Module
      { path: "appointments", element: <PageLayout />, children: [
          { index: true, element: <AppointmentPage /> },
          { path: ":id", element: <AppointmentDetailPage /> },
        ] },

      // Prescription, Lab, Inventory, Billing, Staff, Reports, Audit, Settings, Offline
      { path: "prescriptions", element: <PrescriptionPage /> },
      { path: "lab/orders", element: <LabOrdersPage /> },
      { path: "inventory", element: <InventoryPage /> },
      { path: "billing", element: <BillingPage /> },
      { path: "staff/schedule", element: <StaffSchedulePage /> },
      { path: "reports", element: <ReportsPage /> },
      { path: "audit", element: <AuditPage /> },
      { path: "settings", element: <SettingsPage /> },
      { path: "offline", element: <OfflinePage /> },

      // Fallback
      { path: "*", element: <h1>404 Not Found</h1> },
    ],
  },
]);

export default () => <RouterProvider router={router} />;
```

*Key points*  
* `RequireAuth` guard ensures only authenticated users can access the dashboard.  
* `RequireRole` enforces RBAC per module.  
* `PageLayout` handles breadcrumb, page title, and content area.  

---

## 5. State Management Approach

| Layer | Tool | Responsibility |
|-------|------|----------------|
| **Global Store** | **Redux Toolkit (RTK)** with **RTK Query** | • Centralized state for user auth, role, UI flags. <br>• RTK Query handles caching, polling, and optimistic updates for API calls. |
| **Feature Slices** | RTK slices per module | • Patient slice, appointment slice, etc. <br>• Each slice contains reducers, thunks, and selectors. |
| **Local State** | React `useState` / `useReducer` | • Component‑level UI state (e.g., modal open, form drafts). |
| **Context** | `React.Context` for theming and language | • Lightweight global values that rarely change. |

### Why RTK + RTK Query?

* **Zero‑boilerplate** for async actions.  
* Built‑in **cache** and **invalidations** – crucial for real‑time updates (e.g., lab results).  
* **DevTools** integration for debugging.  
* **TypeScript** support ensures type safety across modules.

---

## 6. Dashboard Design

| Section | Widget | Data Source | Interaction |
|---------|--------|-------------|-------------|
| **Occupancy** | Bed/Room Occupancy Chart | `/
