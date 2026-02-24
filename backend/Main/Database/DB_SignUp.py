from backend.Main.Database_all import get_db

class SignUpService:
    @staticmethod
    def create_user(user_data):
        db = get_db()
        cursor = db.cursor()
        query = "INSERT INTO users (first_name, last_name, username, email, password) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(query, (user_data['first_name'], user_data['last_name'], 
                               user_data['username'], user_data['email'], user_data['password']))
        db.commit()
        db.close()