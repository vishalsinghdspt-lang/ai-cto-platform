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