from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.auth import verify_basic_auth
from app.config import get_settings
from app.routes import ai, checklist, clients, conversations, projects, prompts, rag
from app.database import SessionLocal, init_db
from app.services.checklist_service import ChecklistService

settings = get_settings()

# Create DB tables and run auto-migrations
init_db()

# Seed master checklist templates on startup
try:
    with SessionLocal() as db:
        ChecklistService(db).ensure_templates_seeded()
except Exception as e:
    print(f"Warning: Failed to seed checklist templates on startup: {e}")

from fastapi.openapi.utils import get_openapi

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Causeway — AI-driven requirements intelligence workspace",
    swagger_ui_parameters={"persistAuthorization": True},
)

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    openapi_schema = get_openapi(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="Causeway — AI-driven requirements intelligence workspace",
        routes=app.routes,
    )
    openapi_schema["components"]["securitySchemes"] = {
        "BasicAuth": {
            "type": "http",
            "scheme": "basic",
            "description": "HTTP Basic Auth (username: causeway, password: causeway_secret)",
        }
    }
    openapi_schema["security"] = [{"BasicAuth": []}]
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_dependencies = [Depends(verify_basic_auth)]

# ── Active Production CRUD & Workflow Routes ───────────
app.include_router(clients.router, prefix="/api", dependencies=api_dependencies)
app.include_router(projects.router, prefix="/api", dependencies=api_dependencies)
app.include_router(projects.phases_router, prefix="/api", dependencies=api_dependencies)
app.include_router(conversations.router, prefix="/api", dependencies=api_dependencies)
app.include_router(checklist.router, prefix="/api", dependencies=api_dependencies)
app.include_router(rag.router, prefix="/api", dependencies=api_dependencies)

# ── Internal Debug & Testing Passthrough Routes (Tagged ONLY as 'testing') ──
app.include_router(conversations.testing_router, prefix="/api", dependencies=api_dependencies)
app.include_router(rag.testing_router, prefix="/api", dependencies=api_dependencies)
app.include_router(ai.router, prefix="/api", dependencies=api_dependencies)
app.include_router(prompts.router, prefix="/api", dependencies=api_dependencies)


@app.get("/")
def root():
    return {"name": settings.APP_NAME, "version": settings.APP_VERSION}


@app.get("/health")
def health():
    return {"status": "ok"}
