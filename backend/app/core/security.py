
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone
from jose import jwt
from app.core.config import settings

# Initialize recommended password hashing algorithm
password_hash = PasswordHash.recommended()


# Convert plain password into secure hash
def hash_password(password: str) -> str:
    return password_hash.hash(password)


# Verify entered password against stored hash
def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    return password_hash.verify(
        plain_password,
        hashed_password
    )

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )

    return encoded_jwt


def verify_access_token(token: str):
    return jwt.decode(
        token,
        settings.SECRET_KEY,
        algorithms=[settings.ALGORITHM]
    )

