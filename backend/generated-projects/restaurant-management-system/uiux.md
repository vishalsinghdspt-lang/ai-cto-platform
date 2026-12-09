# Enterprise Restaurant Management System (ERMS) – UI/UX Design Blueprint  
*(Senior UI/UX Designer – Full‑stack, end‑to‑end design system & experience documentation)*  

---

## 1. Pages (Content Map)

| # | Module | Page | Primary Purpose | Key Features |
|---|--------|------|-----------------|--------------|
| 1 | **Guest Experience** | **Home / Landing** | First touchpoint for guests (mobile & web) | Search, “Reserve Now”, “Order Now”, “Login / Register” |
| 2 |  | **Reservation** | Create / edit reservations | Calendar picker, real‑time table map, guest details, loyalty points |
| 3 |  | **Reservation Confirmation** | Confirmation & QR/Link | QR for check‑in, email/SMS summary |
| 4 |  | **Menu** | Browse digital menu | Category tabs, filters, modifiers, nutritional info, dynamic pricing |
| 5 |  | **Order Cart** | Review & edit order | Item list, quantity, modifiers, total, split‑bill toggle |
| 6 |  | **Payment** | Secure checkout | Multiple payment methods, mobile wallet, coupon, loyalty redemption |
| 7 |  | **Order History** | Past orders & re‑order | Order details, status, re‑order button |
| 8 |  | **Customer Portal** | Loyalty & feedback | Points balance, offers, feedback form, profile settings |
| 9 | **Front‑of‑House (FOH)** | **Login / Role‑Based Dashboard** | Quick access to FOH tools | Role badges, notifications |
| 10 |  | **Table Management** | View & assign tables | Real‑time table status map, drag‑and‑drop assignment |
| 11 |  | **Order Management** | Create / edit orders from POS | Table selector, menu search, modifiers, order status |
| 12 |  | **Kitchen Display System (KDS)** | Real‑time order view | Order cards, prep status, time stamps |
| 13 | **Back‑of‑House (BOH)** | **Login / Role‑Based Dashboard** | Quick access to BOH tools | Role badges, notifications |
| 14 |  | **Inventory Dashboard** | Real‑time stock levels | Charts, alerts, reorder triggers |
| 15 |  | **Procurement** | Purchase orders & vendor management | PO creation, vendor list, approval workflow |
| 16 |  | **Staff Scheduling** | Shift planning | Calendar view, drag‑drop assignment, notifications |
| 17 |  | **Time‑Clock** | Clock‑in/out | Biometric / RFID / manual |
| 18 |  | **Analytics** | Sales, labor, inventory dashboards | Interactive charts, drill‑downs, export |
| 19 |  | **Reports** | Scheduled & on‑demand reports | PDF/Excel export, filters, scheduling |
| 20 | **Admin** | **Login / Super‑Admin Dashboard** | System‑wide settings | User management, role config, audit logs |
| 21 |  | **Settings** | System configuration | Payment gateway, tax rules, localization, branding |
| 22 |  | **Audit Log** | Activity history | Filterable log, export |
| 23 |  | **API & Integration** | Manage endpoints, webhooks | OAuth tokens, test console |
| 24 |  | **Help & Support** | Knowledge base & live chat | Search, FAQ, ticketing |

> **Note:** Pages 1‑8 are *guest‑facing*, 9‑18 are *staff‑facing*, 20‑23 are *admin‑facing*. Each page is responsive and accessible (WCAG 2.1 AA).

---

## 2. Navigation Architecture

### 2.1 Global Navigation

| Area | Primary Nav | Secondary Nav | Mobile Adaptation |
|------|-------------|---------------|-------------------|
| **Guest** | Top‑bar: Home, Menu, Reservations, Order History, My Account | Footer: About, Contact, Terms, Privacy, Accessibility | Hamburger → Side‑panel (stacked) |
| **FOH** | Top‑bar: Dashboard, Tables, Orders, KDS, Settings | Sidebar: Quick links (Tables, Orders, KDS) | Sidebar collapses → Drawer |
| **BOH** | Top‑bar: Dashboard, Inventory, Procurement, Scheduling, Analytics | Sidebar: Inventory, Procurement, Scheduling, Analytics | Sidebar collapses → Drawer |
| **Admin** | Top‑bar: Dashboard, Users, Settings, Audit, API | Sidebar: Users, Roles, Audit, API | Sidebar collapses → Drawer |

### 2.2 Breadcrumbs & Contextual Nav

- Breadcrumbs appear on all pages except the landing page.  
- Contextual tabs appear within modules (e.g., **Inventory** → “Dashboard”, “Stock Levels”, “Reorder History”).  

### 2.3 User‑Role Flow

- **Guest** → Landing → Reservation / Menu → Order → Payment → Confirmation.  
- **FOH** → Dashboard → Table → Order → KDS → Payment.  
- **BOH** → Dashboard → Inventory → Procurement / Scheduling → Analytics.  
- **Admin** → Dashboard → Users → Settings → Audit.

---

## 3. Dashboard Structure

### 3.1 Common Elements (Across All Dashboards)

| Element | Purpose | Interaction |
|---------|---------|-------------|
| **Header** | Brand logo, user avatar, notifications, language selector | Click → profile, logout |
| **Sidebar** | Primary navigation | Expand / collapse |
| **Main Content** | Dynamic cards / widgets | Hover → tooltip, click → drill‑down |
| **Footer** | Legal links, help | Static |

### 3.2 Module‑Specific Widgets

| Module | Widget | Data Source | Interaction |
|--------|--------|-------------|-------------|
| **Reservation** | Table Map | Live table status API | Drag‑and‑drop, click → assign |
| **Order** | Order Queue | Order stream | Click → order details, mark as served |
| **Inventory** | Stock Levels | Inventory API | Click → reorder, export |
| **Scheduling** | Calendar View | Shift API | Drag‑and‑drop shift, click → edit |
| **Analytics** | KPI Cards (Sales, Labor, Inventory) | BI API | Click → drill‑down chart |
| **Audit** | Activity Log | Audit API | Filter, search, export |

### 3.3 Responsive Layout

- **Desktop:** Sidebar + 3‑column grid (left sidebar, center content, right widgets).  
- **Tablet:** Collapsed sidebar → Drawer, 2‑column grid.  
- **Mobile:** Drawer navigation, stacked cards.

---

## 4. Component Library

| Category | Component | Description | Variants | Accessibility Notes |
|----------|-----------|-------------|----------|---------------------|
| **Layout** | Grid | 12‑column responsive grid | Fixed, Fluid | Uses `role="grid"` where appropriate |
| **Navigation** | Sidebar | Persistent vertical menu | Collapsed, Expanded | Keyboard focus trap |
| | Hamburger | Mobile menu trigger |  | ARIA `aria-expanded` |
| **Forms** | Input | Text, number, email | Error state, disabled | `label` + `aria-describedby` |
| | Select | Dropdown | Multi‑select, searchable | `role="listbox"` |
| | Date Picker | Calendar | Time picker | `aria-live` updates |
| | Toggle Switch | On/Off |  | Keyboard toggle, ARIA `aria-checked` |
| **Cards** | Table Card | Status overview | Highlighted, Selected | `role="listitem"` |
| | Order Card | Order details | Pending, In‑Progress, Completed | Status color coding |
| **Buttons** | Primary / Secondary | Call‑to‑action | Loading, Disabled | `aria-busy` |
| | Icon Button | Small action icons | Tooltip | `aria-label` |
| **Data** | Data Table | Paginated list | Sortable, Filterable | `role="table"` |
| | Chart | Line, Bar, Pie | Interactive | `aria-describedby` for data |
| | KPI Indicator | Metric with trend | Positive / Negative | Color contrast |
| **Modals** | Confirmation | Yes/No | Destructive | Focus trap |
| | Drawer | Side panel | Left / Right | Focus trap |
| **Feedback** | Toast | Brief notifications | Success, Error, Info | `role="status"` |
| | Snackbar | Bottom‑center | Actionable | `aria-live="polite"` |
| **Media** | Image | Menu photos, staff | Lazy load | `alt` text |
| | Video | Training, promos |  | `controls` + captions |
| **Others** | Badge | Status tags | Color variants | `aria-label` |
| | Avatar | Profile picture | Initials fallback |