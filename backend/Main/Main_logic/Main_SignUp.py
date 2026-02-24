from fastapi import APIRouter, Request, HTTPException
from backend.Main.Services.SignUp_Service import SignUpService

router = APIRouter()

# Accept POST at the router prefix (i.e. POST /signup) to match frontend
@router.post("")
async def signup(request: Request):
    data = await request.json()
    try:
        # Delegate registration logic (including hashing and uniqueness checks) to the service
        result = SignUpService.register_user(data)
        return result
    except HTTPException as e:
        # Re-raise service-level HTTP exceptions (e.g. 400 if user exists)
        raise e
    except Exception as e:
        # Catch-all for unexpected errors
        raise HTTPException(status_code=500, detail=str(e))