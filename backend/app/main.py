from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import backlog, calls, dashboard, incidents, p1, sla
from app.core.config import settings
from app.core.scheduler import start_scheduler, stop_scheduler
from app.jobs.healthcheck import health_report

@asynccontextmanager
async def lifespan(app: FastAPI):
    start_scheduler()
    yield
    stop_scheduler()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard.router, prefix=settings.API_PREFIX)
app.include_router(incidents.router, prefix=settings.API_PREFIX)
app.include_router(sla.router, prefix=settings.API_PREFIX)
app.include_router(p1.router, prefix=settings.API_PREFIX)
app.include_router(backlog.router, prefix=settings.API_PREFIX)
app.include_router(calls.router, prefix=settings.API_PREFIX)

@app.get("/")
def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "ok",
    }

@app.get("/health")
def health():
    return health_report()

@app.get(f"{settings.API_PREFIX}/health")
def api_health():
    return health_report()
