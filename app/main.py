from fastapi import FastAPI
from .db import init_db
from .routers import auth, services, masters, booking, reviews, admin, notifications

app = FastAPI(title="Salon Booking API")

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(services.router, prefix="/services", tags=["services"])
app.include_router(masters.router, prefix="/masters", tags=["masters"])
app.include_router(booking.router, prefix="/booking", tags=["booking"])
app.include_router(reviews.router, prefix="/reviews", tags=["reviews"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])
app.include_router(notifications.router, prefix="/notifications", tags=["notifications"])

@app.on_event("startup")
async def on_startup():
    await init_db()
