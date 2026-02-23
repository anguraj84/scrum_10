```python
import pytest
import pytest_asyncio
import httpx
from httpx import AsyncClient

@pytest_asyncio.fixture
async def test_client():
    async with AsyncClient(base_url="http://testserver") as client:
        yield client

@pytest.mark.asyncio
async def test_user_logs_in(test_client):
    # Arrange
    login_data = {"username": "testuser", "password": "testpass"}
    
    # Act
    response = await test_client.post("/auth/login", json=login_data)
    
    # Assert
    assert response.status_code == 200
    assert "access_token" in response.json()

@pytest.mark.asyncio
async def test_user_views_activity_dashboard(test_client):
    # Arrange
    login_data = {"username": "testuser", "password": "testpass"}
    login_response = await test_client.post("/auth/login", json=login_data)
    access_token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {access_token}"}
    
    # Act
    response = await test_client.get("/dashboard/activity", headers=headers)
    
    # Assert
    assert response.status_code == 200
    assert "activities" in response.json()

@pytest.mark.asyncio
async def test_user_exports_data_to_csv(test_client):
    # Arrange
    login_data = {"username": "testuser", "password": "testpass"}
    login_response = await test_client.post("/auth/login", json=login_data)
    access_token = login_response.json()["access_token"]
    headers = {"Authorization": f"Bearer {access_token}"}
    
    # Act
    response = await test_client.get("/dashboard/export", headers=headers)
    
    # Assert
    assert response.status_code == 200
    assert response.headers["Content-Type"] == "text/csv"
    assert response.content.startswith(b"activity_id,activity_name")
```