from pydantic import BaseModel


class RoomResponse(BaseModel):
    id: int
    room: str
    capacity: int
    available: bool
