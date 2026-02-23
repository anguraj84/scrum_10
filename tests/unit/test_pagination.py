```python
import pytest
from unittest.mock import AsyncMock
from httpx import AsyncClient
from src.routes import paginate_items

@pytest.mark.asyncio
async def test_pagination_happy_path(mocker, db_session):
    # Arrange
    mock_session = AsyncMock()
    mocker.patch('src.routes.AsyncSession', return_value=mock_session)
    mock_session.execute.return_value.scalars.return_value.all.return_value = ['item1', 'item2']
    page = 1
    page_size = 2

    # Act
    result = await paginate_items(page, page_size, db_session)

    # Assert
    assert result == ['item1', 'item2']
    mock_session.execute.assert_called_once()
    mock_session.execute.return_value.scalars.return_value.all.assert_called_once()

@pytest.mark.asyncio
async def test_pagination_no_results(mocker, db_session):
    # Arrange
    mock_session = AsyncMock()
    mocker.patch('src.routes.AsyncSession', return_value=mock_session)
    mock_session.execute.return_value.scalars.return_value.all.return_value = []
    page = 1
    page_size = 2

    # Act
    result = await paginate_items(page, page_size, db_session)

    # Assert
    assert result == []
    mock_session.execute.assert_called_once()
    mock_session.execute.return_value.scalars.return_value.all.assert_called_once()

@pytest.mark.asyncio
async def test_pagination_invalid_page(mocker, db_session):
    # Arrange
    mock_session = AsyncMock()
    mocker.patch('src.routes.AsyncSession', return_value=mock_session)
    page = -1
    page_size = 2

    # Act
    with pytest.raises(ValueError):
        await paginate_items(page, page_size, db_session)

    # Assert
    mock_session.execute.assert_not_called()
```
