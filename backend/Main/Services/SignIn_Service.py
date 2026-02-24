from backend.Main.Security import check_password, create_access_token, hash_password
from sqlalchemy.orm import Session
from backend.Main.Models import User 
from sqlalchemy import or_

class SignInService:
    @staticmethod
    def authenticate_user(db: Session, username_or_email, password):
        """
        ORM-optimized authentication service.
        """
        try:
            # 1. Fetch the user record using ORM
            # This looks for a match in either the username or email column
            user = db.query(User).filter(
                or_(User.username == username_or_email, User.email == username_or_email)
            ).first()

            # 2. If user doesn't exist, exit
            if not user:
                return None

            is_valid = False
            stored_password = user.password

            # 3. Determine if password is encrypted or legacy plaintext
            if isinstance(stored_password, str) and stored_password.startswith('$2b$'):
                if check_password(password, stored_password):
                    is_valid = True
            else:
                # Legacy plaintext check
                if password == stored_password:
                    is_valid = True
                    # Automatic migration to hash
                    try:
                        user.password = hash_password(password)
                        db.commit()
                    except Exception as migration_err:
                        print(f"Password migration failed: {migration_err}")
                        db.rollback()

            # 4. If credentials are correct, generate JWT token
            if is_valid:
                token = create_access_token(data={"sub": user.username})
                return {
                    "access_token": token,
                    "token_type": "bearer",
                    "username": user.username
                }
            
            return None
            
        except Exception as e:
            print(f"Login error in Service: {e}")
            return None