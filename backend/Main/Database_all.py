from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database URLs (Update passwords if necessary)
USER_DB_URL = "mysql+mysqlconnector://root:Passlikeprs8@localhost/user_db"
APP_DB_URL = "mysql+mysqlconnector://root:Passlikeprs8@localhost/applications_simple_db"

# Engines for both databases
user_engine = create_engine(USER_DB_URL, pool_size=5, max_overflow=10)
app_engine = create_engine(APP_DB_URL, pool_size=5, max_overflow=10)

# Session factories
SessionUser = sessionmaker(autocommit=False, autoflush=False, bind=user_engine)
SessionApp = sessionmaker(autocommit=False, autoflush=False, bind=app_engine)

Base = declarative_base()

# Dependency for Authentication routes
def get_user_db():
    db = SessionUser()
    try:
        yield db
    finally:
        db.close()

# Dependency for Loan Application routes
def get_app_db():
    db = SessionApp()
    try:
        yield db
    finally:
        db.close()

get_db = get_user_db  
get_simple_app_db = get_app_db