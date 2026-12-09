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