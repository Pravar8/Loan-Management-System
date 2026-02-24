from typing import Optional, List, Any
from backend.Main.Database_all import get_simple_app_db #

class AllApplicationsService:
    @staticmethod
    def get_applications(start_date=None, end_date=None, branch=None, loan_type=None, name=None, username=None, **kwargs):
        """
        Optimized to handle global search, loan type, and date filters.
        The **kwargs at the end prevents 'unexpected keyword argument' errors.
        """
        db = get_simple_app_db()
        if not db:
            return []
            
        cursor = db.cursor(dictionary=True)
        query = "SELECT * FROM applications WHERE 1=1"
        query_params = []

        try:

            if name:
                query += " AND name LIKE %s"
                query_params.append(f"%{name}%")


            if loan_type:
                query += " AND type = %s"
                query_params.append(loan_type)


            if branch:
                query += " AND sourcing = %s"
                query_params.append(branch)
            

            if start_date and end_date:
                query += " AND submission_date BETWEEN %s AND %s"
                query_params.extend([start_date, end_date])

            if username:
                query += " AND username = %s"
                query_params.append(username)

            query += " ORDER BY submission_date DESC"

            cursor.execute(query, query_params)
            return cursor.fetchall()
            
        except Exception as e:
            print(f"Database Error: {e}")
            return []
        finally:
            cursor.close()
            db.close()