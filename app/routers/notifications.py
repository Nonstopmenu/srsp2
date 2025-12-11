from fastapi import APIRouter
from typing import List
from pydantic import BaseModel

router = APIRouter()

class Notification(BaseModel):
    id: int
    user_id: int
    text: str

# simple in-memory mock
NOTIFICATIONS = []

@router.post("/send")
async def send_notification(n: Notification):
    NOTIFICATIONS.append(n.dict())
    return {"status":"sent", "detail": n}

@router.get("/", response_model=List[Notification])
async def list_notifications(user_id: int = None):
    if user_id:
        return [x for x in NOTIFICATIONS if x["user_id"] == user_id]
    return NOTIFICATIONS
