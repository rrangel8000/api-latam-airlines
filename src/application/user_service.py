from src.domain.repository import UserRepository
from src.auth_api.schemas.user_schema import UserCreate

class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, user_data: UserCreate):
        return self.repository.save(user_data.model_dump())

    def list_users(self):
        return self.repository.get_all()

    def get_user_by_id(self, user_id: int):
        return self.repository.get_by_id(user_id)

    def update_user(self, user_id: int, user_data: UserCreate):
        return self.repository.update(user_id, user_data.model_dump())

    def delete_user(self, user_id: int):
        return self.repository.delete(user_id)