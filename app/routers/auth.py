from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from sqlmodel import select
from ..models import User
from ..db import async_session
import hashlib, os

router = APIRouter()

class RegisterIn(BaseModel):
    email: str
    password: str
    full_name: str = None
    role: str = "client"

class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

@router.post("/register", response_model=TokenOut)
async def register(payload: RegisterIn):
    async with async_session() as session:
        q = await session.exec(select(User).where(User.email == payload.email))
        existing = q.first()
        if existing:
            raise HTTPException(status_code=400, detail="User already exists")
        user = User(email=payload.email, hashed_password=hash_password(payload.password), full_name=payload.full_name, role=payload.role)
        session.add(user)
        await session.commit()
        await session.refresh(user)
        # mocked token
        return {"access_token": f"token-{user.id}"}

@router.post("/login", response_model=TokenOut)
async def login(payload: RegisterIn):
    async with async_session() as session:
        q = await session.exec(select(User).where(User.email == payload.email))
        user = q.first()
        if not user or user.hashed_password != hash_password(payload.password):
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return {"access_token": f"token-{user.id}"}
