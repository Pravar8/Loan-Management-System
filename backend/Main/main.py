from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routers from your logic layer
from backend.Main.Main_logic.Main_SignIn import router as signin_router
from backend.Main.Main_logic.Main_SignUp import router as signup_router
from backend.Main.Main_logic.Main_forgot_password import router as forgot_router
from backend.Main.Main_logic.Main_New_Application import router as new_application_router
from backend.Main.Main_logic.Main_Dashboard import router as dashboard_router
from backend.Main.Main_logic.Main_all_applications import router as all_apps_router

app = FastAPI(
    title="Loan Application System API",
    description="Backend API for managing loan applications and user authentication",
    version="1.0.0"
)

# Optimized CORS Middleware
# Added both localhost and 127.0.0.1 to prevent common connection issues
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200", 
        "http://127.0.0.1:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"], # Allows GET, POST, DELETE, etc.
    allow_headers=["*"],
)

# --- Router Registration ---

app.include_router(signin_router, prefix="/signin", tags=["Authentication"])
app.include_router(signup_router, prefix="/signup", tags=["Authentication"])
app.include_router(forgot_router, prefix="/auth", tags=["Authentication"])

# Loan Application Management
# CORRECT
# In main.py
app.include_router(new_application_router, prefix="/loan", tags=["Loan"])

# Dashboard & Retrieval
app.include_router(dashboard_router, prefix="/dashboard", tags=["Dashboard"])
app.include_router(all_apps_router, prefix="/api", tags=["Applications"])

@app.get("/", tags=["Root"])
async def root():
    return {"message": "Loan Application API is running"}