```python
import pytest
import httpx
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_post_resource_returns_201(test_workspace, test_user):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        payload = {"name": "New Resource", "description": "Resource description"}
        headers = {"Authorization": f"Bearer {test_user['token']}"}

    # Act
        response = await client.post("/api/v1/resource", json=payload, headers=headers)

    # Assert
    assert response.status_code == 201
    assert response.json()["name"] == "New Resource"

@pytest.mark.asyncio
async def test_get_resource_unauthorized(test_workspace):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        headers = {}  # No authorization header

    # Act
        response = await client.get("/api/v1/resource", headers=headers)

    # Assert
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_post_resource_validation_error(test_workspace, test_user):
    # Arrange
    async with AsyncClient(app=test_workspace, base_url="http://test") as client:
        payload = {"name": ""}  # Invalid payload, missing required fields
        headers = {"Authorization": f"Bearer {test_user['token']}"}

    # Act
        response = await client.post("/api/v1/resource", json=payload, headers=headers)

    # Assert
    assert response.status_code == 400
    assert "validation error" in response.text.lower()
```