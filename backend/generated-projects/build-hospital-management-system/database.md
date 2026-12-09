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