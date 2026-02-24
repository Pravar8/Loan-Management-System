from fastapi import APIRouter, Request, HTTPException
from backend.Main.Auth_Routing.Auth_New_application import get_db
from backend.Main.Services.New_application_Service import LoanService

router = APIRouter()

@router.post("")
async def submit_loan(request: Request):
    data = await request.json()
    db = get_db()
    cursor = db.cursor()
    try:
        # Update with your actual loan_applications table columns
        query = """INSERT INTO loan_applications 
                   (username, sourcing_type, branch, loan_amount, tenure, loan_type, roi) 
                   VALUES (%s, %s, %s, %s, %s, %s, %s)"""
        cursor.execute(query, (
            data.get('username'), data.get('sourcing_type'), data.get('branch'),
            data.get('loan_amount'), data.get('tenure'), data.get('loan_type'), data.get('roi')
        ))
        db.commit()
        return {"message": "Application submitted successfully!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    finally:
        db.close()