from backend.Main.Database_all import get_db

class SignInService:
    @staticmethod
    def verify_user(username, password):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        query = "SELECT * FROM users WHERE (username = %s OR email = %s) AND password = %s"
        cursor.execute(query, (username, username, password))
        user = cursor.fetchone()
        db.close()
        return user