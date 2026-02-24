from fastapi import APIRouter
from Auth_Dashboard import get_db

router = APIRouter()

@router.get("/{username}")
async def get_dashboard(username: str):
    db = get_db()
    cursor = db.cursor(dictionary=True)
    query = "SELECT * FROM loan_applications WHERE username = %s"
    cursor.execute(query, (username,))
    loans = cursor.fetchall()
    db.close()
    return {"applications": loans}
