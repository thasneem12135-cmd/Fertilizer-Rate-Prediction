
import jwt

from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.orm import Session

from database import get_db

from models import User, PasswordHistory, RevokedToken

from schemas import (
    UserCreate,
    UserLogin,
    UserResponse,
    TokenResponse,
    ProfileUpdate,
    PasswordChange
)

from authentication import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user,
    security,
    SECRET_KEY,
    ALGORITHM
)


# -----------------------------------------
# AUTHENTICATION ROUTER
# -----------------------------------------

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# -----------------------------------------
# 1. USER REGISTRATION
# -----------------------------------------

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def register_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email address is already registered"
        )

    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=hash_password(user_data.password),
        role="user"
    )

    try:
        db.add(new_user)
        db.flush()

        initial_history = PasswordHistory(
            user_id=new_user.id,
            hashed_password=new_user.hashed_password
        )

        db.add(initial_history)
        db.commit()
        db.refresh(new_user)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="User registration failed"
        )

    return new_user


# -----------------------------------------
# 2. USER LOGIN
# -----------------------------------------

@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(
    login_data: UserLogin,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    if not user or not verify_password(
        login_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    access_token = create_access_token(user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# -----------------------------------------
# 3. GET CURRENT USER PROFILE
# -----------------------------------------

@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_user)
):

    return current_user


# -----------------------------------------
# 4. UPDATE USER PROFILE
# -----------------------------------------

@router.put(
    "/profile",
    response_model=UserResponse
)
def update_profile(
    profile_data: ProfileUpdate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == profile_data.email,
        User.id != current_user.id
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email address is already registered"
        )

    current_user.full_name = profile_data.full_name
    current_user.email = profile_data.email

    try:
        db.commit()
        db.refresh(current_user)

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Profile update failed"
        )

    return current_user


# -----------------------------------------
# 5. CHANGE USER PASSWORD
# -----------------------------------------

@router.put("/change-password")
def change_password(
    password_data: PasswordChange,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    # Verify current password
    if not verify_password(
        password_data.current_password,
        current_user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )

    # Verify password confirmation
    if password_data.new_password != password_data.confirm_password:
        raise HTTPException(
            status_code=400,
            detail="New password and confirmation do not match"
        )

    # Prevent current password reuse
    if verify_password(
        password_data.new_password,
        current_user.hashed_password
    ):
        raise HTTPException(
            status_code=400,
            detail="You cannot reuse your current password"
        )

    # Retrieve previous passwords
    previous_passwords = db.query(PasswordHistory).filter(
        PasswordHistory.user_id == current_user.id
    ).all()

    # Prevent previous password reuse
    for previous in previous_passwords:
        if verify_password(
            password_data.new_password,
            previous.hashed_password
        ):
            raise HTTPException(
                status_code=400,
                detail="You cannot reuse a previous password"
            )

    # Save current password if missing from history
    current_hash_exists = any(
        previous.hashed_password == current_user.hashed_password
        for previous in previous_passwords
    )

    try:
        if not current_hash_exists:
            db.add(
                PasswordHistory(
                    user_id=current_user.id,
                    hashed_password=current_user.hashed_password
                )
            )

        # Generate new password hash
        new_hashed_password = hash_password(
            password_data.new_password
        )

        current_user.hashed_password = new_hashed_password

        # Save new password in history
        db.add(
            PasswordHistory(
                user_id=current_user.id,
                hashed_password=new_hashed_password
            )
        )

        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Password update failed"
        )

    return {
        "message": "Password changed successfully"
    }


# -----------------------------------------
# 6. USER LOGOUT
# -----------------------------------------

@router.post("/logout")
def logout_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        token_id = payload.get("jti")
        expiration = payload.get("exp")

        if not token_id or not expiration:
            raise HTTPException(
                status_code=401,
                detail="Invalid authentication token"
            )

        expiration_datetime = datetime.fromtimestamp(
            expiration,
            timezone.utc
        )

    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Invalid authentication token"
        )

    # Check whether token is already revoked
    existing_token = db.query(RevokedToken).filter(
        RevokedToken.jti == token_id
    ).first()

    if existing_token:
        raise HTTPException(
            status_code=401,
            detail="This token has already been revoked"
        )

    # Save revoked token
    revoked_token = RevokedToken(
        jti=token_id,
        user_id=current_user.id,
        expires_at=expiration_datetime
    )

    try:
        db.add(revoked_token)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Logout failed"
        )

    return {
        "message": "Logout successful"
    }
