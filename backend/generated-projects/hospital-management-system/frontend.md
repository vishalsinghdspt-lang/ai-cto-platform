# Enterprise Hospital Management System – Frontend Architecture & Design Blueprint  

> **Audience:** Front‑end Engineering Team, Product Owner, UX/UI Designer, QA & DevOps  
> **Version:** 1.0 – 2026‑12‑07  
> **Scope:** Complete, production‑ready architecture for the **Enterprise Hospital Management System (EHMS)**

---

## 1. Frontend Folder Structure

```
/src
├─ /assets
│   ├─ /images
│   ├─ /icons
│   └─ /fonts
├─ /components
│   ├─ /common          # Buttons, inputs, modals, loaders, etc.
│   ├─ /layout          # Header, Footer, Sidebar, Drawer
│   ├─ /charts          # Reusable chart wrappers (Chart.js, Recharts, ApexCharts)
│   ├─ /tables          # DataTable, EditableTable, PivotTable
│   ├─ /forms           # Formik/Yup or React Hook Form wrappers
│   ├─ /auth            # Login, MFA, Password Reset
│   ├─ /notifications   # Toasts, Snackbars, Alerts
│   ├─ /dialogs         # Confirmation, Info, Error dialogs
│   └─ /widgets         # Small reusable UI blocks (e.g., KPI cards)
├─ /features
│   ├─ /patient
│   │   ├─ /components
│   │   ├─ /pages
│   │   ├─ /hooks
│   │   ├─ /services
│   │   └─ /store
│   ├─ /appointment
│   ├─ /ehr
│   ├─ /billing
│   ├─ /pharmacy
│   ├─ /staff
│   ├─ /lab
│   ├─ /reporting
│   └─ /compliance
├─ /hooks
│   ├─ useAuth.ts
│   ├─ usePermissions.ts
│   └─ useTheme.ts
├─ /pages
│   ├─ /auth
│   ├─ /dashboard
│   ├─ /404.tsx
│   └─ /500.tsx
├─ /router
│   ├─ index.tsx
│   └─ routes.tsx
├─ /store
│   ├─ index.ts
│   ├─ rootReducer.ts
│   └─ middleware.ts
├─ /styles
│   ├─ global.css
│   ├─ theme.ts
│   └─ variables.scss
├─ /utils
│   ├─ api.ts
│   ├─ constants.ts
│   ├─ helpers.ts
│   └─ validation.ts
├─ /tests
│   ├─ /unit
│   ├─ /integration
│   └─ /e2e
├─ /config
│   ├─ env.ts
│   └─ constants.ts
└─ index.tsx
```

**Why this layout?**

| Layer | Responsibility | Benefits |
|-------|----------------|----------|
| `assets` | Static files | Centralised, versioned, easy to purge |
| `components` | UI primitives | Reusability, isolation |
| `features` | Domain‑specific modules | Keeps business logic encapsulated, supports lazy‑loading |
| `pages` | Route‑level containers | Keeps routing logic separate |
| `router` | Centralised route definitions | Easier to audit, guard, and test |
| `store` | Global state | Single source of truth, middleware for logging & auth |
| `styles` | Theme & global CSS | Consistent design tokens |
| `utils` | Helpers & API clients | DRY, testable utilities |
| `tests` | Test suites | Structured coverage |
| `config` | Environment & constants | Clear separation of dev/prod config |

---

## 2. Pages Required

| Page | Path | Owner | Description |
|------|------|-------|-------------|
| **Login** | `/login` | Auth | MFA, social logins, password reset |
| **Register** | `/register` | Auth | Self‑service patient registration |
| **Dashboard** | `/` | Core | Role‑based home screen |
| **Patient List** | `/patients` | Patient | Search, filter, pagination |
| **Patient Detail** | `/patients/:id` | Patient | Full medical history, vitals, imaging |
| **Appointment Scheduler** | `/appointments` | Appointment | Calendar view, booking flow |
| **Appointment Detail** | `/appointments/:id` | Appointment | Status, notes, reminders |
| **EHR Overview** | `/ehr/:patientId` | EHR | Clinical notes, lab results |
| **Billing** | `/billing` | Billing | Invoices, claims, payments |
| **Pharmacy Inventory** | `/pharmacy/inventory` | Pharmacy | Stock levels, reorder points |
| **Prescription** | `/pharmacy/prescriptions/:id` | Pharmacy | Verify, dispense, interaction check |
| **Staff Shifts** | `/staff/shifts` | Staff | Shift calendar, assignment |
| **Lab Orders** | `/lab/orders` | Lab | Order, receive, analyze |
| **Reports** | `/reports` | Reporting | Real‑time dashboards, export |
| **Compliance** | `/compliance` | Compliance | Audit logs, access reports |
| **Profile** | `/profile` | Core | Personal settings, MFA, password |
| **404** | `*` | Core | Not found |
| **500** | `/500` | Core | Server error |

**Navigation Flow**  
- **Doctor** → Dashboard → Patient List → Patient Detail → EHR → Lab Orders
- **Nurse** → Dashboard → Patient Detail → Vitals Update
- **Receptionist** → Dashboard → Appointment Scheduler
- **Pharmacist** → Dashboard → Pharmacy Inventory → Prescription
- **Patient** → Dashboard → My Appointments → My EHR → Secure Messaging
- **Admin** → Dashboard → Compliance → Reports

---

## 3. Reusable Components

| Category | Component | Props / Usage |
|----------|-----------|---------------|
| **Layout** | `Header`, `Sidebar`, `Drawer`, `Footer`, `Breadcrumbs` | `isOpen`, `onClose`, `currentRoute` |
| **Auth** | `LoginForm`, `RegisterForm`, `MFAForm` | `onSubmit`, `errors` |
| **Forms** | `Input`, `Select`, `DatePicker`, `FileUpload`, `FormGroup`, `FormError` | `label`, `value`, `onChange`, `validation` |
| **Tables** | `DataTable`, `EditableTable`, `ExportableTable` | `columns`, `data`, `onEdit`, `onDelete` |
| **Charts** | `LineChart`, `BarChart`, `PieChart`, `HeatMap` | `data`, `options`, `onHover` |
| **Dialogs** | `ConfirmationDialog`, `InfoDialog`, `ErrorDialog` | `title`, `message`, `onConfirm` |
| **Notifications** | `Toast`, `Snackbar`, `AlertBanner` | `type`, `message`, `duration` |
| **Widgets** | `KPICard`, `ProgressBar`, `StatusBadge`, `Avatar` | `value`, `label`, `status` |
| **Utilities** | `Loader`, `Skeleton`, `EmptyState`, `Pagination`, `SearchBar` | `size`, `text`, `onPageChange` |
| **Access** | `ProtectedRoute`, `RoleGate` | `requiredRoles`, `fallback` |
| **Theming** | `ThemeProvider`, `useTheme` | `theme`, `toggleTheme` |

> **Tip:** All UI primitives use **Tailwind CSS** (or **styled‑components** if you prefer CSS‑in‑JS) to keep styling consistent and highly customizable.

---

## 4. Routing Structure

```tsx
// src/router/routes.tsx
import { lazy } from 'react';
import { Navigate } from 'react-router-dom';
import { RoleGate } from '@/components/auth/ProtectedRoute';

const Login = lazy(() => import('@/pages/auth/Login'));
const Register = lazy(() => import('@/pages/auth/Register'));
const Dashboard = lazy(() => import('@/pages/dashboard/Dashboard'));
const PatientList = lazy(() => import('@/features/patient/pages/PatientList'));
const PatientDetail = lazy(() => import('@/features/patient/pages/PatientDetail'));
const AppointmentScheduler = lazy(() => import('@/features/appointment/pages/AppointmentScheduler'));
const AppointmentDetail = lazy(() => import('@/features/appointment/pages/AppointmentDetail'));
const Billing = lazy(() => import('@/features/billing/pages/Billing'));
const PharmacyInventory = lazy(() => import('@/features/pharmacy/pages/PharmacyInventory'));
