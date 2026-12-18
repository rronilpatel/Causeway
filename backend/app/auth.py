import secrets
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from app.config import get_settings

security = HTTPBasic(auto_error=False)


def verify_basic_auth(credentials: HTTPBasicCredentials | None = Depends(security)) -> bool:
    """Dependency to enforce HTTP Basic Auth on protected API routes."""
    settings = get_settings()

    if not settings.API_BASIC_AUTH_ENABLED:
        return True

    if not credentials:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": 'Basic realm="Causeway API"'},
        )

    is_username_correct = secrets.compare_digest(
        credentials.username.encode("utf-8"),
        settings.API_BASIC_AUTH_USERNAME.encode("utf-8"),
    )
    is_password_correct = secrets.compare_digest(
        credentials.password.encode("utf-8"),
        settings.API_BASIC_AUTH_PASSWORD.encode("utf-8"),
    )

    if not (is_username_correct and is_password_correct):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": 'Basic realm="Causeway API"'},
        )

    return True
