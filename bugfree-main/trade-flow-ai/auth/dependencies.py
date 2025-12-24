from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy.orm import Session
from datetime import datetime
from database import get_db
from config import settings
from auth.models import User
from auth.schemas import TokenPayload

oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.API_V1_STR}/auth/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        email: str = payload.get("sub")
        role: str = payload.get("role")
        if email is None:
            raise credentials_exception
        exp_ts = payload.get("exp")
        token_data = TokenPayload(
            sub=email,
            role=role,
            exp=datetime.fromtimestamp(exp_ts) if exp_ts else datetime.utcnow(),
        )
    except JWTError:
        raise credentials_exception
    
    user = db.query(User).filter(User.email == token_data.sub).first()
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(current_user: User = Depends(get_current_user)):
    # In a real app, check if user is active/verified
    return current_user


def require_supplier(current_user: User = Depends(get_current_user)):
    if current_user.role != "supplier":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Supplier access required",
        )
    return current_user


def require_forwarder(current_user: User = Depends(get_current_user)):
    if current_user.role != "forwarder":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Forwarder access required",
        )
    return current_user
