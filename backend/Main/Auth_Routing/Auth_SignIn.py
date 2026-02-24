from fastapi import APIRouter, Request, HTTPException
from backend.Main.Auth_Routing.Auth_SignIn import get_db

router = APIRouter()

@router.post("")
async def signin(request: Request):
    data = await request.json()
    username_val = data.get('username')
    password_val = data.get('password')
    
    db = get_db()
    cursor = db.cursor(dictionary=True)
    query = "SELECT * FROM users WHERE (username = %s OR email = %s) AND password = %s"
    cursor.execute(query, (username_val, username_val, password_val))
    user = cursor.fetchone()
    db.close()
    if user:
        return {"message": "Login Successful!", "user": user['username']}
    raise HTTPException(status_code=401, detail="Invalid credentials")     
