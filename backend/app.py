from api.routes import router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles


app = FastAPI(
    title="AI CTO Platform",
    description="Enterprise Multi-Agent Software Architecture Platform",
    version="1.0.0"
)
app.include_router(router)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount(
    "/generated-projects",
    StaticFiles(
        directory="generated-projects"
    ),
    name="generated-projects"
)

@app.get("/")
async def home():
    return {
        "status": "running",
        "platform": "AI CTO Platform",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }

@app.get("/agents")
async def agents():
    return {
        "agents": [
            "Product Manager",
            "Software Architect",
            "Database Architect"
        ]
    }