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