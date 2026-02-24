from backend.Main.Database_all import get_db

class DashboardService:
    @staticmethod
    def get_user_loans(username):
        db = get_db()
        cursor = db.cursor(dictionary=True)
        try:
            # Fetches all applications for the dashboard display
            query = "SELECT * FROM loan_applications WHERE username = %s"
            cursor.execute(query, (username,))
            return cursor.fetchall()
        finally:
            db.close()