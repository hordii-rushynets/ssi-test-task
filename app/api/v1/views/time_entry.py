from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.v1.schemas.time_entry import TimeEntryCreate, TimeEntryResponse, TimeEntryUpdate
from app.infrastructure.database import get_db
from app.test_task_ssi.time_entry.services import (
    create_time_entry,
    delete_time_entry,
    get_time_entry,
    list_time_entries,
    update_time_entry,
)

time_entries_router = APIRouter(prefix="/time-entries", tags=["time-entries"])


@time_entries_router.get("", response_model=List[TimeEntryResponse])
async def get_time_entries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return list_time_entries(db, skip=skip, limit=limit)


@time_entries_router.get("/{entry_id}", response_model=TimeEntryResponse)
async def get_time_entry_by_id(entry_id: int, db: Session = Depends(get_db)):
    entry = get_time_entry(db, entry_id)
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="TimeEntry not found")
    return entry


@time_entries_router.post("", response_model=TimeEntryResponse, status_code=status.HTTP_201_CREATED)
async def create_time_entry_endpoint(payload: TimeEntryCreate, db: Session = Depends(get_db)):
    return create_time_entry(db, project_name=payload.project_name, description=payload.description, hours=payload.hours)


@time_entries_router.patch("/{entry_id}", response_model=TimeEntryResponse)
async def update_time_entry_endpoint(entry_id: int, payload: TimeEntryUpdate, db: Session = Depends(get_db)):
    entry = update_time_entry(
        db,
        entry_id=entry_id,
        project_name=payload.project_name,
        description=payload.description,
        hours=payload.hours,
    )
    if not entry:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="TimeEntry not found")
    return entry


@time_entries_router.delete("/{entry_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_time_entry_endpoint(entry_id: int, db: Session = Depends(get_db)):
    ok = delete_time_entry(db, entry_id=entry_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="TimeEntry not found")
    return None


