# Enterprise Hospital Management System – Front‑End Architecture  
> *A scalable, secure, and user‑friendly SPA built with React 17+ (or Next.js 13+), TypeScript, and modern tooling.*

---

## 1. Frontend Folder Structure

```
/src
 ├─ /assets
 │    ├─ images/
 │    ├─ icons/
 │    └─ styles/          # global SCSS / CSS modules
 ├─ /components          # reusable UI primitives
 │    ├─ Button/
 │    │   ├─ Button.tsx
 │    │   └─ Button.module.scss
 │    ├─ Input/
 │    ├─ Modal/
 │    ├─ Table/
 │    ├─ Card/
 │    ├─ Chart/
 │    ├─ Calendar/
 │    ├─ Form/
 │    ├─ Notification/
 │    └─ ...
 ├─ /features             # domain‑specific feature modules (ducks)
 │    ├─ patient/
 │    │   ├─ api.ts
 │    │   ├─ slice.ts
 │    │   ├─ selectors.ts
 │    │   ├─ types.ts
 │    │   └─ PatientPage.tsx
 │    ├─ appointment/
 │    ├─ ehr/
 │    ├─ billing/
 │    ├─ pharmacy/
 │    ├─ staff/
 │    ├─ lab/
 │    ├─ analytics/
 │    ├─ security/
 │    └─ integration/
 ├─ /hooks
 │    ├─ useAuth.ts
 │    ├─ useApi.ts
 │    └─ usePermissions.ts
 ├─ /layout
 │    ├─ AppLayout.tsx
 │    ├─ Sidebar.tsx
 │    ├─ Header.tsx
 │    └─ Footer.tsx
 ├─ /pages               # Next.js pages or React Router routes
 │    ├─ index.tsx
 │    ├─ login.tsx
 │    ├─ register.tsx
 │    ├─ dashboard/
 │    │    └─ index.tsx
 │    ├─ patient/
 │    │    ├─ [id]/
 │    │    │    └─ index.tsx
 │    │    └─ new.tsx
 │    ├─ appointment/
 │    ├─ ehr/
 │    ├─ billing/
 │    ├─ pharmacy/
 │    ├─ staff/
 │    ├─ lab/
 │    ├─ analytics/
 │    ├─ security/
 │    └─ integration/
 ├─ /services            # API client, auth, analytics
 │    ├─ apiClient.ts
 │    ├─ authService.ts
 │    └─ analyticsService.ts
 ├─ /store               # Redux Toolkit store & middleware
 │    ├─ configureStore.ts
 │    └─ rootReducer.ts
 ├─ /styles
 │    ├─ theme.ts
 │    ├─ global.scss
 │    └─ variables.scss
 ├─ /utils
 │    ├─ date.ts
 │    ├─ format.ts
 │    └─ validation.ts
 ├─ /i18n
 │    ├─ en.json
 │    ├─ es.json
 │    └─ index.ts
 └─ /types
      ├─ index.d.ts
      └─ api.d.ts
```

> *Why this structure?*  
> • **Feature‑centric** (`/features`) keeps domain logic together.  
> • **Reusable components** in `/components` keep UI consistent.  
> • **Pages** are thin wrappers that pull in feature components.  
> • **Hooks** expose cross‑cutting concerns.  
> • **Store** is a single source of truth with Redux Toolkit.  

---

## 2. Pages Required

| Page | Description | Path |
|------|-------------|------|
| **Login** | Auth form, MFA support | `/login` |
| **Register Patient** | Quick‑add form for receptionists | `/patient/new` |
| **Patient Detail** | Full medical history, tabs | `/patient/:id` |
| **Appointment Scheduler** | Calendar view, booking modal | `/appointment` |
| **EHR Overview** | Patient chart, labs, meds | `/ehr/:patientId` |
| **Billing & Insurance** | Invoice list, claim submit | `/billing` |
| **Pharmacy Inventory** | Stock dashboard, reorder alerts | `/pharmacy` |
| **Staff Management** | CRUD, role assignment | `/staff` |
| **Lab / Radiology** | Test upload, result view | `/lab` |
| **Analytics Dashboard** | KPI cards, charts | `/analytics` |
| **Security Audit** | Log viewer, user actions | `/security/audit` |
| **API Explorer** | Admin tool for integration | `/integration/api` |
| **Dashboard Home** | Landing page after login | `/dashboard` |
| **Profile / Settings** | User preferences, language | `/settings` |

> *Routing is nested under `/dashboard` for authenticated users; public routes (`/login`, `/register`) are guarded.*

---

## 3. Reusable Components

| Component | Props | Use‑Case |
|-----------|-------|----------|
| **Button** | `variant`, `size`, `icon`, `loading` | Primary actions, form submits |
| **Input** | `label`, `type`, `validation`, `autoComplete` | Forms across modules |
| **Modal** | `title`, `onClose`, `size`, `children` | Confirmation dialogs, form pop‑ups |
| **Table** | `columns`, `data`, `actions`, `pagination` | List views (patients, invoices, staff) |
| **Card** | `title`, `subtitle`, `actions` | Dashboard widgets |
| **Chart** | `type`, `data`, `options` | KPI graphs (Revenue, Bed Occupancy) |
| **Calendar** | `events`, `onSelectSlot`, `onEventClick` | Appointment scheduling |
| **Form** | `schema`, `onSubmit`, `initialValues` | Dynamic forms (patient registration, staff creation) |
| **Notification** | `type`, `message`, `duration` | Toasts, alerts |
| **Breadcrumb** | `items` | Navigation context |
| **LanguageSwitcher** | `current`, `options`, `onChange` | Multi‑language support |
| **ThemeToggle** | `current`, `onToggle` | Light/dark mode |

> All components are **type‑safe** (TS) and **styled** via CSS Modules or a utility‑first CSS framework (TailwindCSS) for rapid theming.

---

## 4. Routing Structure

Using **React Router v6** (or Next.js file‑based routing):

```
/login                -> PublicRoute
/register             -> PublicRoute
/dashboard            -> AuthRoute
   /dashboard          -> DashboardHome
   /patient
      /new             -> PatientRegisterPage
      /:id             -> PatientDetailPage
   /appointment
      /new             -> AppointmentForm
      /:id             -> AppointmentDetail
   /ehr/:patientId     -> EHRPage
   /billing
   /pharmacy
   /staff
   /lab
   /analytics
   /security/audit
   /integration/api
/settings              -> AuthRoute
```

**Route Guards**  
- `AuthRoute` checks JWT & permissions via `useAuth`.  
- `RoleRoute` (e.g., `AdminRoute`) ensures role‑based access for admin pages.

**Lazy Loading**  
- Use `React.lazy` + `Suspense` for feature modules to reduce bundle size.

---

## 5. State Management Approach

| Layer | Responsibility | Tool | Reason |
|-------|----------------|------|--------|
| **Global Store** | User auth, permissions, theme, language | **Redux Toolkit** (RTK) + `createAsyncThunk` | Predictable state, devtools, time‑travel |
| **Feature Slices** | CRUD data (patients, appointments, invoices, etc.) | RTK slices | Keeps reducers local, auto‑generated actions |
| **Side Effects** | API calls, websockets | RTK Query (built into RTK) | Caching, optimistic updates, polling |
| **Local UI State** | Modals, form errors, UI toggles | **React Context** or component state | Avoids bloating global store |
| **Real‑Time** | Lab alerts, inventory changes | **Socket.io** or **SignalR** client | Push notifications |

> **Example** – `patientSlice.ts`

```ts
export const