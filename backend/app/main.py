
import socket

from fastapi import FastAPI
from sqlalchemy import text

from app.core.config import settings
from app.db.database import Base, engine
from app.models import User, Contest
from app.api.auth import router as auth_router
from app.api.contests import router as contests_router
from app.api.registrations import router as registrations_router

# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title=settings.APP_NAME,
    debug=settings.DEBUG
)


# Connect authentication routes
app.include_router(auth_router)
app.include_router(contests_router)
app.include_router(registrations_router)

# Health check endpoint
@app.get("/health")
def health_check():

    hostname = socket.gethostname()

    try:
        server_ip = socket.gethostbyname(hostname)
    except OSError:
        server_ip = "Unavailable"

    database_connected = False

    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        database_connected = True

    except Exception:
        database_connected = False

    return {
        "hostname": hostname,
        "ip_address": server_ip,
        "database_connected": database_connected,
        "status": "healthy" if database_connected else "degraded"
    }
