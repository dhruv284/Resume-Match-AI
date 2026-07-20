from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session



from app.schemas import UserCreate, UserResponse
from app.services.auth_service import AuthService
from app.dependencies.auth import get_auth_service
router = APIRouter()
@router.post(
    "/register",
    response_model=UserResponse,
    status_code=201,
)
def register(
    user_data: UserCreate,
    auth_service: AuthService = Depends(get_auth_service),
    ):

    return auth_service.register(user_data)
