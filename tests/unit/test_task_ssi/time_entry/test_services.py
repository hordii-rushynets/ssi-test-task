import os
import sys

# Add the app directory to Python path for both Docker and local environments
if os.path.exists('/app'):  # Docker environment
    sys.path.insert(0, '/app')
else:  # Local environment
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))

from app.test_task_ssi.time_entry import services
from helpers.test_helpers import random_string


def test_create_and_get_time_entry(db_session):
    """Test creating and retrieving a time entry."""
    name = random_string("proj")
    entry = services.create_time_entry(db_session, project_name=name, description=None, hours=1.5)

    fetched = services.get_time_entry(db_session, entry.id)
    assert fetched is not None
    assert fetched.project_name == name
    assert fetched.hours == 1.5
    assert fetched.description is None


def test_update_time_entry_partial(db_session):
    """Test partial update of a time entry."""
    entry = services.create_time_entry(db_session, project_name="A", description="d", hours=2.0)

    updated = services.update_time_entry(db_session, entry_id=entry.id, description="new-d")
    assert updated is not None
    assert updated.description == "new-d"
    assert updated.project_name == "A"
    assert updated.hours == 2.0


def test_list_and_delete(db_session):
    """Test listing and deleting time entries."""
    a = services.create_time_entry(db_session, project_name="A", description=None, hours=1.0)
    b = services.create_time_entry(db_session, project_name="B", description=None, hours=2.0)

    items = services.list_time_entries(db_session)
    ids = {e.id for e in items}
    assert a.id in ids and b.id in ids

    ok = services.delete_time_entry(db_session, entry_id=a.id)
    assert ok is True

    missing = services.get_time_entry(db_session, a.id)
    assert missing is None


def test_get_nonexistent_time_entry(db_session):
    """Test getting a non-existent time entry returns None."""
    result = services.get_time_entry(db_session, 99999)
    assert result is None


def test_delete_nonexistent_time_entry(db_session):
    """Test deleting a non-existent time entry returns False."""
    result = services.delete_time_entry(db_session, entry_id=99999)
    assert result is False


def test_list_time_entries_pagination(db_session):
    """Test pagination in list_time_entries."""
    # Create 5 entries
    for i in range(5):
        services.create_time_entry(db_session, project_name=f"Proj{i}", description=None, hours=1.0)

    # Test pagination
    first_page = services.list_time_entries(db_session, skip=0, limit=2)
    second_page = services.list_time_entries(db_session, skip=2, limit=2)

    assert len(first_page) == 2
    assert len(second_page) == 2
    assert first_page[0].id != second_page[0].id
