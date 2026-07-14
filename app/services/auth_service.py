from app.core.security import create_access_token,get_password_hash,verify_password
from sqlalchemy.orm import Session
from app.services.user_service import UserService
from app.exceptions.user import (
    InvalidCredentialsError,
    UserAlreadyExistsError,
)

class AuthService:
    
    #register
    def register(self,db: Session,username: str,email: str,password: str,):
        existing_user = UserService.get_by_email(db, email)

        if existing_user:
            raise UserAlreadyExistsError()

        hashed_password = get_password_hash(password)

        user = UserService.create_user(
            db=db,
            username=username,
            email=email,
            hashed_password=hashed_password,
        )

        return user
    
    
    
    #login
    def login(self,db: Session,email: str,password: str,):
        user = UserService.get_by_email(db, email)
        if user is None:
            raise InvalidCredentialsError()

        if not verify_password(password, user.hashed_password):
            raise InvalidCredentialsError()

        access_token = create_access_token(
            {
                "sub": user.email,
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }
