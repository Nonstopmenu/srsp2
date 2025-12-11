from fastapi import APIRouter
from typing import List
from ..models import Review, Master
from ..db import async_session
from sqlmodel import select
from sqlalchemy import func

router = APIRouter()

@router.post("/", response_model=Review)
async def add_review(review: Review):
    async with async_session() as session:
        session.add(review)
        await session.commit()
        await session.refresh(review)
        # update average rating for master
        q = await session.exec(select(Review).where(Review.master_id == review.master_id))
        all_reviews = q.all()
        if all_reviews:
            avg = sum(r.rating for r in all_reviews) / len(all_reviews)
            m = await session.get(Master, review.master_id)
            if m:
                m.rating = avg
                session.add(m)
                await session.commit()
        return review

@router.get("/", response_model=List[Review])
async def list_reviews(master_id: int = None):
    async with async_session() as session:
        if master_id:
            q = await session.exec(select(Review).where(Review.master_id == master_id))
        else:
            q = await session.exec(select(Review))
        return q.all()
