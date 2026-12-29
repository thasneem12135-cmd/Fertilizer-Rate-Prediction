
import os
import uuid
from pathlib import Path
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from database import get_db
from models import User, RevokedToken


# --------------------------------
# 1. PASSWORD SECURITY
# --------------------------------

password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    """Generate a secure Argon2 password hash."""
    return password_hash.hash(password)


def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """Verify a password against its stored hash."""
    try:
        return password_hash.verify(
            plain_password,
            hashed_password
        )
    except (ValueError, TypeError):
        return False


# --------------------------------
# 2. JWT CONFIGURATION
# --------------------------------

ENV_FILE = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_FILE)

SECRET_KEY = os.getenv("JWT_SECRET_KEY")

if not SECRET_KEY:
    raise RuntimeError(
        "JWT_SECRET_KEY is missing. Please configure API/.env"
    )

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


# --------------------------------
# 3. CREATE ACCESS TOKEN
# --------------------------------

def create_access_token(user_id: int) -> str:
    """Generate a JWT access token with a unique token ID."""

    now = datetime.now(timezone.utc)
    expire = now + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "jti": str(uuid.uuid4()),
        "iat": now,
        "exp": expire
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# --------------------------------
# 4. TOKEN SECURITY
# --------------------------------

security = HTTPBearer()


# --------------------------------
# 5. GET CURRENT LOGGED-IN USER
# --------------------------------

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:

    token = credentials.credentials

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid, expired, or revoked authentication token",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")
        token_id = payload.get("jti")
        expiration = payload.get("exp")

        if not user_id or not token_id or not expiration:
            raise credentials_exception

        user_id = int(user_id)
        expiration_datetime = datetime.fromtimestamp(
            expiration,
            timezone.utc
        )

    except (jwt.InvalidTokenError, ValueError, TypeError, OverflowError):
        raise credentials_exception

    # Check whether this token has been revoked
    revoked_token = db.query(RevokedToken).filter(
        RevokedToken.jti == token_id
    ).first()

    if revoked_token is not None:
        raise credentials_exception

    # Find the user
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise credentials_exception

    return user


# --------------------------------
# 6. ADMIN ROLE VERIFICATION
# --------------------------------

def get_current_admin(
    current_user: User = Depends(get_current_user)
) -> User:

    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user
