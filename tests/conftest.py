import os
import sys
import tempfile

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Add the app directory to Python path for both Docker and local environments
if os.path.exists('/app'):  # Docker environment
    sys.path.insert(0, '/app')
else:  # Local environment
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.infrastructure.database import Base
from app.test_task_ssi.time_entry.models import TimeEntry  # noqa: F401 - ensure table in metadata


@pytest.fixture(scope="session")
def test_engine():
    # Use a temporary file for SQLite to persist across tests
    db_fd, db_path = tempfile.mkstemp()
    engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    yield engine
    os.close(db_fd)
    os.unlink(db_path)


@pytest.fixture()
def db_session(test_engine):
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture()
def app_with_overrides(test_engine):
    # Import here so app is constructed with any updated router names
    from fastapi import FastAPI

    from app.api.v1.views.time_entry import time_entries_router
    from app.infrastructure.database import get_db

    test_app = FastAPI()
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    test_app.dependency_overrides[get_db] = override_get_db
    test_app.include_router(time_entries_router, prefix="/api/v1")
    return test_app


@pytest.fixture()
def client(app_with_overrides):
    from fastapi.testclient import TestClient

    return TestClient(app_with_overrides)


