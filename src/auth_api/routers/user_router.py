from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
import logging

from src.infrastructure.database import SessionLocal
from src.infrastructure.user_repository import SqlAlchemyUserRepository
from src.application.user_service import UserService
from src.auth_api.schemas.user_schema import UserCreate, UserResponse
 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("api-latam-airlines")

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_user_service(db: Session = Depends(get_db)):
    repo = SqlAlchemyUserRepository(db) 
    return UserService(repo) 

@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, service: UserService = Depends(get_user_service)):
    logger.info(f"Intento de creación de usuario: {user.username}") 
    return service.create_user(user)

@router.get("/", response_model=list[UserResponse])
def read_users(service: UserService = Depends(get_user_service)):
    logger.info("Consultando lista completa de usuarios")
    return service.list_users()

@router.get("/{user_id}", response_model=UserResponse)
def read_user(user_id: int, service: UserService = Depends(get_user_service)):
    user = service.get_user_by_id(user_id)
    if not user:
        logger.warning(f"Usuario con ID {user_id} no encontrado") 
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user_data: UserCreate, service: UserService = Depends(get_user_service)):
    logger.info(f"Actualizando usuario ID: {user_id}")
    updated_user = service.update_user(user_id, user_data)
    if not updated_user:
        raise HTTPException(status_code=404, detail="User not found")
    return updated_user

@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, service: UserService = Depends(get_user_service)):
    logger.info(f"Eliminando usuario ID: {user_id}")
    success = service.delete_user(user_id)
    if not success:
        logger.error(f"Fallo al intentar eliminar usuario ID: {user_id}")
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)