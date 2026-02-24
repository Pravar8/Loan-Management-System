from fastapi import APIRouter, Request, HTTPException
from Auth_forgot_password import get_db

router = APIRouter()

@router.post("")
async def reset_password(request: Request):
    data = await request.json()
    email = data.get('email')
    new_password = data.get('password')

    db = get_db()
    cursor = db.cursor()
    query = "UPDATE users SET password = %s WHERE email = %s"
    cursor.execute(query, (new_password, email))
    db.commit()
    rows = cursor.rowcount
    db.close()

    if rows > 0:
        return {"message": "Password updated successfully!"}
    raise HTTPException(status_code=404, detail="Email not found")