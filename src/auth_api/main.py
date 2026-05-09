from fastapi import FastAPI
from src.auth_api.routers import user_router

app = FastAPI(
    title="User Management API",
    description="API robusta para la gestión de usuarios (CRUD) desarrollada con FastAPI y Arquitectura Hexagonal.",
    version="1.0.0",
    contact={
        "name": "Rafael",
        "url": "https://github.com/rrangel8000/api-latam-airlines",
    }
)

app.include_router(user_router.router)

@app.get("/", tags=["Health Check"])
def read_root():    
    return {
        "status": "OK", 
        "message": "User Management API is running",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)