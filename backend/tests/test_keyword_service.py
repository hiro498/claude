import pytest

from app.models.keyword import KeywordIntent, KeywordStatus
from app.schemas.keyword import KeywordCreate, KeywordUpdate
from app.services.keyword_service import KeywordService


@pytest.mark.asyncio
async def test_create_and_get_keyword(db_session):
    service = KeywordService(db_session)
    data = KeywordCreate(keyword="SEO対策", project_id=1, intent=KeywordIntent.informational)

    created = await service.create(data)
    await db_session.commit()

    fetched = await service.get_by_id(created.id)
    assert fetched.keyword == "SEO対策"
    assert fetched.intent == KeywordIntent.informational


@pytest.mark.asyncio
async def test_list_by_project_pagination(db_session):
    service = KeywordService(db_session)
    for i in range(15):
        await service.create(KeywordCreate(keyword=f"kw_{i}", project_id=1))
    await db_session.commit()

    result = await service.list_by_project(1, page=1, page_size=10)
    assert result.total == 15
    assert len(result.items) == 10
    assert result.total_pages == 2


@pytest.mark.asyncio
async def test_update_keyword(db_session):
    service = KeywordService(db_session)
    created = await service.create(KeywordCreate(keyword="original", project_id=1))
    await db_session.commit()

    updated = await service.update(created.id, KeywordUpdate(keyword="updated", status=KeywordStatus.archived))
    await db_session.commit()

    assert updated.keyword == "updated"
    assert updated.status == KeywordStatus.archived


@pytest.mark.asyncio
async def test_delete_keyword(db_session):
    from fastapi import HTTPException

    service = KeywordService(db_session)
    created = await service.create(KeywordCreate(keyword="to delete", project_id=1))
    await db_session.commit()

    await service.delete(created.id)
    await db_session.commit()

    with pytest.raises(HTTPException) as exc_info:
        await service.get_by_id(created.id)
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_get_nonexistent_raises_404(db_session):
    from fastapi import HTTPException

    service = KeywordService(db_session)
    with pytest.raises(HTTPException) as exc_info:
        await service.get_by_id(99999)
    assert exc_info.value.status_code == 404


@pytest.mark.asyncio
async def test_list_filtered_by_intent(db_session):
    service = KeywordService(db_session)
    await service.create(KeywordCreate(keyword="how to", project_id=1, intent=KeywordIntent.informational))
    await service.create(KeywordCreate(keyword="buy now", project_id=1, intent=KeywordIntent.transactional))
    await db_session.commit()

    result = await service.list_by_project(1, intent=KeywordIntent.transactional)
    assert result.total == 1
    assert result.items[0].keyword == "buy now"
