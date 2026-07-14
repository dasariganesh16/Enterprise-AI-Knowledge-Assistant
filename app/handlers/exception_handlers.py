from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.user import (
    UserAlreadyExistsError,
    InvalidCredentialsError,
    UserNotFoundError,
)


async def user_already_exists_handler(
    request: Request,
    exc: UserAlreadyExistsError,
):
    return JSONResponse(
        status_code=400,
        content={
            "detail": "User already exists"
        },
    )
    
    
async def invalid_credentials_handler(
    request: Request,
    exc: InvalidCredentialsError,
):
    return JSONResponse(
        status_code=401,
        content={
            "detail": "Invalid email or password"
        },
    )
    


async def user_not_found_handler(
    request: Request,
    exc: UserNotFoundError,
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": "User not found"
        },
    )

def register_exception_handlers(app: FastAPI):

    app.add_exception_handler(
        UserAlreadyExistsError,
        user_already_exists_handler,
    )

    app.add_exception_handler(
        InvalidCredentialsError,
        invalid_credentials_handler,
    )

    app.add_exception_handler(
        UserNotFoundError,
        user_not_found_handler,
    )