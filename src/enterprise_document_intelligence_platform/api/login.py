from fastapi import APIRouter, HTTPException, status
from fastapi.responses import RedirectResponse
import logging

logger = logging.getLogger(__name__)
router = APIRouter(
    prefix="/auth",
    tags=["LoginPage"]
)

@router.get("/login")
async def login_page():
    return {
        "message": "This is the login page. Please provide your credentials to log in."
    }

@router.post("/login")
async def login(username:str, password:str):
    try:
        if username != "admin" or password != 1234:
            raise HTTPException(
                status_code = status.HTTP_401_UNAUTHORIZED,
                detail="Invalid Username or Password"
            )
        return RedirectResponse(url="/", status_code=status.HTTP_303_SEE_OTHER)

    except HTTPException:
        raise
    except Exception as e:
        logger.exception("Unexpected error during login")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An internal error occured during login"
        )
