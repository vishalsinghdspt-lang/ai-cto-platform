## 1. Backend Folder Structure  

> **Assumption** – The ERMS is built as a **micro‑service‑first** architecture, but all services share a common “core” library (common utilities, data‑access patterns, shared models, CI/CD helpers).  
> **Technology stack** –  
> * Language: **Go** (fast, statically typed, great for micro‑services)  
> * API framework: **Gin** (or **Echo**)  
> * Database: **PostgreSQL** (relational core) + **Redis** (caching, pub/sub, rate‑limit)  
> * Messaging: **Kafka** (event‑driven communication)  
> * API Gateway: **Kong** (or **Traefik**) – handles auth, rate‑limits, routing.  
> * Containerisation: **Docker** + **Kubernetes** (Helm charts).  

```
erms/
├── infra/                     # IaC, Helm charts, CI/CD pipelines
│   ├── k8s/
│   │   ├── base/
│   │   ├── overlays/
│   │   └── values.yaml
│   └── terraform/
├── services/                  # Individual micro‑services
│   ├── reservation/
│   │   ├── cmd/
│   │   │   └── main.go
│   │   ├── internal/
│   │   │   ├── handler/
│   │   │   ├── repository/
│   │   │   ├── service/
│   │   │   ├── model/
│   │   │   └── validator/
│   │   ├── config/
│   │   ├── migrations/
│   │   ├── Dockerfile
│   │   └── go.mod
│   ├── order/
│   │   └── … (same layout)
│   ├── inventory/
│   │   └── …
│   ├── staff/
│   │   └── …
│   ├── pos/
│   │   └── …
│   ├── reporting/
│   │   └── …
│   ├── crm/
│   │   └── …
│   ├── payment/
│   │   └── …
│   ├── delivery/
│   │   └── …
│   └── auth/                  # Centralised auth service
│       └── …
├── common/                    # Shared code base (libraries)
│   ├── pkg/
│   │   ├── auth/
│   │   ├── db/
│   │   ├── errors/
│   │   ├── logger/
│   │   ├── middleware/
│   │   ├── models/
│   │   └── utils/
│   └── go.mod
├── api/                       # OpenAPI specs (Swagger / OpenAPI 3)
│   ├── reservation.yaml
│   ├── order.yaml
│   ├── inventory.yaml
│   ├── staff.yaml
│   ├── pos.yaml
│   ├── reporting.yaml
│   ├── crm.yaml
│   ├── payment.yaml
│   └── delivery.yaml
├── scripts/                   # DB migrations, seed data, etc.
├── tests/                     # Integration / e2e tests (Cypress, Postman)
├── .gitignore
├── README.md
└── docker-compose.yml         # Local dev stack (Kafka, Postgres, Redis)
```

> **Why this layout?**  
> * Each service lives in its own folder, enabling independent CI/CD pipelines.  
> * `common/pkg` keeps shared DTOs, error handling, and authentication helpers to avoid duplication.  
> * `infra` holds Kubernetes manifests and Terraform modules – one source‑of‑truth for deployment.  
> * `api` contains the OpenAPI spec for each service; this drives code generation, documentation, and contract‑first tests.  

---

## 2. Main API Endpoints  

> **Naming convention** – `/{service}` prefix to avoid collisions and make routing obvious.  
> **Versioning** – `v1` (future `v2` can be added without breaking existing clients).  
> **Response format** – JSON, `application/json; charset=utf-8`.  
> **Error handling** – Standard HTTP status codes + `error` field in body.  

Below is a *high‑level* list of core endpoints for each service. (Full OpenAPI specs are in the `api/` folder.)

| Service | Endpoint | Method | Description |
|---------|----------|--------|-------------|
| **Auth** | `/auth/login` | POST | Login via username/password or OAuth provider. |
| | `/auth/refresh` | POST | Refresh JWT token. |
| | `/auth/logout` | POST | Invalidate refresh token. |
| | `/auth/me` | GET | Return current user profile & roles. |
| | `/auth/role` | GET | List user roles & permissions. |
| **Reservation** | `/reservation/v1/reservations` | POST | Create a new reservation (guest or staff). |
| | `/reservation/v1/reservations/{id}` | GET | Retrieve reservation details. |
| | `/reservation/v1/reservations/{id}` | PATCH | Update reservation (time, party size, status). |
| | `/reservation/v1/reservations/{id}` | DELETE | Cancel reservation. |
| | `/reservation/v1/tables/availability` | GET | Query table availability for a datetime window. |
| | `/reservation/v1/tables/{tableId}/assign` | POST | Assign a reservation to a table (by staff). |
| | `/reservation/v1/tables/{tableId}/status` | PATCH | Update table status (occupied, cleaning, etc.). |
| **Order** | `/order/v1/orders` | POST | Create new order (FOH terminal). |
| | `/order/v1/orders/{id}` | GET | Retrieve order status. |
| | `/order/v1/orders/{id}` | PATCH | Modify/cancel order items. |
| | `/order/v1/orders/{id}/status` | PATCH | Update order status (prepared, served, paid). |
| | `/order/v1/orders/{id}/split` | POST | Split bill among guests. |
| **Inventory** | `/inventory/v1/items` | GET | List all inventory items. |
| | `/inventory/v1/items/{id}` | GET | Item details & current stock. |
| | `/inventory/v1/items/{id}/consume` | POST | Consume stock (auto‑triggered by order). |
| | `/inventory/v1/purchase-orders` | POST | Create purchase order when threshold breached. |
| | `/inventory/v1/thresholds` | PATCH | Update reorder thresholds per location. |
| **Staff** | `/staff/v1/shift-schedules` | POST | Create shift schedule. |
| | `/staff/v1/shift-schedules/{id}` | GET | Retrieve schedule. |
| | `/staff/v1/shift-schedules/{id}` | PATCH | Update schedule. |
| | `/staff/v1/attendance` | POST | Time‑clock in/out. |
| | `/staff/v1/users` | GET | List staff members & roles. |
| **POS** | `/pos/v1/invoices` | POST | Generate invoice (after order paid). |
| | `/pos/v1/invoices/{id}` | GET | Retrieve invoice details. |
| | `/pos/v1/invoices/{id}/split` | POST | Split payment across multiple methods. |
| | `/pos/v1/invoices/{id}/payment` | POST | Capture payment via gateway. |
| **Reporting** | `/reporting/v1/sales/daily` | GET | Daily sales report (filter by location). |
| | `/reporting/v1/inventory` | GET | Inventory levels & consumption. |
| | `/reporting/v1/labor` | GET | Labor cost vs revenue. |
| **CRM** | `/crm/v1/customers` | GET | List customers. |
| | `/crm/v1/customers/{id}` | GET | Retrieve customer profile. |
| | `/crm/v1/customers/{id}/loyalty` | POST | Add loyalty points. |
| | `/crm/v1/customers/{id}/feedback` | POST | Submit feedback. |
| **Payment** | `/payment/v1/transactions` | POST | Initiate payment (card, wallet, etc.). |
| | `/payment/v1/transactions/{id}` | GET | Transaction status. |
| | `/payment/v1/transactions/{id}/refund` | POST | Refund a transaction. |
| **Delivery** | `/delivery/v1/partners` | GET | List supported delivery partners. |
| | `/delivery/v1/orders` | POST | Create delivery order (external API). |
| | `/delivery/v1/orders/{id}` | GET | Delivery order status. |

> **Cross‑service patterns**  
> * **Event bus** – Kafka topics (`reservation.created`, `order.completed`, `