from fastapi import APIRouter, HTTPException
from typing import List
from ..models import Booking, Master
from ..db import async_session
from sqlmodel import select
from datetime import timedelta

router = APIRouter()

@router.post("/", response_model=Booking)
async def create_booking(booking: Booking):
    # simple check: master availability (no overlapping bookings)
    async with async_session() as session:
        q = await session.exec(select(Booking).where(Booking.master_id == booking.master_id))
        existing = q.all()
        for b in existing:
            if not (booking.end_time <= b.start_time or booking.start_time >= b.end_time):
                raise HTTPException(status_code=400, detail="Master not available at this time")
        session.add(booking)
        await session.commit()
        await session.refresh(booking)
        return booking

@router.get("/", response_model=List[Booking])
async def list_bookings():
    async with async_session() as session:
        q = await session.exec(select(Booking))
        return q.all()
