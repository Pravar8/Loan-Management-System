from fastapi import APIRouter, Request, HTTPException
from backend.Main.Auth_Routing.Auth_SignUp import get_db # Assuming Database.py is in the same folder

router = APIRouter()

@router.post("")
async def signup(request: Request):
    data = await request.json()
    db = get_db()
    cursor = db.cursor()
    try:
        query = "INSERT INTO users (first_name, last_name, username, email, password) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (
            data.get('first_name'), 
            data.get('last_name'), 
            data.get('username'), 
            data.get('email'), 
            data.get('password')
        ))
        db.commit()
        return {"message": "Account created successfully!"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
    finally:
        db.close()