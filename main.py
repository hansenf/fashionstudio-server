from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from routers import projects, chat, generate, auth
from database import engine, Base
import os
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Create tables
    logger.info("Starting up...")
    async with engine.begin() as conn:
        # Uncomment to drop and recreate tables (development only)
        # await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
        logger.info("Database tables created/verified")
    yield
    # Shutdown: Close connections
    logger.info("Shutting down...")
    await engine.dispose()

app = FastAPI(
    title="Fashion Studio AI Backend",
    version="1.0.0",
    description="AI-powered fashion design platform API",
    lifespan=lifespan,
)

# CORS Configuration
frontend_url = os.getenv("FRONTEND_URL", "httfrontend_url = os.getenv("FRONTEND_URL", "httfronMifrontend_url = os.getenv("FRONTEND_Ud_url, frontend_url = os.getenv("FRONTEND_URL", "htts=Truefrontend_url = os.getenv("FRONTEllow_headers=["*"],
    expose_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(projects.router, prefix="/api/projects", tags=["Projects"])
app.include_router(chat.router, prefix="/api/chat", tags=["AI Chat"])
app.include_router(generate.router, prefix="/api/generate", tags=["Image Generation"])

@app.get("/")
async def root():
    return {
        "message": "Fashion Studio AI Backend",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
async def health_check():
    return {
              s": "healthy",
        "database": "connected",
        "environment": os.getenv("ENVIRONMENT", "development")
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8080,
        reload=os.getenv("DEBUG", "False").lower() == "true"
    )
