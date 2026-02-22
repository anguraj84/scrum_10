```python
import pytest
import httpx
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_user_registration_and_login_flow(test_client: AsyncClient, test_db):
    # Arrange
    register_url = "/api/register"
    login_url = "/api/login"
    session_url = "/api/session"
    user_data = {
        "username": "testuser",
        "password": "testpassword"
    }

    # Step 1: Register a new user
    # Act
    register_response = await test_client.post(register_url, json=user_data)
    
    # Assert
    assert register_response.status_code == 201
    assert "user_id" in register_response.json()

    # Step 2: Log in with the new user
    # Act
    login_response = await test_client.post(login_url, json=user_data)
    
    # Assert
    assert login_response.status_code == 200
    assert "access_token" in login_response.json()

    # Step 3: Verify user session is active
    # Act
    access_token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {access_token}"}
    session_response = await test_client.get(session_url, headers=headers)
    
    # Assert
    assert session_response.status_code == 200
    assert session_response.json()["is_active"] is True
```