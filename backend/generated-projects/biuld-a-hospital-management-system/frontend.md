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