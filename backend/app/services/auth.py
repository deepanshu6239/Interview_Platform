
from sqlalchemy.orm import Session
from app.schemas.user import UserLogin
from app.core.security import verify_password, create_access_token
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password


def register_user(db: Session, user_data: UserCreate):

    # Check whether email already exists
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        return None

    # Hash the password
    hashed_password = hash_password(user_data.password)

    # Create new user object
    new_user = User(
        full_name=user_data.full_name,
        email=user_data.email,
        hashed_password=hashed_password,
        role="candidate"
    )

    # Save user in database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def login_user(db: Session, user_data: UserLogin):
    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if not user:
        return None

    if not verify_password(
        user_data.password,
        user.hashed_password
    ):
        return None

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

