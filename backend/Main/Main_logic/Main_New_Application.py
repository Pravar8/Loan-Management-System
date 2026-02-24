from fastapi import APIRouter, HTTPException, status, Depends
from sqlalchemy.orm import Session
from ..Database_all import get_app_db
from backend.Main.Models import LoanApplication
import re

router = APIRouter()

# Validation Constants
AADHAR_REGEX = r"^\d{12}$"
PAN_REGEX = r"^[A-Z]{5}[0-9]{4}[A-Z]{1}$"

@router.post("/submit", status_code=status.HTTP_201_CREATED)
async def submit_application(data: dict, db: Session = Depends(get_app_db)):
    # 1. Validation
    aadhar = str(data.get('aadhar_number', ''))
    pan = str(data.get('pan_number', '')).upper()

    if not re.match(AADHAR_REGEX, aadhar) or not re.match(PAN_REGEX, pan):
        raise HTTPException(status_code=400, detail="Invalid Aadhar or PAN format")

    # 2. ORM Object Creation
    new_app = LoanApplication(
        username=data.get('username'),
        name=f"{data.get('firstName', '')} {data.get('lastName', '')}".strip(),
        email=data.get('email'),
        phone=data.get('phone'),
        amount=data.get('loanAmount'),
        type=data.get('loanType'),
        sourcing=data.get('branch'),
        roi=data.get('rateOfInterest'),
        fees=data.get('processingFees'),
        reason=data.get('reason', 'N/A'),
        aadhar_number=aadhar,
        pan_number=pan,
        status='Under Review'
    )

    try:
        # 3. Save New Application
        db.add(new_app)
        # 4. Atomic Cleanup: Delete drafts for this user
        db.query(LoanApplication).filter(
            LoanApplication.username == data.get('username'),
            LoanApplication.status == 'Draft'
        ).delete()
        
        db.commit()
        return {"message": "Submitted successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/get-draft/{username}")
async def get_draft(username: str, db: Session = Depends(get_app_db)):
    draft = db.query(LoanApplication).filter(
        LoanApplication.username == username,
        LoanApplication.status == 'Draft'
    ).order_by(LoanApplication.submission_date.desc()).first()
    
    return {"has_draft": bool(draft), "draft": draft}

@router.delete("/revoke/{application_id}")
async def revoke_application(application_id: int, db: Session = Depends(get_app_db)):
    app_to_delete = db.query(LoanApplication).filter(LoanApplication.application_id == application_id).first()
    
    if not app_to_delete:
        raise HTTPException(status_code=404, detail="Application not found")
    
    db.delete(app_to_delete)
    db.commit()
    return {"message": "Revoked successfully"}