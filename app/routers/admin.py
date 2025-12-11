from fastapi import APIRouter, HTTPException
from ..models import Master, Service
from ..db import async_session

router = APIRouter()

@router.delete("/master/{master_id}")
async def delete_master(master_id: int):
    async with async_session() as session:
        m = await session.get(Master, master_id)
        if not m:
            raise HTTPException(status_code=404, detail="Master not found")
        await session.delete(m)
        await session.commit()
        return {"status": "ok"}

@router.post("/service/")
async def admin_create_service(service: Service):
    async with async_session() as session:
        session.add(service)
        await session.commit()
        await session.refresh(service)
        return service
