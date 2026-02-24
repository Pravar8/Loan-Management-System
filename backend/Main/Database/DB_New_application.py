from backend.Main.Database_all import get_db

class LoanService:
    @staticmethod
    def save_application(loan_data):
        db = get_db()
        cursor = db.cursor()
        query = "INSERT INTO loan_applications (username, loan_amount, tenure, branch) VALUES (%s, %s, %s, %s)"
        cursor.execute(query, (loan_data['username'], loan_data['amount'], loan_data['tenure'], loan_data['branch']))
        db.commit()
        db.close()