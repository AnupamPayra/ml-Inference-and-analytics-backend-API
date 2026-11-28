import pytest
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool
from sqlmodel import create_engine, SQLModel, Session
from main import app
from app.database.database import get_session


@pytest.fixture(name="session")
def get_database():
    engine = create_engine(
        "sqlite://",
        poolclass=StaticPool,
        connect_args={"check_same_thread": False}
    )

    SQLModel.metadata.create_all(engine)
    with Session(engine) as session:
        yield session

@pytest.fixture(name="client")
def get_client_fixture(session: Session):
    def session_overide():
        return session

    app.dependency_overrides[get_session] = session_overide
    client = TestClient(app)
    yield client
    app.dependency_overrides.clear()