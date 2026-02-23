```python
import pytest
import httpx
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_user_list_returns_200(test_workspace, test_user, async_client: AsyncClient):
    # Arrange
    url = "/api/v1/users"
    headers = {"Authorization": f"Bearer {test_user['token']}"}

    # Act
    response = await async_client.get(url, headers=headers)

    # Assert
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_user_list_unauthorized(async_client: AsyncClient):
    # Arrange
    url = "/api/v1/users"

    # Act
    response = await async_client.get(url)

    # Assert
    assert response.status_code == 401

@pytest.mark.asyncio
async def test_user_list_validation_error(test_workspace, async_client: AsyncClient):
    # Arrange
    url = "/api/v1/users?invalid_param=123"
    headers = {"Authorization": f"Bearer {test_workspace['token']}"}

    # Act
    response = await async_client.get(url, headers=headers)

    # Assert
    assert response.status_code == 422
```