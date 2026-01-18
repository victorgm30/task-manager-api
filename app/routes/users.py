from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.security import get_current_user, hash_password

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.get("/")
def list_users(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.User).all()


@router.get("/me")
def read_me(
    current_user: models.User = Depends(get_current_user)
):
    return current_user


@router.post("/", response_model=schemas.UserResponse)
def create_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    hashed = hash_password(user.password)

    db_user = models.User(
        email=user.email,
        hashed_password=hashed
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user