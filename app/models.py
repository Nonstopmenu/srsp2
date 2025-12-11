from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from datetime import datetime

class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str = Field(index=True, nullable=False)
    hashed_password: str
    full_name: Optional[str]
    role: str = "client"  # client | admin | master

    bookings: List["Booking"] = Relationship(back_populates="client")
    reviews: List["Review"] = Relationship(back_populates="client")

class Service(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    category: Optional[str]
    price: int
    duration_minutes: int
    description: Optional[str]

class Master(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    full_name: str
    specialization: Optional[str]
    rating: Optional[float] = 0.0

    bookings: List["Booking"] = Relationship(back_populates="master")
    services: List[Service] = Relationship(back_populates="")

class Booking(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    client_id: Optional[int] = Field(default=None, foreign_key="user.id")
    master_id: Optional[int] = Field(default=None, foreign_key="master.id")
    service_id: Optional[int] = Field(default=None, foreign_key="service.id")
    start_time: datetime
    end_time: datetime
    status: str = "pending"  # pending | confirmed | cancelled | completed

    client: Optional[User] = Relationship(back_populates="bookings")
    master: Optional[Master] = Relationship(back_populates="bookings")

class Review(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    client_id: Optional[int] = Field(default=None, foreign_key="user.id")
    master_id: Optional[int] = Field(default=None, foreign_key="master.id")
    rating: int
    comment: Optional[str]
    created_at: datetime = Field(default_factory=datetime.utcnow)

    client: Optional[User] = Relationship(back_populates="reviews")
