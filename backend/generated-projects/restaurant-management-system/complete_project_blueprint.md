
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{'project_name': 'Enterprise Restaurant Management System (ERMS)', 'overview': 'ERMS is a comprehensive, cloud‑based platform designed to streamline all facets of restaurant operations, from front‑of‑house reservations and table management to back‑of‑house inventory tracking, staff scheduling, and advanced analytics. Built on microservices architecture, the system offers seamless integration with POS devices, mobile ordering apps, and third‑party delivery services, delivering a unified experience for staff, managers, and guests while ensuring compliance with industry standards and scalability for multi‑location chains.', 'modules': ['Reservation & Table Management', 'Order & Kitchen Display System', 'Inventory & Procurement Management', 'Staff & Shift Scheduling', 'Point‑of‑Sale (POS) & Billing', 'Reporting & Business Intelligence', 'Customer Relationship Management (CRM)', 'Payment Gateway & Fraud Prevention', 'Mobile App & Web Portal', 'Third‑Party Delivery Integration'], 'functional_requirements': ['Allow guests to make real‑time reservations with table availability display.', 'Enable staff to assign tables, manage seating, and track table status via mobile devices.', 'Provide a digital menu with dynamic pricing, modifiers, and nutritional information.', 'Support order creation, modification, and cancellation from front‑of‑house terminals.', 'Synchronize orders with a Kitchen Display System (KDS) for real‑time preparation tracking.', 'Automate inventory consumption calculations and trigger purchase orders when stock falls below thresholds.', 'Facilitate staff scheduling, time‑clocking, and role‑based access control.', 'Generate detailed invoices, split bills, and process multiple payment methods securely.', 'Integrate with major payment gateways and implement tokenization for card data.', 'Produce real‑time dashboards for sales, inventory levels, and labor costs.', 'Provide a customer portal for loyalty rewards, feedback, and personalized offers.', 'Enable multi‑location support with shared and location‑specific data segregation.', 'Offer API endpoints for third‑party delivery services and external reporting tools.', 'Maintain audit logs for all critical transactions and changes.'], 'non_functional_requirements': ['Performance: System must support 10,000 concurrent users with <2 seconds response time for core operations.', 'Scalability: Auto‑scale horizontally to handle peak lunch/dinner traffic without downtime.', 'Availability: 99.99% uptime SLA with automated failover and disaster recovery.', 'Security: Comply with PCI DSS for payment data, GDPR for customer data, and implement role‑based access controls.', 'Usability: Intuitive UI/UX with minimal training required; support for multiple languages and accessibility standards (WCAG 2.1 AA).', 'Maintainability: Modular codebase with CI/CD pipelines, automated testing, and comprehensive documentation.', 'Reliability: Data consistency across distributed services using eventual consistency patterns and conflict resolution.', 'Compliance: Adhere to local health and safety regulations, labor laws, and data residency requirements.', 'Interoperability: RESTful APIs with JSON payloads, support for SOAP if required by legacy systems.', 'Backup: Daily incremental and weekly full backups with encrypted storage.'], 'user_stories': [{'title': 'Guest makes a reservation', 'description': 'As a guest, I want to book a table online so that I can guarantee a seat at my preferred time.'}, {'title': 'Server assigns a table', 'description': 'As a server, I want to assign a guest to an available table from my mobile device so that I can manage seating efficiently.'}, {'title': 'Kitchen staff receives order updates', 'description': 'As a kitchen staff member, I want to view orders on a KDS in real‑time so that I can prepare dishes promptly.'}, {'title': 'Manager monitors inventory levels', 'description': 'As a manager, I want to see real‑time inventory dashboards so that I can reorder supplies before stock runs out.'}, {'title': 'Customer pays with mobile wallet', 'description': 'As a customer, I want to pay my bill using a mobile wallet so that I can avoid carrying cash.'}, {'title': 'Staff schedules shifts', 'description': 'As a staff manager, I want to create and publish shift schedules so that employees can view their upcoming hours.'}, {'title': 'Reporting on daily sales', 'description': 'As a finance officer, I want to generate a daily sales report so that I can track revenue against targets.'}]}

---

## Architecture

# Enterprise Restaurant Management System (ERMS) – Architecture Overview  
**Prepared by:** Senior Software Architect  
**Date:** 07‑Dec‑2026  

---

## 1. Architecture Pattern  

| Pattern | Rationale | Key Characteristics |
|---------|-----------|---------------------|
| **Micro‑Service + API‑Gateway** | 1. Independent evolution of modules (Reservation, KDS, Inventory, etc.)<br>2. Clear ownership for teams<br>3. Enables polyglot persistence and technology choices | • Service isolation via containers<br>• Service discovery (Consul, Eureka)<br>• Circuit‑breaker (Hystrix / Resilience4j)<br>• Centralized API gateway (Kong, Istio, or Spring Cloud Gateway) |
| **Event‑Driven & CQRS** | 1. High throughput and decoupling for order, inventory, and billing flows<br>2. Enables eventual consistency across services | • Event bus (Kafka / Pulsar)<br>• Command & Query separation per service<br>• Event sourcing for audit & replay |
| **Domain‑Driven Design (DDD)** | 1. Aligns codebase with business concepts (Reservation, Menu, Order, Inventory)<br>2. Facilitates bounded contexts | • Aggregates, Value Objects, Repositories, Domain Events |
| **Serverless for Ephemeral Workloads** | 1. Cost‑effective for reporting, scheduled jobs, webhook handlers | • AWS Lambda / Azure Functions / GCP Cloud Functions |

---

## 2. Recommended Frontend  

| Layer | Technology | Why |
|-------|------------|-----|
| **Web Portal** | **React** (Next.js) | • Rich component ecosystem<br>• Server‑Side Rendering (SSR) for SEO & fast first paint<br>• Built‑in API routing, image optimization |
| **Mobile Apps** | **Flutter** (Dart) | • Single codebase for iOS & Android<br>• Native performance, offline support (local storage, sync) |
| **POS & KDS UI** | **Electron + Vue.js** | • Desktop‑grade experience, touch‑optimized UI<br>• Easy integration with hardware peripherals |
| **Accessibility & Localization** | WCAG 2.1 AA, i18n (react‑i18next, flutter_localizations) | • Multi‑language support, screen‑reader friendly |

**UI/UX Principles**

* Consistent design system (Material‑UI / Vuetify)  
* Minimal training – context‑aware onboarding & tooltips  
* Responsive layouts for tablets, kiosks, and mobile devices  

---

## 3. Recommended Backend  

| Service | Language / Framework | Notes |
|---------|----------------------|-------|
| **Reservation & Table Management** | **Java / Spring Boot** | Mature ecosystem, strong type safety, integration with Kafka |
| **Order & KDS** | **Node.js / NestJS** | Event‑driven, lightweight, high concurrency |
| **Inventory & Procurement** | **C# / .NET 8** | LINQ, EF Core, strong tooling for domain logic |
| **Staff & Shift Scheduling** | **Python / FastAPI** | Fast prototyping, async support |
| **POS & Billing** | **Go** | Low latency, compiled binaries |
| **Reporting & BI** | **Python / Pandas + Apache Superset** | Data‑heavy analytics, ad‑hoc queries |
| **CRM & Loyalty** | **Ruby on Rails** | Convention over configuration, rapid iteration |
| **Payment Gateway** | **Java / Spring Security + Braintree SDK** | PCI‑DSS compliance, tokenization |
| **Mobile App & Web API Gateway** | **Node.js / Express** | Unified entry point, rate‑limiting, JWT validation |
| **Delivery Integration** | **Java / Spring Cloud** | REST + SOAP adapters |

All services expose **REST** (JSON) by default; optional **gRPC** for high‑throughput internal calls.  

---

## 4. Database & Persistence  

| Data Domain | Primary Store | Secondary / Cache | Justification |
|-------------|---------------|-------------------|---------------|
| **Reservations / Tables** | **PostgreSQL** | Redis (TTL cache for table availability) | ACID, relational constraints |
| **Orders / KDS** | **MongoDB** (document) | Redis (pub/sub for real‑time updates) | Flexible schema, high write throughput |
| **Inventory / Procurement** | **PostgreSQL** | Redis (in‑memory counters) | Strong consistency, transactional updates |
| **Staff & Scheduling** | **PostgreSQL** | Redis (session store) | Role‑based access, audit logs |
| **Payments** | **PostgreSQL** (encrypted columns) | | PCI‑DSS compliant |
| **Analytics & BI** | **ClickHouse** | | Column‑store for fast aggregations |
| **CRM & Loyalty** | **Cassandra** | | Event sourcing, high write scalability |
| **Audit & Logs** | **Elasticsearch** | | Full‑text search, Kibana dashboards |

**Data Integration**

* Event sourcing: all state changes emitted to Kafka → downstream services consume
* Change‑Data‑Capture (Debezium) for real‑time sync across stores

---

## 5. Authentication & Authorization  

| Mechanism | Implementation | Notes |
|-----------|----------------|-------|
| **User Identity** | **Keycloak** (OpenID Connect) | Central SSO, user federation, MFA |
| **Service‑to‑Service** | **JWT + Mutual TLS** | Short‑lived access tokens, signed by Keycloak |
| **Role‑Based Access Control** | **OPA (Open Policy Agent)** | Fine‑grained policies for each micro‑service |
| **Customer Authentication** | **OAuth 2.0 + Social Logins** | Google, Apple, Facebook, Apple Pay for mobile wallet |
| **Session Management** | **Redis** | Fast lookup, TTL expiration |

**Security Hardening**

* HTTPS everywhere (TLS 1.3)  
* HSTS, CSP, X‑Content‑Type‑Options  
* Rate‑limiting, IP whitelisting for admin endpoints  
* Audit trail in PostgreSQL + Elasticsearch  

---

## 6. Security & Compliance  

| Requirement | Controls | Tools |
|-------------|----------|-------|
| **PCI‑DSS** | Tokenization, PCI‑DSS validated payment flow, encryption at rest | Stripe / Braintree SDK, Vault for secrets |
| **GDPR** | Data minimization, consent management, right to be forgotten | Consent module, GDPR‑ready data deletion scripts |
| **Role‑Based Access** | RBAC + OPA | Keycloak, OPA |
| **Encryption** | TLS, AES‑256 for DB columns, HashiCorp Vault for secrets | Vault, Kubernetes Secrets |
| **Vulnerability Management** | Static code analysis, dependency scanning, container image scanning | SonarQube, Snyk, Trivy |
| **Incident Response** | SIEM integration (ELK Stack), automated alerting | Kibana, Prometheus Alertmanager |

---

## 7. Deployment & Operations  

| Layer | Platform | Tooling |
|-------|----------|---------|
| **Infrastructure** | **AWS** (EKS, Fargate, RDS, Aurora, DynamoDB, S3, CloudWatch) | IaC via Terraform |
| **CI/CD** | **GitHub Actions / GitLab CI** | Build, test, scan, push to ECR |
| **Observability** | **Prometheus + Grafana**, **ELK Stack** | Metrics, logs, dashboards |
| **Service Mesh** | **Istio** | Traffic shaping, mutual TLS, policy enforcement |
| **Configuration Management** | **Helm** | Release pipelines, versioned charts |
| **Secrets** | **AWS Secrets Manager** | Rotating credentials |
| **Backup** | **AWS Backup** + **S3 Glacier** | Daily incremental, weekly full, encryption |
| **Disaster Recovery** | Multi‑AZ, cross‑region replication | DR plan, failover scripts |

**Deployment Cadence**

* Blue/Green for critical services (POS, Payment)  
* Canary releases for new features (CRM, Analytics)  
* Automated rollback on health‑check failures  

---

## 8. Scalability Plan  

| Dimension | Strategy | Metrics |
|-----------|----------|---------|
| **Horizontal Scaling** | Kubernetes HPA (CPU/Memory thresholds), EKS node groups | 95 % CPU < 70 % |
| **Stateless Services** | All services stateless; session stored in Redis | Zero downtime deployments |
| **Cache Layer** | Redis cluster for hot data (table availability, menu) | 99.9 % cache hit rate |
| **Event Bus** | Kafka partitions per topic, auto‑scaling brokers | Throughput > 10k events/sec |
| **Database** | Read replicas, sharding for MongoDB, Aurora Serverless for PostgreSQL | Query latency < 200 ms |
| **Load Balancer** | Application Load Balancer (ALB) + Global Accelerator | 99.99 % SLA |
| **Burst Handling** | Autoscaling with pre‑warm nodes, spot

---

## Database Design

# Enterprise Restaurant Management System (ERMS) – Database Design Specification  
**Prepared by:** Senior Database Architect  
**Date:** 07‑Dec‑2026  

---

## 1. Database Type

| Domain | Primary Store | Rationale |
|--------|---------------|-----------|
| **Reservations, Tables, Staff, Payments, Loyalty, Audit** | **PostgreSQL 15** | ACID, strong relational constraints, advanced indexing, native JSONB support for semi‑structured data. |
| **Orders & KDS** | **MongoDB 7.0** (document) | Flexible schema, high write throughput, built‑in change streams for real‑time updates. |
| **Inventory & Procurement** | **PostgreSQL 15** | Transactional updates, complex joins for stock reconciliation. |
| **Analytics & BI** | **ClickHouse 23.1** | Column‑store for fast aggregations on historical data. |
| **CRM & Loyalty (event‑driven)** | **Cassandra 4.0** | High write scalability, eventual consistency for customer events. |

> **Key decision:** PostgreSQL is the backbone for all transactional data that requires strong consistency and referential integrity. MongoDB is used where the schema is fluid and write‑heavy (orders). Secondary caches (Redis) are used for hot look‑ups (table availability, menu items).

---

## 2. Tables & Core Schema

Below is the core relational schema that lives in PostgreSQL.  (MongoDB collections are defined in section 4.)

| Table | Purpose | Notes |
|-------|---------|-------|
| **restaurant** | Stores restaurant‑wide configuration (branding, tax rates, etc.). | One‑to‑many with `branch`. |
| **branch** | Physical location of the restaurant. | FK → `restaurant`. |
| **table** | Physical tables in a branch. | FK → `branch`. |
| **reservation** | Table reservations (time, party size, status). | FK → `branch`, `customer`. |
| **customer** | Guest profile (name, contact, preferences). | FK → `branch` (for loyalty). |
| **menu_category** | Category of menu items (Appetizer, Main, Dessert). | |
| **menu_item** | Individual dish or beverage. | FK → `menu_category`, `branch`. |
| **order** | Customer order header. | FK → `branch`, `customer`, `table` (nullable). |
| **order_item** | Line items in an order. | FK → `order`, `menu_item`. |
| **inventory_item** | Stock item (ingredient, packaging). | FK → `branch`. |
| **inventory_transaction** | Stock movements (receive, issue, adjust). | FK → `inventory_item`, `branch`. |
| **staff** | Employee record. | |
| **shift** | Staff shift schedule. | FK → `staff`, `branch`. |
| **payment** | Payment transaction. | FK → `order`, `customer`. |
| **loyalty_program** | Loyalty program definition. | |
| **loyalty_account** | Customer loyalty balance. | FK → `customer`, `loyalty_program`. |
| **audit_log** | Immutable audit trail. | |
| **role** | RBAC roles. | |
| **user** | System users (admins, POS operators). | FK → `role`. |

> **MongoDB Collections**  
> *orders* (document per order, includes nested `items`, `kds_status`, `timestamps`).  
> *kds_events* (real‑time updates for kitchen display).  

---

## 3. Relationships (Cardinality)

| Table | Related Table | Cardinality | Notes |
|-------|---------------|-------------|-------|
| `restaurant` | `branch` | 1 → N | |
| `branch` | `table` | 1 → N | |
| `branch` | `reservation` | 1 → N | |
| `branch` | `order` | 1 → N | |
| `branch` | `inventory_item` | 1 → N | |
| `branch` | `shift` | 1 → N | |
| `branch` | `loyalty_program` | 1 → N | |
| `customer` | `reservation` | 1 → N | |
| `customer` | `order` | 1 → N | |
| `customer` | `payment` | 1 → N | |
| `customer` | `loyalty_account` | 1 → 1 | |
| `menu_category` | `menu_item` | 1 → N | |
| `menu_item` | `order_item` | 1 → N | |
| `order` | `order_item` | 1 → N | |
| `inventory_item` | `inventory_transaction` | 1 → N | |
| `staff` | `shift` | 1 → N | |
| `order` | `payment` | 1 → 1 (or 0 if unpaid) | |
| `order` | `loyalty_account` | 1 → 1 (for points) | |

---

## 4. Primary Keys

| Table | Primary Key |
|-------|-------------|
| `restaurant` | `restaurant_id` (UUID) |
| `branch` | `branch_id` (UUID) |
| `table` | `table_id` (UUID) |
| `reservation` | `reservation_id` (UUID) |
| `customer` | `customer_id` (UUID) |
| `menu_category` | `category_id` (UUID) |
| `menu_item` | `item_id` (UUID) |
| `order` | `order_id` (UUID) |
| `order_item` | `order_item_id` (UUID) |
| `inventory_item` | `inventory_item_id` (UUID) |
| `inventory_transaction` | `transaction_id` (UUID) |
| `staff` | `staff_id` (UUID) |
| `shift` | `shift_id` (UUID) |
| `payment` | `payment_id` (UUID) |
| `loyalty_program` | `program_id` (UUID) |
| `loyalty_account` | `account_id` (UUID) |
| `audit_log` | `audit_id` (BIGSERIAL) |
| `role` | `role_id` (UUID) |
| `user` | `user_id` (UUID) |

> UUIDs are generated in the application layer (or via `gen_random_uuid()` in Postgres) to avoid key collisions across shards and to support eventual merges.

---

## 5. Foreign Keys

| Table | FK Column | References | On Delete | On Update |
|-------|-----------|------------|-----------|-----------|
| `branch` | `restaurant_id` | `restaurant(restaurant_id)` | CASCADE | CASCADE |
| `table` | `branch_id` | `branch(branch_id)` | CASCADE | CASCADE |
| `reservation` | `branch_id` | `branch(branch_id)` | CASCADE | CASCADE |
| `reservation` | `customer_id` | `customer(customer_id)` | SET NULL | CASCADE |
| `order` | `branch_id` | `branch(branch_id)` | CASCADE | CASCADE |
| `order` | `customer_id` | `customer(customer_id)` | SET NULL | CASCADE |
| `order` | `table_id` | `table(table_id)` | SET NULL | CASCADE |
| `order_item` | `order_id` | `order(order_id)` | CASCADE | CASCADE |
| `order_item` | `item_id` | `menu_item(item_id)` | SET NULL | CASCADE |
| `menu_item` | `category_id` | `menu_category(category_id)` | SET NULL | CASCADE |
| `menu_item

---

## UI/UX Design

# Enterprise Restaurant Management System (ERMS) – UI/UX Design Blueprint  
*(Senior UI/UX Designer – Full‑stack, end‑to‑end design system & experience documentation)*  

---

## 1. Pages (Content Map)

| # | Module | Page | Primary Purpose | Key Features |
|---|--------|------|-----------------|--------------|
| 1 | **Guest Experience** | **Home / Landing** | First touchpoint for guests (mobile & web) | Search, “Reserve Now”, “Order Now”, “Login / Register” |
| 2 |  | **Reservation** | Create / edit reservations | Calendar picker, real‑time table map, guest details, loyalty points |
| 3 |  | **Reservation Confirmation** | Confirmation & QR/Link | QR for check‑in, email/SMS summary |
| 4 |  | **Menu** | Browse digital menu | Category tabs, filters, modifiers, nutritional info, dynamic pricing |
| 5 |  | **Order Cart** | Review & edit order | Item list, quantity, modifiers, total, split‑bill toggle |
| 6 |  | **Payment** | Secure checkout | Multiple payment methods, mobile wallet, coupon, loyalty redemption |
| 7 |  | **Order History** | Past orders & re‑order | Order details, status, re‑order button |
| 8 |  | **Customer Portal** | Loyalty & feedback | Points balance, offers, feedback form, profile settings |
| 9 | **Front‑of‑House (FOH)** | **Login / Role‑Based Dashboard** | Quick access to FOH tools | Role badges, notifications |
| 10 |  | **Table Management** | View & assign tables | Real‑time table status map, drag‑and‑drop assignment |
| 11 |  | **Order Management** | Create / edit orders from POS | Table selector, menu search, modifiers, order status |
| 12 |  | **Kitchen Display System (KDS)** | Real‑time order view | Order cards, prep status, time stamps |
| 13 | **Back‑of‑House (BOH)** | **Login / Role‑Based Dashboard** | Quick access to BOH tools | Role badges, notifications |
| 14 |  | **Inventory Dashboard** | Real‑time stock levels | Charts, alerts, reorder triggers |
| 15 |  | **Procurement** | Purchase orders & vendor management | PO creation, vendor list, approval workflow |
| 16 |  | **Staff Scheduling** | Shift planning | Calendar view, drag‑drop assignment, notifications |
| 17 |  | **Time‑Clock** | Clock‑in/out | Biometric / RFID / manual |
| 18 |  | **Analytics** | Sales, labor, inventory dashboards | Interactive charts, drill‑downs, export |
| 19 |  | **Reports** | Scheduled & on‑demand reports | PDF/Excel export, filters, scheduling |
| 20 | **Admin** | **Login / Super‑Admin Dashboard** | System‑wide settings | User management, role config, audit logs |
| 21 |  | **Settings** | System configuration | Payment gateway, tax rules, localization, branding |
| 22 |  | **Audit Log** | Activity history | Filterable log, export |
| 23 |  | **API & Integration** | Manage endpoints, webhooks | OAuth tokens, test console |
| 24 |  | **Help & Support** | Knowledge base & live chat | Search, FAQ, ticketing |

> **Note:** Pages 1‑8 are *guest‑facing*, 9‑18 are *staff‑facing*, 20‑23 are *admin‑facing*. Each page is responsive and accessible (WCAG 2.1 AA).

---

## 2. Navigation Architecture

### 2.1 Global Navigation

| Area | Primary Nav | Secondary Nav | Mobile Adaptation |
|------|-------------|---------------|-------------------|
| **Guest** | Top‑bar: Home, Menu, Reservations, Order History, My Account | Footer: About, Contact, Terms, Privacy, Accessibility | Hamburger → Side‑panel (stacked) |
| **FOH** | Top‑bar: Dashboard, Tables, Orders, KDS, Settings | Sidebar: Quick links (Tables, Orders, KDS) | Sidebar collapses → Drawer |
| **BOH** | Top‑bar: Dashboard, Inventory, Procurement, Scheduling, Analytics | Sidebar: Inventory, Procurement, Scheduling, Analytics | Sidebar collapses → Drawer |
| **Admin** | Top‑bar: Dashboard, Users, Settings, Audit, API | Sidebar: Users, Roles, Audit, API | Sidebar collapses → Drawer |

### 2.2 Breadcrumbs & Contextual Nav

- Breadcrumbs appear on all pages except the landing page.  
- Contextual tabs appear within modules (e.g., **Inventory** → “Dashboard”, “Stock Levels”, “Reorder History”).  

### 2.3 User‑Role Flow

- **Guest** → Landing → Reservation / Menu → Order → Payment → Confirmation.  
- **FOH** → Dashboard → Table → Order → KDS → Payment.  
- **BOH** → Dashboard → Inventory → Procurement / Scheduling → Analytics.  
- **Admin** → Dashboard → Users → Settings → Audit.

---

## 3. Dashboard Structure

### 3.1 Common Elements (Across All Dashboards)

| Element | Purpose | Interaction |
|---------|---------|-------------|
| **Header** | Brand logo, user avatar, notifications, language selector | Click → profile, logout |
| **Sidebar** | Primary navigation | Expand / collapse |
| **Main Content** | Dynamic cards / widgets | Hover → tooltip, click → drill‑down |
| **Footer** | Legal links, help | Static |

### 3.2 Module‑Specific Widgets

| Module | Widget | Data Source | Interaction |
|--------|--------|-------------|-------------|
| **Reservation** | Table Map | Live table status API | Drag‑and‑drop, click → assign |
| **Order** | Order Queue | Order stream | Click → order details, mark as served |
| **Inventory** | Stock Levels | Inventory API | Click → reorder, export |
| **Scheduling** | Calendar View | Shift API | Drag‑and‑drop shift, click → edit |
| **Analytics** | KPI Cards (Sales, Labor, Inventory) | BI API | Click → drill‑down chart |
| **Audit** | Activity Log | Audit API | Filter, search, export |

### 3.3 Responsive Layout

- **Desktop:** Sidebar + 3‑column grid (left sidebar, center content, right widgets).  
- **Tablet:** Collapsed sidebar → Drawer, 2‑column grid.  
- **Mobile:** Drawer navigation, stacked cards.

---

## 4. Component Library

| Category | Component | Description | Variants | Accessibility Notes |
|----------|-----------|-------------|----------|---------------------|
| **Layout** | Grid | 12‑column responsive grid | Fixed, Fluid | Uses `role="grid"` where appropriate |
| **Navigation** | Sidebar | Persistent vertical menu | Collapsed, Expanded | Keyboard focus trap |
| | Hamburger | Mobile menu trigger |  | ARIA `aria-expanded` |
| **Forms** | Input | Text, number, email | Error state, disabled | `label` + `aria-describedby` |
| | Select | Dropdown | Multi‑select, searchable | `role="listbox"` |
| | Date Picker | Calendar | Time picker | `aria-live` updates |
| | Toggle Switch | On/Off |  | Keyboard toggle, ARIA `aria-checked` |
| **Cards** | Table Card | Status overview | Highlighted, Selected | `role="listitem"` |
| | Order Card | Order details | Pending, In‑Progress, Completed | Status color coding |
| **Buttons** | Primary / Secondary | Call‑to‑action | Loading, Disabled | `aria-busy` |
| | Icon Button | Small action icons | Tooltip | `aria-label` |
| **Data** | Data Table | Paginated list | Sortable, Filterable | `role="table"` |
| | Chart | Line, Bar, Pie | Interactive | `aria-describedby` for data |
| | KPI Indicator | Metric with trend | Positive / Negative | Color contrast |
| **Modals** | Confirmation | Yes/No | Destructive | Focus trap |
| | Drawer | Side panel | Left / Right | Focus trap |
| **Feedback** | Toast | Brief notifications | Success, Error, Info | `role="status"` |
| | Snackbar | Bottom‑center | Actionable | `aria-live="polite"` |
| **Media** | Image | Menu photos, staff | Lazy load | `alt` text |
| | Video | Training, promos |  | `controls` + captions |
| **Others** | Badge | Status tags | Color variants | `aria-label` |
| | Avatar | Profile picture | Initials fallback |

---

## Backend Design

## 1. Backend Folder Structure  

> **Assumption** – The ERMS is built as a **micro‑service‑first** architecture, but all services share a common “core” library (common utilities, data‑access patterns, shared models, CI/CD helpers).  
> **Technology stack** –  
> * Language: **Go** (fast, statically typed, great for micro‑services)  
> * API framework: **Gin** (or **Echo**)  
> * Database: **PostgreSQL** (relational core) + **Redis** (caching, pub/sub, rate‑limit)  
> * Messaging: **Kafka** (event‑driven communication)  
> * API Gateway: **Kong** (or **Traefik**) – handles auth, rate‑limits, routing.  
> * Containerisation: **Docker** + **Kubernetes** (Helm charts).  

```
erms/
├── infra/                     # IaC, Helm charts, CI/CD pipelines
│   ├── k8s/
│   │   ├── base/
│   │   ├── overlays/
│   │   └── values.yaml
│   └── terraform/
├── services/                  # Individual micro‑services
│   ├── reservation/
│   │   ├── cmd/
│   │   │   └── main.go
│   │   ├── internal/
│   │   │   ├── handler/
│   │   │   ├── repository/
│   │   │   ├── service/
│   │   │   ├── model/
│   │   │   └── validator/
│   │   ├── config/
│   │   ├── migrations/
│   │   ├── Dockerfile
│   │   └── go.mod
│   ├── order/
│   │   └── … (same layout)
│   ├── inventory/
│   │   └── …
│   ├── staff/
│   │   └── …
│   ├── pos/
│   │   └── …
│   ├── reporting/
│   │   └── …
│   ├── crm/
│   │   └── …
│   ├── payment/
│   │   └── …
│   ├── delivery/
│   │   └── …
│   └── auth/                  # Centralised auth service
│       └── …
├── common/                    # Shared code base (libraries)
│   ├── pkg/
│   │   ├── auth/
│   │   ├── db/
│   │   ├── errors/
│   │   ├── logger/
│   │   ├── middleware/
│   │   ├── models/
│   │   └── utils/
│   └── go.mod
├── api/                       # OpenAPI specs (Swagger / OpenAPI 3)
│   ├── reservation.yaml
│   ├── order.yaml
│   ├── inventory.yaml
│   ├── staff.yaml
│   ├── pos.yaml
│   ├── reporting.yaml
│   ├── crm.yaml
│   ├── payment.yaml
│   └── delivery.yaml
├── scripts/                   # DB migrations, seed data, etc.
├── tests/                     # Integration / e2e tests (Cypress, Postman)
├── .gitignore
├── README.md
└── docker-compose.yml         # Local dev stack (Kafka, Postgres, Redis)
```

> **Why this layout?**  
> * Each service lives in its own folder, enabling independent CI/CD pipelines.  
> * `common/pkg` keeps shared DTOs, error handling, and authentication helpers to avoid duplication.  
> * `infra` holds Kubernetes manifests and Terraform modules – one source‑of‑truth for deployment.  
> * `api` contains the OpenAPI spec for each service; this drives code generation, documentation, and contract‑first tests.  

---

## 2. Main API Endpoints  

> **Naming convention** – `/{service}` prefix to avoid collisions and make routing obvious.  
> **Versioning** – `v1` (future `v2` can be added without breaking existing clients).  
> **Response format** – JSON, `application/json; charset=utf-8`.  
> **Error handling** – Standard HTTP status codes + `error` field in body.  

Below is a *high‑level* list of core endpoints for each service. (Full OpenAPI specs are in the `api/` folder.)

| Service | Endpoint | Method | Description |
|---------|----------|--------|-------------|
| **Auth** | `/auth/login` | POST | Login via username/password or OAuth provider. |
| | `/auth/refresh` | POST | Refresh JWT token. |
| | `/auth/logout` | POST | Invalidate refresh token. |
| | `/auth/me` | GET | Return current user profile & roles. |
| | `/auth/role` | GET | List user roles & permissions. |
| **Reservation** | `/reservation/v1/reservations` | POST | Create a new reservation (guest or staff). |
| | `/reservation/v1/reservations/{id}` | GET | Retrieve reservation details. |
| | `/reservation/v1/reservations/{id}` | PATCH | Update reservation (time, party size, status). |
| | `/reservation/v1/reservations/{id}` | DELETE | Cancel reservation. |
| | `/reservation/v1/tables/availability` | GET | Query table availability for a datetime window. |
| | `/reservation/v1/tables/{tableId}/assign` | POST | Assign a reservation to a table (by staff). |
| | `/reservation/v1/tables/{tableId}/status` | PATCH | Update table status (occupied, cleaning, etc.). |
| **Order** | `/order/v1/orders` | POST | Create new order (FOH terminal). |
| | `/order/v1/orders/{id}` | GET | Retrieve order status. |
| | `/order/v1/orders/{id}` | PATCH | Modify/cancel order items. |
| | `/order/v1/orders/{id}/status` | PATCH | Update order status (prepared, served, paid). |
| | `/order/v1/orders/{id}/split` | POST | Split bill among guests. |
| **Inventory** | `/inventory/v1/items` | GET | List all inventory items. |
| | `/inventory/v1/items/{id}` | GET | Item details & current stock. |
| | `/inventory/v1/items/{id}/consume` | POST | Consume stock (auto‑triggered by order). |
| | `/inventory/v1/purchase-orders` | POST | Create purchase order when threshold breached. |
| | `/inventory/v1/thresholds` | PATCH | Update reorder thresholds per location. |
| **Staff** | `/staff/v1/shift-schedules` | POST | Create shift schedule. |
| | `/staff/v1/shift-schedules/{id}` | GET | Retrieve schedule. |
| | `/staff/v1/shift-schedules/{id}` | PATCH | Update schedule. |
| | `/staff/v1/attendance` | POST | Time‑clock in/out. |
| | `/staff/v1/users` | GET | List staff members & roles. |
| **POS** | `/pos/v1/invoices` | POST | Generate invoice (after order paid). |
| | `/pos/v1/invoices/{id}` | GET | Retrieve invoice details. |
| | `/pos/v1/invoices/{id}/split` | POST | Split payment across multiple methods. |
| | `/pos/v1/invoices/{id}/payment` | POST | Capture payment via gateway. |
| **Reporting** | `/reporting/v1/sales/daily` | GET | Daily sales report (filter by location). |
| | `/reporting/v1/inventory` | GET | Inventory levels & consumption. |
| | `/reporting/v1/labor` | GET | Labor cost vs revenue. |
| **CRM** | `/crm/v1/customers` | GET | List customers. |
| | `/crm/v1/customers/{id}` | GET | Retrieve customer profile. |
| | `/crm/v1/customers/{id}/loyalty` | POST | Add loyalty points. |
| | `/crm/v1/customers/{id}/feedback` | POST | Submit feedback. |
| **Payment** | `/payment/v1/transactions` | POST | Initiate payment (card, wallet, etc.). |
| | `/payment/v1/transactions/{id}` | GET | Transaction status. |
| | `/payment/v1/transactions/{id}/refund` | POST | Refund a transaction. |
| **Delivery** | `/delivery/v1/partners` | GET | List supported delivery partners. |
| | `/delivery/v1/orders` | POST | Create delivery order (external API). |
| | `/delivery/v1/orders/{id}` | GET | Delivery order status. |

> **Cross‑service patterns**  
> * **Event bus** – Kafka topics (`reservation.created`, `order.completed`, `

---

## Frontend Design

# Enterprise Restaurant Management System (ERMS) – Frontend Architecture & Design Guide  

> **Audience** – Front‑end developers, UI/UX designers, product owners, and QA.  
> **Scope** – Complete, production‑ready architecture that satisfies the functional & non‑functional requirements listed in the project brief.

---

## 1. Front‑end Folder Structure

```
src/
├─ assets/                     # Images, fonts, icons, static assets
├─ components/                 # Reusable UI widgets
│   ├─ ui/                     # Low‑level UI primitives (Button, Input, Card, etc.)
│   ├─ layout/                 # Layout primitives (Header, Sidebar, Grid, etc.)
│   ├─ table/                  # Table & DataGrid components
│   ├─ modal/                  # Modal, Drawer, Popover
│   ├─ form/                   # Form controls (DatePicker, Select, etc.)
│   ├─ chart/                  # Chart wrappers (BarChart, LineChart, etc.)
│   └─ ...                     # other reusable pieces
├─ pages/                      # Route‑specific page components
│   ├─ auth/                   # Login, Register, ForgotPassword
│   ├─ reservations/           # Reservation list, detail, form
│   ├─ tables/                 # Table management view
│   ├─ orders/                 # Order creation, KDS view
│   ├─ inventory/              # Inventory dashboard & list
│   ├─ staff/                  # Scheduling & time‑clocking
│   ├─ pos/                    # POS & billing
│   ├─ reporting/              # BI dashboards, export
│   ├─ crm/                    # Customer portal
│   ├─ settings/               # User & system settings
│   └─ dashboard/              # Main landing page after login
├─ store/                      # Redux Toolkit slices, RTK Query APIs
│   ├─ authSlice.ts
│   ├─ reservationSlice.ts
│   ├─ tableSlice.ts
│   ├─ orderSlice.ts
│   ├─ inventorySlice.ts
│   ├─ staffSlice.ts
│   ├─ posSlice.ts
│   ├─ reportSlice.ts
│   ├─ crmSlice.ts
│   ├─ settingsSlice.ts
│   └─ api/                    # RTK Query endpoints
│       ├─ reservationApi.ts
│       ├─ tableApi.ts
│       ├─ orderApi.ts
│       ├─ inventoryApi.ts
│       ├─ staffApi.ts
│       ├─ posApi.ts
│       ├─ reportApi.ts
│       ├─ crmApi.ts
│       └─ settingsApi.ts
├─ hooks/                      # Custom hooks (useAuth, useReservation, etc.)
├─ utils/                      # Helpers, constants, i18n, validation
├─ theme/                      # Theme config (MUI/Tailwind)
├─ router/                     # Route definitions & guards
│   ├─ AppRouter.tsx
│   └─ routes.ts
├─ services/                   # API client wrappers, socket.io
├─ styles/                     # Global CSS/SCSS
├─ i18n/                       # Localization files
├─ types/                      # TypeScript interfaces & types
└─ App.tsx
```

> *Why this shape?*  
> • **Separation of concerns** – UI primitives vs. page logic.  
> • **Scalability** – Each module can grow independently.  
> • **Testability** – Small, isolated components are easier to unit‑test.

---

## 2. Pages Required

| Module | Page | Purpose | Key Features |
|--------|------|---------|--------------|
| **Auth** | `/login` | User authentication | Email/Password, 2FA, OAuth (Google/Facebook) |
| | `/register` | New user signup | Role assignment, email verification |
| | `/forgot-password` | Password recovery | Email flow, OTP |
| **Dashboard** | `/` | Overview | Role‑based widgets, quick links |
| **Reservation & Table Management** | `/reservations` | List, filter, and create reservations | Calendar view, real‑time availability |
| | `/reservations/:id` | Reservation detail | Edit, cancel, assign table |
| | `/tables` | Table map & status | Drag‑and‑drop table assignment, QR code scanning |
| **Order & KDS** | `/orders` | Order creation & modification | Menu display, modifiers, split bill |
| | `/kds` | Kitchen Display System | Real‑time order updates, status changes |
| **Inventory & Procurement** | `/inventory` | Stock levels, consumption | Barcode scan, reorder alerts |
| | `/procurement` | Purchase orders | Supplier list, PO status |
| **Staff & Shift Scheduling** | `/staff` | Employee directory | Profile, role assignment |
| | `/staff/schedule` | Shift calendar | Drag‑and‑drop, time‑clocking |
| **POS & Billing** | `/pos` | Front‑of‑house POS | Table selector, payment methods |
| | `/pos/invoice/:id` | Invoice view | Split bill, tip, receipts |
| **Reporting & BI** | `/reports` | Daily/weekly/monthly reports | Filters, export (CSV, PDF) |
| | `/reports/analytics` | Interactive dashboards | Drag‑and‑drop widgets |
| **CRM** | `/customers` | Loyalty program | Points, rewards, feedback |
| | `/customers/:id` | Customer profile | Order history, preferences |
| **Settings** | `/settings/profile` | User profile | Avatar, notification prefs |
| | `/settings/roles` | Role‑based access control | Permissions matrix |
| | `/settings/locale` | Language & timezone | Internationalization |

> **Routing** – All pages are nested under `/app/*` after authentication, with lazy loading to reduce bundle size.

---

## 3. Reusable Components

| Category | Component | Description | Usage Notes |
|----------|-----------|-------------|-------------|
| **UI Primitives** | `Button`, `IconButton`, `Input`, `Select`, `DatePicker`, `Checkbox`, `Radio`, `Switch`, `Tooltip`, `Badge` | Basic form controls. | Built on MUI v6 or Tailwind + Headless UI. |
| **Layout** | `Header`, `Footer`, `Sidebar`, `Grid`, `Container`, `Card`, `Table`, `Tabs`, `Accordion` | Page scaffolding. | Sidebar supports collapsible menu, dynamic links per role. |
| **Modals & Dialogs** | `Modal`, `Drawer`, `ConfirmDialog`, `PromptDialog` | Reusable overlay UI. | `ConfirmDialog` accepts `title`, `message`, `onConfirm`. |
| **Table & DataGrid** | `DataTable`, `SortableTable`, `EditableTable` | CRUD tables with pagination, sorting, filtering. | Integrates with RTK Query pagination. |
| **Form** | `Form`, `FormField`, `FormWizard`, `FormError` | Declarative form handling. | Uses React Hook Form + Yup for validation. |
| **Charting** | `BarChart`, `LineChart`, `PieChart`, `Gauge`, `HeatMap` | Data visualisation. | Wraps Recharts or Chart.js. |
| **Real‑time** | `LiveFeed`, `WebSocketProvider` | WebSocket integration. | Centralised socket.io client with reconnection logic. |
| **Auth** | `PrivateRoute`, `RoleGuard`, `AuthProvider` | Route protection & context. | `RoleGuard` accepts array of allowed roles. |
| **Utilities** | `Spinner`, `Skeleton`, `EmptyState`, `ErrorBoundary`, `Toast`, `Notification` | UX patterns. | `Toast` uses

## Database Schema

```sql
-- =========================================================
--  Enterprise Restaurant Management System (ERMS) Schema
-- =========================================================

-- Create schema
CREATE SCHEMA IF NOT EXISTS erms;
SET search_path TO erms;

-- ---------------------------------------------------------
--  1. Locations (multi‑location support)
-- ---------------------------------------------------------
CREATE TABLE locations (
    location_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    address              VARCHAR(255) NOT NULL,
    timezone             VARCHAR(50)  NOT NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ---------------------------------------------------------
--  2. Tables (physical tables in a location)
-- ---------------------------------------------------------
CREATE TABLE tables (
    table_id             BIGSERIAL PRIMARY KEY,
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    table_number         VARCHAR(10) NOT NULL,
    capacity             INT NOT NULL CHECK (capacity > 0),
    status               VARCHAR(20) NOT NULL DEFAULT 'available',  -- available, occupied, reserved, out_of_service
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE UNIQUE INDEX uq_tables_location_number ON tables(location_id, table_number);

-- ---------------------------------------------------------
--  3. Guests & Loyalty
-- ---------------------------------------------------------
CREATE TABLE guests (
    guest_id             BIGSERIAL PRIMARY KEY,
    first_name           VARCHAR(50) NOT NULL,
    last_name            VARCHAR(50) NOT NULL,
    email                VARCHAR(100) UNIQUE,
    phone                VARCHAR(20),
    loyalty_id           BIGINT REFERENCES loyalty_program(loyalty_id) ON DELETE SET NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TABLE loyalty_program (
    loyalty_id           BIGSERIAL PRIMARY KEY,
    points               BIGINT NOT NULL DEFAULT 0,
    tier                 VARCHAR(20) NOT NULL DEFAULT 'Bronze',
    last_updated         TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- ---------------------------------------------------------
--  4. Reservations
-- ---------------------------------------------------------
CREATE TABLE reservations (
    reservation_id       BIGSERIAL PRIMARY KEY,
    guest_id             BIGINT NOT NULL REFERENCES guests(guest_id) ON DELETE CASCADE,
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    table_id             BIGINT REFERENCES tables(table_id) ON DELETE SET NULL,
    reservation_time     TIMESTAMP WITH TIME ZONE NOT NULL,
    party_size           INT NOT NULL CHECK (party_size > 0),
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, confirmed, cancelled, completed
    special_requests     TEXT,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_reservations_guest ON reservations(guest_id);
CREATE INDEX idx_reservations_location ON reservations(location_id);

-- ---------------------------------------------------------
--  5. Menu & Modifiers
-- ---------------------------------------------------------
CREATE TABLE menu_categories (
    category_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(50) NOT NULL,
    description          TEXT,
    position             INT NOT NULL DEFAULT 0
);

CREATE TABLE menu_items (
    item_id              BIGSERIAL PRIMARY KEY,
    category_id          BIGINT NOT NULL REFERENCES menu_categories(category_id) ON DELETE CASCADE,
    name                 VARCHAR(100) NOT NULL,
    description          TEXT,
    base_price           NUMERIC(10,2) NOT NULL CHECK (base_price >= 0),
    is_available         BOOLEAN NOT NULL DEFAULT TRUE,
    is_vegan             BOOLEAN NOT NULL DEFAULT FALSE,
    is_gluten_free       BOOLEAN NOT NULL DEFAULT FALSE,
    nutrition_info       JSONB,
    position             INT NOT NULL DEFAULT 0
);
CREATE INDEX idx_menu_items_category ON menu_items(category_id);

CREATE TABLE modifiers (
    modifier_id          BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    price_adjustment     NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    is_required          BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE TABLE item_modifiers (
    item_id              BIGINT NOT NULL REFERENCES menu_items(item_id) ON DELETE CASCADE,
    modifier_id          BIGINT NOT NULL REFERENCES modifiers(modifier_id) ON DELETE CASCADE,
    PRIMARY KEY (item_id, modifier_id)
);

-- ---------------------------------------------------------
--  6. Orders & Order Items
-- ---------------------------------------------------------
CREATE TABLE orders (
    order_id             BIGSERIAL PRIMARY KEY,
    reservation_id       BIGINT REFERENCES reservations(reservation_id) ON DELETE SET NULL,
    table_id             BIGINT REFERENCES tables(table_id) ON DELETE SET NULL,
    server_id            BIGINT REFERENCES staff(staff_id) ON DELETE SET NULL,
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, in_progress, completed, cancelled
    total_amount         NUMERIC(10,2) NOT NULL DEFAULT 0.00,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_orders_reservation ON orders(reservation_id);
CREATE INDEX idx_orders_server ON orders(server_id);

CREATE TABLE order_items (
    order_item_id        BIGSERIAL PRIMARY KEY,
    order_id             BIGINT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    menu_item_id         BIGINT NOT NULL REFERENCES menu_items(item_id) ON DELETE RESTRICT,
    quantity             INT NOT NULL CHECK (quantity > 0),
    price_at_time        NUMERIC(10,2) NOT NULL,
    status               VARCHAR(20) NOT NULL DEFAULT 'pending',   -- pending, prepared, served, cancelled
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_order_items_order ON order_items(order_id);

-- ---------------------------------------------------------
--  7. Kitchen Display System (KDS)
-- ---------------------------------------------------------
CREATE TABLE kitchen_orders (
    kitchen_order_id     BIGSERIAL PRIMARY KEY,
    order_id             BIGINT NOT NULL REFERENCES orders(order_id) ON DELETE CASCADE,
    status               VARCHAR(20) NOT NULL DEFAULT 'queued',  -- queued, in_progress, completed, cancelled
    assigned_staff_id    BIGINT REFERENCES staff(staff_id) ON DELETE SET NULL,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_kitchen_orders_order ON kitchen_orders(order_id);

-- ---------------------------------------------------------
--  8. Inventory & Procurement
-- ---------------------------------------------------------
CREATE TABLE inventory_items (
    inventory_item_id    BIGSERIAL PRIMARY KEY,
    name                 VARCHAR(100) NOT NULL,
    unit                 VARCHAR(20) NOT NULL,      -- e.g., kg, L, pieces
    location_id          BIGINT NOT NULL REFERENCES locations(location_id) ON DELETE CASCADE,
    quantity_on_hand     NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    reorder_threshold    NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    reorder_quantity     NUMERIC(12,4) NOT NULL DEFAULT 0.0000,
    created_at           TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
CREATE INDEX idx_inventory_items_location ON inventory_items(location_id);

CREATE TABLE inventory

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

Below is a **ready‑to‑run skeleton** for the **Enterprise Restaurant Management System (ERMS)** built on **FastAPI**.  
It contains:

| Layer | What you’ll find | Why it matters |
|-------|------------------|----------------|
| **Folder Structure** | Logical separation of code, configs, tests, migrations, CI/CD, and container files | Keeps the repo clean and scalable |
| **Models** | SQLAlchemy ORM (async) + Pydantic schemas | One source of truth for data, validation, and API payloads |
| **Routers** | FastAPI APIRouter modules per business domain | Modular, testable, and easy to extend |
| **Authentication** | JWT + password hashing + role‑based guard | Secure access to protected endpoints |
| **Database Integration** | Async PostgreSQL + Alembic migrations | Production‑grade persistence & schema evolution |

> **Tip:** All code snippets are **minimal** – copy, paste, and extend.  
> The repo is ready for **Docker**, **GitHub Actions**, and **CI/CD** out‑of‑the‑box.

---

## 1️⃣ Folder Structure

```
ERMS/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py
│   │   └── utils.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── reservation.py
│   │   ├── table.py
│   │   ├── order.py
│   │   ├── inventory.py
│   │   ├── staff.py
│   │   └── payment.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── reservation.py
│   │   ├── table.py
│   │   ├── order.py
│   │   ├── inventory.py
│   │   ├── staff.py
│   │   └── payment.py
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── reservation.py
│   │   ├── table.py
│   │   ├── order.py
│   │   ├── inventory.py
│   │   ├── staff.py
│   │   └── payment.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py
│   │   ├── reservation_service.py
│   │   └── inventory_service.py
│   ├── middleware/
│   │   ├── __init__.py
│   │   └── audit_log.py
│   └── tests/
│       ├── __init__.py
│       ├── conftest.py
│       └── test_reservation.py
├── migrations/
│   ├── versions/
│   └── env.py
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── pyproject.toml
├── README.md
└── .env.example
```

> **Why this layout?**  
> *`app/`* holds all application code.  
> *`migrations/`* is for Alembic.  
> *`Dockerfile`* + *`docker-compose.yml`* let you spin up everything locally.  
> *`README.md`* contains quick start & docs.  

---

## 2️⃣ Configuration (`app/config.py`)

```python
# app/config.py
from pydantic import BaseSettings, PostgresDsn, Field

class Settings(BaseSettings):
    # General
    project_name: str = "Enterprise Restaurant Management System (ERMS)"
    environment: str = Field("development", env="ENVIRONMENT")

    # Database
    database_url: PostgresDsn = Field(..., env="DATABASE_URL")

    # JWT
    jwt_secret_key: str = Field(..., env="JWT_SECRET_KEY")
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # Email (for future use)
    mail_username: str | None = None
    mail_password: str | None = None
    mail_from: str | None = None
    mail_port: int | None = None
    mail_server: str | None = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()
```

> **Tip:** Create a `.env` file in the root (ignored by Git) with the above keys.

---

## 3️⃣ Database Integration

```python
# app/database.py
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import declarative_base
from .config import settings

DATABASE_URL = settings.database_url
engine = create_async_engine(DATABASE_URL, echo=False, future=True)
async_session = async_sessionmaker(engine, expire_on_commit=False)

Base = declarative_base()

async def get_session() -> AsyncSession:
    async with async_session() as session:
        yield session
```

> **Why async?**  
> ERMS expects high concurrency (10k+ users). Async SQLAlchemy + `asyncpg` keeps the event loop responsive.

---

## 4️⃣ Core Security Utilities (`app/core/security.py`)

```python
# app

---

## Frontend Code

Below is a **ready‑to‑clone skeleton** for the **Enterprise Restaurant Management System (ERMS)** front‑end.  
It’s a Next.js 14 (app‑router) project that already comes with:

| Feature | What you’ll get |
|---------|-----------------|
| **Folder Structure** | Clear separation of pages, components, hooks, styles, and API helpers. |
| **Pages** | Core screens that map to the 8 user stories. |
| **Components** | Reusable UI widgets (forms, tables, modals, dashboards). |
| **Tailwind** | Fully‑configured Tailwind + CSS‑in‑JS utilities. |
| **API Integration** | `lib/api.ts` wraps fetch calls to the ERMS back‑end (REST + WebSocket). |
| **Auth** | Token‑based auth hook (`useAuth`) with role‑based access. |
| **State** | Optional React‑Query cache for data‑fetching + SWR fallback. |
| **Testing** | Jest + React Testing Library skeleton. |
| **CI** | Example GitHub Actions workflow. |

> **Tip** – Clone the repo, run `npm i`, then `npm run dev`.  
> All API endpoints are prefixed with `/api` (proxy to your back‑end).  
> Replace the placeholder URLs in `lib/api.ts` with your actual micro‑service endpoints.

---

## 1. Folder Structure

```
erms-frontend/
├─ .github/                     # CI/CD workflows
│  └─ workflows/
│     └─ ci.yml
├─ public/                      # Static assets
│  ├─ favicon.ico
│  └─ logo.svg
├─ src/
│  ├─ app/                     # Next.js 14 app router
│  │  ├─ layout.tsx            # Root layout
│  │  ├─ page.tsx              # Home page
│  │  ├─ dashboard/
│  │  │  ├─ page.tsx
│  │  │  └─ layout.tsx
│  │  ├─ reservations/
│  │  │  ├─ page.tsx
│  │  │  └─ [id]/
│  │  │     └─ page.tsx
│  │  ├─ orders/
│  │  │  ├─ page.tsx
│  │  │  └─ kds/
│  │  │     └─ page.tsx
│  │  ├─ inventory/
│  │  │  ├─ page.tsx
│  │  │  └─ reorder/
│  │  │     └─ page.tsx
│  │  ├─ staff/
│  │  │  ├─ page.tsx
│  │  │  └─ schedule/
│  │  │     └─ page.tsx
│  │  ├─ payments/
│  │  │  ├─ page.tsx
│  │  │  └─ wallet/
│  │  │     └─ page.tsx
│  │  ├─ reports/
│  │  │  ├─ page.tsx
│  │  │  └─ sales/
│  │  │     └─ page.tsx
│  │  ├─ auth/
│  │  │  ├─ login/
│  │  │     └─ page.tsx
│  │  │  └─ register/
│  │  │     └─ page.tsx
│  │  └─ api/                   # API routes (optional)
│  │     └─ auth.ts
│  ├─ components/               # Reusable UI
│  │  ├─ ui/
│  │  │  ├─ Button.tsx
│  │  │  ├─ Card.tsx
│  │  │  ├─ Input.tsx
│  │  │  ├─ Modal.tsx
│  │  │  ├─ Table.tsx
│  │  │  ├─ Navbar.tsx
│  │  │  └─ Sidebar.tsx
│  │  ├─ forms/
│  │  │  ├─ ReservationForm.tsx
│  │  │  ├─ OrderForm.tsx
│  │  │  ├─ ScheduleForm.tsx
│  │  │  └─ LoginForm.tsx
│  │  ├─ dashboards/
│  │  │  ├─ InventoryDashboard.tsx
│  │  │  ├─ SalesDashboard.tsx
│  │  │  └─ StaffingDashboard.tsx
│  │  └─ kds/
│  │     └─ OrderList.tsx
│  ├─ hooks/                    # Custom hooks
│  │  ├─ useAuth.ts
│  │  ├─ useReservations.ts
│  │  ├─ useOrders.ts
│  │  ├─ useInventory.ts
│  │  └─ useStaff.ts
│  ├─ lib/                      # API helpers & utils
│  │  ├─ api.ts
│  │  ├─ types.ts
│  │  └─ constants.ts
│  ├─ styles/                   # Tailwind + globals
│  │  ├─ globals.css
│  │  └─ tailwind.css
│  ├─ tests/                    # Jest & RTL tests
│  │  └─ components/
│  │     └─ Button.test.tsx
│  └─ app.d.ts                  # TypeScript global declarations
├─ .env.local.example           # Environment variables
├─ .gitignore
├─ jest.config.js
├─ next.config.js
├─ package.json
├─ tailwind.config.js
└─ tsconfig.json
```

---

## 2. Pages (Next.js 14 app router)

| Page | Path | Purpose |
|------|------|---------|
| **Home** | `/` | Landing page, quick links to login or guest reservation. |
| **Dashboard** | `/dashboard` | Role‑based landing page with quick‑access widgets. |
| **Reservations** | `/reservations` | List & create reservations. |
| **Reservation Detail** | `/reservations/[id]` | View & edit a specific reservation. |
| **Orders** | `/orders` | Front‑of‑house order creation. |
| **KDS** | `/orders/kds` | Kitchen display system. |
| **Inventory** | `/inventory` | Current stock levels & reorder alerts. |
| **Reorder** | `/inventory/reorder` | Trigger purchase orders. |
| **Staff** | `/staff` | View staff roster. |
| **Schedule** | `/staff/schedule` | Create & edit shifts. |
| **Payments** | `/payments` | Invoice & payment methods. |
| **Wallet** | `/payments/wallet` | Mobile wallet payment flow. |
| **Reports** | `/reports` | Summary of sales, labor, etc. |
| **Sales Report** | `/reports/sales` | Detailed daily/weekly sales. |
| **Login** | `/auth/login` | Auth page. |
| **Register** | `/auth/register` | Sign‑up page (admin only). |

All pages are protected by `auth.tsx` (layout wrapper) that checks user role and redirects to `/auth/login` if unauthenticated.

---

## 3. Core Components

Below are the most frequently used components. Feel free to extend or replace them.

### 3.1 UI Components (`src/components/ui/*`)

| Component | Props | Example |
|-----------|-------|---------|
| **Button** | `variant: 'primary' | 'secondary'`, `size`, `onClick` | `<Button variant="primary" size="lg">Submit</Button>` |
| **Card** | `title`, `children` | `<Card title="Inventory">...</Card>` |
| **Input** | `label`, `type`, `value`, `onChange` | `<Input label="Table #">` |
| **Modal** | `open`, `onClose`, `title`, `children` | `<Modal open={show} onClose={() => setShow(false)}>` |
| **Table** | `columns`, `data` | `<Table columns={cols} data={rows} />` |
| **Navbar** | `user`, `onLogout` | `<Navbar user={user} onLogout={logout} />` |
| **Sidebar** | `items`, `active` | `<Sidebar items={menu} active="/dashboard" />` |

### 3.2 Forms (`src/components/forms/*`)

| Form | Fields | Validation |
|------|--------|------------|
| **ReservationForm** | Guest name, email, date/time, party size, special requests | Yup schema |
| **OrderForm** | Table number, menu items (with modifiers), special instructions | Yup + async item price lookup |
| **ScheduleForm** | Employee, role, shift

