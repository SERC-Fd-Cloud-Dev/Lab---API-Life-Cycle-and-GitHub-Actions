from fastapi import APIRouter, HTTPException

from app.api.schemas.room import RoomResponse
from app.services.room_service import get_room

router = APIRouter()


@router.get("/rooms/{room_id}", response_model=RoomResponse)
def read_room(room_id: int) -> RoomResponse:
    room = get_room(room_id)
    if room is None:
        raise HTTPException(status_code=404, detail="Room not found")
    return RoomResponse(
        id=room.id,
        room=room.room_number,
        capacity=room.capacity,
        available=room.available,
    )
