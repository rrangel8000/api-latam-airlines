import pytest
from fastapi.testclient import TestClient
from src.auth_api.main import app

client = TestClient(app)

user_data = {
    "username": "rafa_lead",
    "email": "rafael@example.com",
    "first_name": "Rafael",
    "last_name": "Rangel",
    "role": "admin",
    "active": True
}

def test_create_user():    
    response = client.post("/users/", json=user_data)    
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == user_data["username"]
    assert "id" in data

def test_read_users():    
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_read_user_by_id():        
    unique_user = user_data.copy()
    unique_user["username"] = "rafa_test_id"
    unique_user["email"] = "test_id@example.com"
    
    client.post("/users/", json=unique_user)
        
    response = client.get("/users/1")
    assert response.status_code == 200
    assert "username" in response.json()

def test_user_not_found():    
    response = client.get("/users/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"