from backend.Main.Database_all import get_simple_app_db
from fastapi import HTTPException
import mysql.connector

class LoanService:
    @staticmethod
    def submit_application(data):
        db = get_simple_app_db() 
        cursor = db.cursor(dictionary=True) 
          
        try:

            query = """INSERT INTO loan_applications 
                       (username, loan_amount, tenure, loan_type, branch, status) 
                       VALUES (%s, %s, %s, %s, %s, %s)"""
            
            params = (
                data.get('username', 'Unknown'), 
                data.get('loan_amount'), 
                data.get('tenure'), 
                data.get('loan_type'), 
                data.get('branch'),
                'Under Review' 
            )
            
            # 4. Execute the insert
            cursor.execute(query, params)
        
            db.commit()
            
            # Row insertion checker
            if cursor.rowcount > 0:
                return {"message": "Application submitted successfully!", "status": "success"}
            else:
                raise Exception("No rows were affected by the insert.")

        except mysql.connector.Error as db_err:
            # Rollback the transaction in case of a database error
            db.rollback()
            print(f"DATABASE DEBUG ERROR: {str(db_err)}")
            raise HTTPException(status_code=500, detail=f"Database Integrity Error: {str(db_err)}")
            
        except Exception as e:
            db.rollback()
            print(f"GENERAL DEBUG ERROR: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Internal Server Error: {str(e)}")
            
        finally:
            cursor.close()
            db.close()