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