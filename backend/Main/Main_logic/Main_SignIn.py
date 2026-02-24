from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from backend.Main.Database_all import get_user_db
from backend.Main.Services.SignIn_Service import SignInService

router = APIRouter()

@router.post("") # Path is empty because prefix is /signin in main.py
async def login(request_data: dict, db: Session = Depends(get_user_db)):
    username = request_data.get("username")
    password = request_data.get("password")

    result = SignInService.authenticate_user(db, username, password)
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )
    
    return result