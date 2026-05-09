from sqlalchemy.orm import Session
from app.models.user_model import User
from app.utils.hash import hash_password

def register_user(db: Session, data):
    user = User(
        name=data.name,
        email=data.email,
        password=hash_password(data.password)
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user