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