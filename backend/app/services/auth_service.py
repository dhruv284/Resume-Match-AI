from app.repositories.user_repository import UserRepository
from app.schemas import UserCreate, UserResponse
from app.utils.security import hash_password
from fastapi import HTTPException, status

class AuthService:
    def __init__(self, user_repository: UserRepository):
        self.user_repository = user_repository
        
    def register(self, user_data: UserCreate) -> UserResponse:
        

        existing_user = self.user_repository.get_by_email(
            user_data.email
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered",
            )

        hashed_password = hash_password(user_data.password)

        user = self.user_repository.create(
            email=user_data.email,
            full_name=user_data.full_name,
            hashed_password=hashed_password,
        )

        return UserResponse.model_validate(user)