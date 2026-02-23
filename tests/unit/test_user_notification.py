```python
import pytest
import httpx
from unittest.mock import AsyncMock
from src.features.user_notification import send_notification
from sqlalchemy.ext.asyncio import AsyncSession

@pytest.mark.asyncio
async def test_send_notification_happy_path(mocker, db_session: AsyncSession, test_user):
    # Arrange
    mock_external_service = mocker.patch('src.features.user_notification.external_service.send', new_callable=AsyncMock)
    mock_external_service.return_value = httpx.Response(200)

    # Act
    result = await send_notification(db_session, test_user.id, "Hello, World!")

    # Assert
    mock_external_service.assert_awaited_once_with(test_user.id, "Hello, World!")
    assert result is True

@pytest.mark.asyncio
async def test_send_notification_invalid_user(mocker, db_session: AsyncSession):
    # Arrange
    mock_external_service = mocker.patch('src.features.user_notification.external_service.send', new_callable=AsyncMock)
    invalid_user_id = -1

    # Act
    result = await send_notification(db_session, invalid_user_id, "Hello, World!")

    # Assert
    mock_external_service.assert_not_awaited()
    assert result is False

@pytest.mark.asyncio
async def test_send_notification_edge_case(mocker, db_session: AsyncSession, test_user):
    # Arrange
    mock_external_service = mocker.patch('src.features.user_notification.external_service.send', new_callable=AsyncMock)
    mock_external_service.return_value = httpx.Response(200)
    edge_case_message = ""

    # Act
    result = await send_notification(db_session, test_user.id, edge_case_message)

    # Assert
    mock_external_service.assert_awaited_once_with(test_user.id, edge_case_message)
    assert result is True
```