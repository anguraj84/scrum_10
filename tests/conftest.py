```python
import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from src.app import app
from src.models import Base

# Database session fixture
@pytest.fixture(scope='function')
async def db_session():
    engine = create_async_engine('sqlite+aiosqlite:///:memory:', echo=True)
    async_session = sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False
    )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async with async_session() as session:
        yield session

    await engine.dispose()

# Test client fixture
@pytest.fixture(scope='module')
async def test_client():
    async with AsyncClient(app=app, base_url='http://test') as ac:
        yield ac

# Test workspace fixture
@pytest.fixture(scope='session')
async def test_workspace():
    # Setup code for test workspace
    yield
    # Teardown code for test workspace

# Mock external I/O
@pytest.fixture(autouse=True)
def mock_external_io(mocker):
    mocker.patch('src.api.todo.some_external_service', new_callable=AsyncMock)
    mocker.patch('src.models.todo.some_database_call', new_callable=AsyncMock)
    mocker.patch('src.api.todo.some_redis_call', new_callable=AsyncMock)
```