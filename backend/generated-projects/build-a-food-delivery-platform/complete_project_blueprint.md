
# COMPLETE PROJECT BLUEPRINT

## Business Requirements

{'raw_response': "Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per day (TPD): Limit 200000, Used 199716, Requested 1218. Please try again in 6m43.488s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}"}

---

## Architecture

Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per day (TPD): Limit 200000, Used 199703, Requested 1782. Please try again in 10m41.52s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}

---

## Database Design

Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per day (TPD): Limit 200000, Used 199691, Requested 1322. Please try again in 7m17.616s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}

---

## UI/UX Design

Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per day (TPD): Limit 200000, Used 199555, Requested 1766. Please try again in 9m30.672s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}

---

## Backend Design

## 1. Backend Folder Structure  
*(Illustrated for a Node / Express stack, but the same concepts apply to FastAPI, NestJS, or any other framework.)*

```
backend/
├── .env                      # Env vars (never commit!)
├── .gitignore
├── package.json
├── README.md
├── tsconfig.json (or babel config)
├── src/
│   ├── config/
│   │   ├── index.ts                # Export all config (DB, Groq, JWT, etc.)
│   │   ├── database.ts             # DB connection (PostgreSQL/Mongo/etc.)
│   │   ├── groq.ts                 # Groq endpoint/credentials helper
│   │   └── cors.ts                 # CORS config
│   │
│   ├── controllers/
│   │   ├── auth.controller.ts
│   │   ├── chat.controller.ts
│   │   ├── usage.controller.ts
│   │   └── admin.controller.ts
│   │
│   ├── middlewares/
│   │   ├── auth.ts                # JWT/role validation
│   │   ├── errorHandler.ts        # Global error handler
│   │   ├── rateLimiter.ts         # Express‑rate‑limit (per IP / per user)
│   │   └── validateRequest.ts     # Joi/Zod schema validation
│   │
│   ├── models/
│   │   ├── user.model.ts          # User schema
│   │   ├── usageLog.model.ts      # Token usage history
│   │   ├── chatSession.model.ts   # Chat history (optional)
│   │   └── apiKey.model.ts        # If you expose API keys
│   │
│   ├── routes/
│   │   ├── auth.routes.ts
│   │   ├── chat.routes.ts
│   │   ├── usage.routes.ts
│   │   └── admin.routes.ts
│   │
│   ├── services/
│   │   ├── auth.service.ts
│   │   ├── chat.service.ts        # Wraps Groq calls + caching
│   │   ├── usage.service.ts       # Tracks token usage
│   │   ├── user.service.ts
│   │   └── admin.service.ts
│   │
│   ├── utils/
│   │   ├── logger.ts              # Winston/PNC logger
│   │   ├── crypto.ts              # Password hashing, key generation
│   │   └── rateLimitHelper.ts     # Exponential back‑off, retry
│   │
│   ├── app.ts                     # Express app + middleware wiring
│   └── server.ts                  # Starts the server
│
├── tests/
│   ├── integration/
│   │   ├── auth.test.ts
│   │   ├── chat.test.ts
│   │   └── usage.test.ts
│   └── unit/
│       └── chat.service.test.ts
│
└── docs/
    ├── swagger.yaml              # OpenAPI spec
    └── changelog.md
```

> **Why this layout?**  
> * **Separation of concerns** – controllers → services → models → config.  
> * **Scalability** – New modules (e.g., notifications, billing) can drop into `services/` and expose a new route.  
> * **Test‑ability** – Services are pure logic, easy to unit‑test.  

---

## 2. Main API Endpoints  

All endpoints are versioned under `/api/v1`.  
CORS and rate‑limiting are applied globally; JWT auth is enforced per‑route.

| # | Method | Path | Purpose | Auth Required | Request Body (example) | Response (200/201) | Notes |
|---|--------|------|---------|--------------|------------------------|--------------------|-------|
| 1 | **POST** | `/api/v1/auth/register` | Create a new user | ❌ | `{ "email": "user@example.com", "password": "Pa$$w0rd" }` | `201 Created` → `{ "userId": "...", "email": "..."} ` | Sends verification email (optional). |
| 2 | **POST** | `/api/v1/auth/login` | Sign‑in | ❌ | `{ "email": "user@example.com", "password": "Pa$$w0rd" }` | `200 OK` → `{

---

## Frontend Design

Groq Error: Error code: 429 - {'error': {'message': 'Rate limit reached for model `openai/gpt-oss-20b` in organization `org_01m8xb24sqexm9ppdvpfh0cjkm` service tier `on_demand` on tokens per day (TPD): Limit 200000, Used 199988, Requested 1339. Please try again in 9m33.264s. Need more tokens? Upgrade to Dev Tier today at https://console.groq.com/settings/billing', 'type': 'tokens', 'code': 'rate_limit_exceeded'}}
