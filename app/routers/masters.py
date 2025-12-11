from fastapi import APIRouter
from typing import List
from ..models import Master
from ..db import async_session
from sqlmodel import select

router = APIRouter()

@router.get("/", response_model=List[Master])
async def list_masters():
    async with async_session() as session:
        q = await session.exec(select(Master))
        return q.all()

@router.post("/", response_model=Master)
async def create_master(master: Master):
    async with async_session() as session:
        session.add(master)
        await session.commit()
        await session.refresh(master)
        return master
