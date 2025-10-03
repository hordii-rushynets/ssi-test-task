from typing import List, Optional

from sqlalchemy.orm import Session

from .models import TimeEntry


def list_time_entries(db: Session, skip: int = 0, limit: int = 100) -> List[TimeEntry]:
    return db.query(TimeEntry).offset(skip).limit(limit).all()


def get_time_entry(db: Session, entry_id: int) -> Optional[TimeEntry]:
    return db.query(TimeEntry).filter(TimeEntry.id == entry_id).first()


def create_time_entry(db: Session, *, project_name: str, description: Optional[str], hours: float) -> TimeEntry:
    db_entry = TimeEntry(project_name=project_name, description=description, hours=hours)
    db.add(db_entry)
    db.commit()
    db.refresh(db_entry)
    return db_entry


def update_time_entry(
    db: Session,
    *,
    entry_id: int,
    project_name: Optional[str] = None,
    description: Optional[str] = None,
    hours: Optional[float] = None,
) -> Optional[TimeEntry]:
    db_entry = get_time_entry(db, entry_id)
    if not db_entry:
        return None

    if project_name is not None:
        db_entry.project_name = project_name
    if description is not None:
        db_entry.description = description
    if hours is not None:
        db_entry.hours = hours

    db.commit()
    db.refresh(db_entry)
    return db_entry


def delete_time_entry(db: Session, *, entry_id: int) -> bool:
    db_entry = get_time_entry(db, entry_id)
    if not db_entry:
        return False
    db.delete(db_entry)
    db.commit()
    return True


