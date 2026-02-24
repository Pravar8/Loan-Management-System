from backend.Main.Database_all import get_db
from fastapi import HTTPException
from backend.Main.Security import hash_password 

class SignUpService:
    @staticmethod
    def register_user(data):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        try:
            # 1. Check if user already exists
            cursor.execute("SELECT * FROM users WHERE username = %s OR email = %s", 
                           (data.get('username'), data.get('email')))
            if cursor.fetchone():
                raise HTTPException(status_code=400, detail="User already exists")

            # 2. Hash the plain-text password from the request data

            hashed_pw = hash_password(data.get('password'))

            # 3. Insert the user into the database using the hashed password
            query = """INSERT INTO users (first_name, last_name, username, email, password) 
                       VALUES (%s, %s, %s, %s, %s)"""
            
            # Use 'hashed_pw' instead of 'data.get("password")'
            cursor.execute(query, (
                data.get('first_name'), 
                data.get('last_name'), 
                data.get('username'), 
                data.get('email'), 
                hashed_pw
            ))
            
            db.commit()
            return {"message": "Account created successfully!"}
            
        except Exception as e:
            # Rollback in case of database errors
            db.rollback()

            raise HTTPException(status_code=500, detail=f"Database error: {str(e)}")
            
        finally:
            db.close()