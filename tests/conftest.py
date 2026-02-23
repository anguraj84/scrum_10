```python
import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient
from src.app import app
from src.models import todo

@pytest.fixture(scope='function')
async def db_session(mocker):
    mock_session = AsyncMock()
    mocker.patch('src.models.todo.get_db_session', return_value=mock_session)
    yield mock_session

@pytest.fixture(scope='module')
async def test_client():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac

@pytest.fixture(scope='session')
def test_workspace():
    # Setup code for test workspace
    yield
    # Teardown code for test workspace
```
