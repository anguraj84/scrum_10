```python
import pytest
import httpx
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_login_returns_201(test_workspace, test_user):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        login_data = {"username": test_user.username, "password": "correct_password"}
        
        # Act
        response = await client.post("/api/v1/login", json=login_data)
        
        # Assert
        assert response.status_code == 201
        assert "access_token" in response.json()

@pytest.mark.asyncio
async def test_login_unauthorized(test_workspace):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        login_data = {"username": "nonexistent_user", "password": "wrong_password"}
        
        # Act
        response = await client.post("/api/v1/login", json=login_data)
        
        # Assert
        assert response.status_code == 401
        assert response.json() == {"detail": "Unauthorized"}

@pytest.mark.asyncio
async def test_register_validation_error(test_workspace):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        invalid_register_data = {"username": "", "password": "short"}
        
        # Act
        response = await client.post("/api/v1/register", json=invalid_register_data)
        
        # Assert
        assert response.status_code == 400
        assert "errors" in response.json()
```