from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.infrastructure.database import Database
from app.interfaces.api import router
from dotenv import load_dotenv

load_dotenv()
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    try:
        await Database.connect_db()
    except Exception as e:
        print(f"❌ Failed to connect to MongoDB: {e}")
        raise
    yield
    # Shutdown
    await Database.close_db()

app = FastAPI(
    title="Cinema Management API",
    description="A microservice for managing movies with Clean Architecture",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(router)

@app.get("/health")
async def health_check():
    """Basic health check"""
    return {"status": "healthy", "service": "cinema-api"}

@app.get("/health/db")
async def health_check_db():
    """Database health check - required by assignment"""
    try:
        # Test database connection
        await Database.client.admin.command('ping')
        db_name = Database.get_database().name
        return {
            "status": "healthy",
            "database": "connected",
            "db_name": db_name
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Cinema Management API",
        "docs": "/docs",
        "health": "/health",
        "db_health": "/health/db"
    }