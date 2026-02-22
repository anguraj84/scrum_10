```python
import pytest
import httpx
from unittest.mock import AsyncMock
from app.auth import login
from sqlalchemy.ext.asyncio import AsyncSession

@pytest.mark.asyncio
async def test_login_happy_path(mocker, db_session, test_user):
    # Arrange
    mock_session = mocker.patch('app.auth.AsyncSession', return_value=db_session)
    mock_external_service = mocker.patch('app.auth.external_service', new_callable=AsyncMock)
    mock_external_service.authenticate.return_value = True

    # Act
    result = await login(username=test_user.username, password='valid_password')

    # Assert
    assert result is True
    mock_session.assert_called_once()
    mock_external_service.authenticate.assert_awaited_once_with(test_user.username, 'valid_password')

@pytest.mark.asyncio
async def test_login_invalid_password(mocker, db_session, test_user):
    # Arrange
    mock_session = mocker.patch('app.auth.AsyncSession', return_value=db_session)
    mock_external_service = mocker.patch('app.auth.external_service', new_callable=AsyncMock)
    mock_external_service.authenticate.return_value = False

    # Act
    result = await login(username=test_user.username, password='invalid_password')

    # Assert
    assert result is False
    mock_session.assert_called_once()
    mock_external_service.authenticate.assert_awaited_once_with(test_user.username, 'invalid_password')

@pytest.mark.asyncio
async def test_login_edge_case(mocker, db_session):
    # Arrange
    mock_session = mocker.patch('app.auth.AsyncSession', return_value=db_session)
    mock_external_service = mocker.patch('app.auth.external_service', new_callable=AsyncMock)
    mock_external_service.authenticate.return_value = False

    # Act
    result = await login(username='', password='')

    # Assert
    assert result is False
    mock_session.assert_called_once()
    mock_external_service.authenticate.assert_awaited_once_with('', '')
```