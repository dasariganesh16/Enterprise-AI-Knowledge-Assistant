from sqlalchemy import select
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError
from app.models.user import User


class UserService:

    @staticmethod
    def get_by_email(db: Session, email: str) -> User | None:
        statement = select(User).where(User.email == email)

        result = db.execute(statement)

        return result.scalars().first() 
    
    
    @staticmethod
    def create_user(db: Session,username: str,email: str,hashed_password: str,) -> User:

        user = User(
            username=username,
            email=email,
            hashed_password=hashed_password,
        )

        try:
            db.add(user)
            db.commit()
            db.refresh(user)
            return user

        except SQLAlchemyError:
            db.rollback()
            raise