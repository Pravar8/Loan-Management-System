from backend.Main.Database_all import get_db
from fastapi import HTTPException

class ForgotPassService:
    @staticmethod
    def reset_password(email, new_password):
        db = get_db()
        cursor = db.cursor()
        try:
            query = "UPDATE users SET password = %s WHERE email = %s"
            cursor.execute(query, (new_password, email))
            db.commit()
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Email not found")
            return {"message": "Password updated successfully!"}
        finally:
            db.close()