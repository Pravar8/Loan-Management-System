from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from backend.Main.Database_all import get_app_db
from backend.Main.Models import LoanApplication  

router = APIRouter()

# 1. Matches GET http://127.0.0.1:8000/api/
@router.get("/", response_model=None)
async def get_all_applications(db: Session = Depends(get_app_db)):
    """
    Fetch all applications for the admin view.
    Fixes the 404 error by mapping the root of the /api prefix.
    """
    try:
        applications = db.query(LoanApplication).order_by(
            LoanApplication.submission_date.desc()
        ).all()
        
        # Returning a dictionary structure to match your previous raw SQL logic
        return {
            "total": len(applications),
            "applications": applications
        }
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail=f"Error fetching applications: {str(e)}"
        )

# 2. Matches GET http://127.0.0.1:8000/api/user/{username}
@router.get("/user/{username}")
async def get_user_applications(username: str, db: Session = Depends(get_app_db)):
    """
    Retrieves applications for a specific user using ORM filtering.
    """
    try:
        user_apps = db.query(LoanApplication).filter(
            LoanApplication.username == username
        ).all()
        
        return user_apps
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))