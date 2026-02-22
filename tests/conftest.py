```python
import pytest
import asyncio
from unittest.mock import AsyncMock, patch
from httpx import AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from src.app import app
from src.models import Base

# Assuming the database URL is provided in the environment or config
DATABASE_URL = "sqlite+aiosqlite:///:memory:"

@pytest.fixture(scope='function')
async def db_session():
    """Provides a database session for tests."""
    engine = create_async_engine(DATABASE_URL, echo=True, future=True)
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

@pytest.fixture(scope='module')
async def test_client():
    """HTTP client for API testing."""
    async with AsyncClient(app=app, base_url="http://test") as client:
        yield client

@pytest.fixture(scope='session')
async def test_workspace():
    """Fixture for creating test workspace."""
    # Setup code for test workspace
    workspace = "test_workspace"
    yield workspace
    # Teardown code for test workspace

@pytest.fixture(autouse=True)
def mock_external_io(mocker):
    """Automatically mock external I/O for unit tests."""
    mocker.patch('src.api.todo.some_external_service', new_callable=AsyncMock)
    mocker.patch('src.models.todo.some_database_call', new_callable=AsyncMock)
    mocker.patch('src.app.some_redis_call', new_callable=AsyncMock)
```
