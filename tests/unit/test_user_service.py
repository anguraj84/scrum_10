```python
import pytest
from unittest.mock import AsyncMock
from httpx import AsyncClient
from app.services.user_service import UserService
from app.models.user import User
from sqlalchemy.ext.asyncio import AsyncSession

@pytest.fixture
def mock_async_session(mocker):
    return mocker.patch('app.services.user_service.AsyncSession', new_callable=AsyncMock)

@pytest.fixture
def test_user():
    return User(id=1, username='testuser', email='testuser@example.com')

@pytest.mark.asyncio
async def test_register_happy_path(mock_async_session, test_user):
    # Arrange
    user_service = UserService()
    mock_async_session.return_value.__aenter__.return_value.add = AsyncMock()
    mock_async_session.return_value.__aenter__.return_value.commit = AsyncMock()

    # Act
    result = await user_service.register_user(test_user.username, test_user.email, 'password123')

    # Assert
    assert result is not None
    assert result.username == test_user.username
    assert result.email == test_user.email
    mock_async_session.return_value.__aenter__.return_value.add.assert_called_once()
    mock_async_session.return_value.__aenter__.return_value.commit.assert_called_once()

@pytest.mark.asyncio
async def test_register_existing_user(mock_async_session, test_user):
    # Arrange
    user_service = UserService()
    mock_async_session.return_value.__aenter__.return_value.query.return_value.filter_by.return_value.first.return_value = test_user

    # Act
    result = await user_service.register_user(test_user.username, test_user.email, 'password123')

    # Assert
    assert result is None
    mock_async_session.return_value.__aenter__.return_value.add.assert_not_called()
    mock_async_session.return_value.__aenter__.return_value.commit.assert_not_called()

@pytest.mark.asyncio
async def test_register_edge_case(mock_async_session):
    # Arrange
    user_service = UserService()
    mock_async_session.return_value.__aenter__.return_value.add = AsyncMock()
    mock_async_session.return_value.__aenter__.return_value.commit = AsyncMock()

    # Act
    result = await user_service.register_user('', '', '')

    # Assert
    assert result is None
    mock_async_session.return_value.__aenter__.return_value.add.assert_not_called()
    mock_async_session.return_value.__aenter__.return_value.commit.assert_not_called()
```