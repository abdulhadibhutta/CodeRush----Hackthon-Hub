import socket
import ipaddress

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from sqlalchemy import text

from app.api.forms import router as forms_router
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
app.include_router(forms_router)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request,
    exc: RequestValidationError
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "Invalid input",
            "errors": exc.errors()
        }
    )


# Get server IP address for the incoming client connection
def get_server_ip(client_ip):

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
            sock.connect((client_ip, 1))
            return sock.getsockname()[0]

    except OSError:
        try:
            return socket.gethostbyname(socket.gethostname())
        except OSError:
            return "Unavailable"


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


# Identify client and server connection
@app.get("/api/v1/whoami")
def whoami(request: Request):

    if request.client is None:
        client_ip = "Unavailable"
    else:
        client_ip = request.client.host

    if client_ip == "Unavailable":
        server_ip = "Unavailable"
        connection_type = "UNKNOWN"

    else:
        server_ip = get_server_ip(client_ip)

        try:
            client_address = ipaddress.ip_address(client_ip)

            is_local = (
                client_address.is_loopback
                or client_ip == server_ip
            )

            connection_type = "LOCAL" if is_local else "REMOTE"

        except ValueError:
            connection_type = "UNKNOWN"

    return {
        "client_ip": client_ip,
        "server_ip": server_ip,
        "connection_type": connection_type
    }
