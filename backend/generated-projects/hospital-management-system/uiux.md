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