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
async def test_create_project(client: AsyncClient) -> None:
    response = await client.post(
        "/api/v1/projects",
        json={"name": "My Project", "description": "desc", "status": "DRAFT"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] is not None
    assert data["name"] == "My Project"
    assert data["status"] == "DRAFT"


@pytest.mark.asyncio
async def test_create_project_minimal(client: AsyncClient) -> None:
    response = await client.post("/api/v1/projects", json={"name": "Minimal"})
    assert response.status_code == 201
    assert response.json()["name"] == "Minimal"


@pytest.mark.asyncio
async def test_create_project_validation_error(client: AsyncClient) -> None:
    response = await client.post("/api/v1/projects", json={"name": ""})
    assert response.status_code == 422


@pytest.mark.asyncio
async def test_get_project(client: AsyncClient) -> None:
    create_resp = await client.post("/api/v1/projects", json={"name": "Get Me"})
    project_id = create_resp.json()["id"]

    response = await client.get(f"/api/v1/projects/{project_id}")
    assert response.status_code == 200
    assert response.json()["id"] == project_id


@pytest.mark.asyncio
async def test_get_project_not_found(client: AsyncClient) -> None:
    response = await client.get("/api/v1/projects/99999")
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_list_projects(client: AsyncClient) -> None:
    await client.post("/api/v1/projects", json={"name": "Project A"})
    await client.post("/api/v1/projects", json={"name": "Project B"})

    response = await client.get("/api/v1/projects")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 2
    assert len(data["items"]) == 2


@pytest.mark.asyncio
async def test_list_projects_filter_status(client: AsyncClient) -> None:
    await client.post("/api/v1/projects", json={"name": "Active", "status": "ACTIVE"})
    await client.post("/api/v1/projects", json={"name": "Draft", "status": "DRAFT"})

    response = await client.get("/api/v1/projects?status=ACTIVE")
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == 1
    assert data["items"][0]["status"] == "ACTIVE"


@pytest.mark.asyncio
async def test_list_projects_search(client: AsyncClient) -> None:
    await client.post("/api/v1/projects", json={"name": "Hydra Alpha"})
    await client.post("/api/v1/projects", json={"name": "Other"})

    response = await client.get("/api/v1/projects?search=Hydra")
    assert response.status_code == 200
    assert response.json()["total"] == 1


@pytest.mark.asyncio
async def test_update_project(client: AsyncClient) -> None:
    create_resp = await client.post("/api/v1/projects", json={"name": "Old"})
    project_id = create_resp.json()["id"]

    response = await client.put(
        f"/api/v1/projects/{project_id}",
        json={"name": "New", "status": "ACTIVE"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "New"
    assert data["status"] == "ACTIVE"


@pytest.mark.asyncio
async def test_update_project_not_found(client: AsyncClient) -> None:
    response = await client.put("/api/v1/projects/99999", json={"name": "X"})
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_project(client: AsyncClient) -> None:
    create_resp = await client.post("/api/v1/projects", json={"name": "Delete Me"})
    project_id = create_resp.json()["id"]

    response = await client.delete(f"/api/v1/projects/{project_id}")
    assert response.status_code == 204

    get_resp = await client.get(f"/api/v1/projects/{project_id}")
    assert get_resp.status_code == 404


@pytest.mark.asyncio
async def test_delete_project_not_found(client: AsyncClient) -> None:
    response = await client.delete("/api/v1/projects/99999")
    assert response.status_code == 404
