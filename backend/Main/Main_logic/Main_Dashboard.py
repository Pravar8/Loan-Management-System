from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from backend.Main.Database_all import get_app_db
from backend.Main.Models import LoanApplication  # <-- Verify this path

router = APIRouter()

@router.get("/summary/{username}")
async def get_dashboard_summary(username: str, db: Session = Depends(get_app_db)):
    try:
        print(f"DEBUG: Searching for user: {username}")
        # Test a simple count first
        count = db.query(LoanApplication).filter(LoanApplication.username == username).count()
        print(f"DEBUG: Count found: {count}")
        
        apps = db.query(LoanApplication).filter(LoanApplication.username == username).all()
        return {
            "total": count,
            "under_review": apps,
            "approved": [],
            "rejected": []
        }
    except Exception as e:
        import traceback
        print("Detailed Error Traceback:")
        traceback.print_exc() # This will force the error to show in your terminal
        raise HTTPException(status_code=500, detail=str(e))