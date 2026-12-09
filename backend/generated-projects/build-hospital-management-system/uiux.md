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