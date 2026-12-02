from app.api.routes.rooms import router
from fastapi import FastAPI


app = FastAPI(title="Campus Room Booking")
app.include_router(router, prefix="/api/v1", tags=["Rooms v1"])
