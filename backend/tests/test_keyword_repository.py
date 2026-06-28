import pytest
import pytest_asyncio

from app.models.keyword import KeywordIntent, KeywordStatus
from app.repositories.keyword_repository import KeywordRepository
from app.schemas.keyword import KeywordCreate, KeywordUpdate


@pytest.mark.asyncio
async def test_create_keyword(db_session):
    repo = KeywordRepository(db_session)
    data = KeywordCreate(
        keyword="SEOツール",
        project_id=1,
        intent=KeywordIntent.informational,
    )
    keyword = await repo.create(data)
    await db_session.commit()

    assert keyword.id is not None
    assert keyword.keyword == "SEOツール"
    assert keyword.project_id == 1
    assert keyword.status == KeywordStatus.active


@pytest.mark.asyncio
async def test_get_by_id(db_session):
    repo = KeywordRepository(db_session)
    created = await repo.create(
        KeywordCreate(keyword="テストキーワード", project_id=1)
    )
    await db_session.commit()

    fetched = await repo.get_by_id(created.id)
    assert fetched is not None
    assert fetched.keyword == "テストキーワード"


@pytest.mark.asyncio
async def test_get_by_id_not_found(db_session):
    repo = KeywordRepository(db_session)
    result = await repo.get_by_id(99999)
    assert result is None


@pytest.mark.asyncio
async def test_get_by_project_with_pagination(db_session):
    repo = KeywordRepository(db_session)
    for i in range(5):
        await repo.create(KeywordCreate(keyword=f"keyword_{i}", project_id=1))
    await db_session.commit()

    keywords, total = await repo.get_by_project(1, page=1, page_size=3)
    assert total == 5
    assert len(keywords) == 3


@pytest.mark.asyncio
async def test_get_by_project_filter_by_status(db_session):
    repo = KeywordRepository(db_session)
    await repo.create(KeywordCreate(keyword="active_kw", project_id=1, status=KeywordStatus.active))
    await repo.create(KeywordCreate(keyword="archived_kw", project_id=1, status=KeywordStatus.archived))
    await db_session.commit()

    active, total = await repo.get_by_project(1, status=KeywordStatus.active)
    assert total == 1
    assert active[0].keyword == "active_kw"


@pytest.mark.asyncio
async def test_get_by_project_search(db_session):
    repo = KeywordRepository(db_session)
    await repo.create(KeywordCreate(keyword="python tutorial", project_id=1))
    await repo.create(KeywordCreate(keyword="java tutorial", project_id=1))
    await repo.create(KeywordCreate(keyword="unrelated term", project_id=1))
    await db_session.commit()

    results, total = await repo.get_by_project(1, search="tutorial")
    assert total == 2


@pytest.mark.asyncio
async def test_update_keyword(db_session):
    repo = KeywordRepository(db_session)
    created = await repo.create(KeywordCreate(keyword="old keyword", project_id=1))
    await db_session.commit()

    updated = await repo.update(created.id, KeywordUpdate(keyword="new keyword", status=KeywordStatus.archived))
    await db_session.commit()

    assert updated.keyword == "new keyword"
    assert updated.status == KeywordStatus.archived


@pytest.mark.asyncio
async def test_delete_keyword(db_session):
    repo = KeywordRepository(db_session)
    created = await repo.create(KeywordCreate(keyword="to delete", project_id=1))
    await db_session.commit()

    deleted = await repo.delete(created.id)
    await db_session.commit()

    assert deleted is True
    assert await repo.get_by_id(created.id) is None


@pytest.mark.asyncio
async def test_delete_nonexistent_keyword(db_session):
    repo = KeywordRepository(db_session)
    deleted = await repo.delete(99999)
    assert deleted is False


@pytest.mark.asyncio
async def test_bulk_create(db_session):
    repo = KeywordRepository(db_session)
    items = [KeywordCreate(keyword=f"bulk_{i}", project_id=1) for i in range(10)]
    keywords = await repo.bulk_create(items)
    await db_session.commit()

    assert len(keywords) == 10
    assert all(kw.id is not None for kw in keywords)


@pytest.mark.asyncio
async def test_exists_in_project(db_session):
    repo = KeywordRepository(db_session)
    await repo.create(KeywordCreate(keyword="existing keyword", project_id=1))
    await db_session.commit()

    assert await repo.exists_in_project(1, "existing keyword") is True
    assert await repo.exists_in_project(1, "nonexistent") is False
    assert await repo.exists_in_project(2, "existing keyword") is False
