from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from datetime import datetime
import logging
import os
from dotenv import load_dotenv

from database import check_database_connection, create_tables
from schemas import HealthResponse
from routers import users, profiles, scores

load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="QR Friends API",
    description="QR Friends バックエンドAPI - ユーザーの得点集計とランキング機能",
    version="1.0.0"
)


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    try:
        create_tables()
        logger.info("Application startup completed")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise


@app.exception_handler(SQLAlchemyError)
async def sqlalchemy_exception_handler(request, exc):
    logger.error(f"Database error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "message": "Database operation failed"}
    )


@app.exception_handler(ValueError)
async def value_error_exception_handler(request, exc):
    return JSONResponse(
        status_code=400,
        content={"error": "Bad Request", "message": str(exc)}
    )


# System endpoints
@app.get("/", response_model=dict)
async def root():
    return {"message": "QR Friends API Server", "version": "1.0.0"}


@app.get("/health", response_model=HealthResponse)
async def health_check():
    db_status = "connected" if check_database_connection() else "disconnected"
    return HealthResponse(
        status="healthy" if db_status == "connected" else "unhealthy",
        timestamp=datetime.now(),
        database=db_status
    )


# Include routers
app.include_router(users.router)
app.include_router(profiles.router)
app.include_router(scores.router)


if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("API_PORT", 8000))
    host = os.getenv("API_HOST", "0.0.0.0")
    uvicorn.run(app, host=host, port=port)
