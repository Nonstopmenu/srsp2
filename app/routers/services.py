from fastapi import APIRouter, HTTPException
from typing import List
from ..models import Service
from ..db import async_session
from sqlmodel import select

router = APIRouter()

@router.get("/", response_model=List[Service])
async def list_services(category: str = None):
    async with async_session() as session:
        q = await session.exec(select(Service) if not category else select(Service).where(Service.category == category))
        return q.all()

@router.post("/", response_model=Service)
async def create_service(service: Service):
    async with async_session() as session:
        session.add(service)
        await session.commit()
        await session.refresh(service)
        return service
