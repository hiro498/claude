import pytest
from httpx import ASGITransport, AsyncClient
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.db.base import Base
from app.db.session import get_db
from app.main import app

TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture
async def client():
    engine = create_async_engine(TEST_DATABASE_URL, echo=False)
    session_factory = async_sessionmaker(engine, expire_on_commit=False)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    async def override_get_db():
        async with session_factory() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db

    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as ac:
        yield ac

    app.dependency_overrides.clear()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest.mark.asyncio
async def test_create_keyword(client):
    response = await client.post(
        "/api/v1/keywords",
        json={"keyword": "SEOテスト", "project_id": 1, "intent": "informational"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["keyword"] == "SEOテスト"
    assert data["id"] is not None


@pytest.mark.asyncio
async def test_get_keyword(client):
    create_resp = await client.post(
        "/api/v1/keywords",
        json={"keyword": "test keyword", "project_id": 1},
    )
    keyword_id = create_resp.json()["id"]

    get_resp = await client.get(f"/api/v1/keywords/{keyword_id}")
    assert get_resp.status_code == 200
    assert get_resp.json()["id"] == keyword_id


@pytest.mark.asyncio
async def test_get_keyword_not_found(client):
    response = await client.get("/api/v1/keywords/99999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_list_keywords(client):
    for i in range(3):
        await client.post("/api/v1/keywords", json={"keyword": f"kw_{i}", "project_id": 1})

    response = await client.get("/api/v1/keywords?project_id=1")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 3
    assert len(data["items"]) == 3


@pytest.mark.asyncio
async def test_list_keywords_pagination(client):
    for i in range(10):
        await client.post("/api/v1/keywords", json={"keyword": f"kw_{i}", "project_id": 1})

    response = await client.get("/api/v1/keywords?project_id=1&page=1&page_size=5")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 10
    assert len(data["items"]) == 5
    assert data["total_pages"] == 2


@pytest.mark.asyncio
async def test_update_keyword(client):
    create_resp = await client.post(
        "/api/v1/keywords",
        json={"keyword": "original", "project_id": 1},
    )
    keyword_id = create_resp.json()["id"]

    update_resp = await client.patch(
        f"/api/v1/keywords/{keyword_id}",
        json={"keyword": "updated", "status": "archived"},
    )
    assert update_resp.status_code == 200
    assert update_resp.json()["keyword"] == "updated"
    assert update_resp.json()["status"] == "archived"


@pytest.mark.asyncio
async def test_delete_keyword(client):
    create_resp = await client.post(
        "/api/v1/keywords",
        json={"keyword": "to delete", "project_id": 1},
    )
    keyword_id = create_resp.json()["id"]

    delete_resp = await client.delete(f"/api/v1/keywords/{keyword_id}")
    assert delete_resp.status_code == 204

    get_resp = await client.get(f"/api/v1/keywords/{keyword_id}")
    assert get_resp.status_code == 404


@pytest.mark.asyncio
async def test_health_endpoint(client):
    response = await client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
