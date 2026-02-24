from fastapi import APIRouter, Request, HTTPException
from backend.Main.Database_all import get_db

router = APIRouter()

@router.post("/reset")
async def forgot_password(request: Request):
    data = await request.json()
    email = data.get('email')
    new_password = data.get('password')

    if not email or not new_password:
        raise HTTPException(status_code=400, detail="Email and new password are required")

    db = get_db()
    cursor = db.cursor()
    try:
        # Update query for the specific user email
        query = "UPDATE users SET password = %s WHERE email = %s"
        cursor.execute(query, (new_password, email))        
        db.commit()
        
        if cursor.rowcount > 0:
            return {"message": "Password updated successfully!"}
        else:
            raise HTTPException(status_code=404, detail="Email not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
    finally:
        db.close()