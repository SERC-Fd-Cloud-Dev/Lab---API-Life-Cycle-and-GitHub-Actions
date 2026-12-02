from dataclasses import dataclass


@dataclass(frozen=True)
class Room:
    id: int
    room_number: str
    capacity: int
    available: bool
    building: str | None


ROOMS = {
    12: Room(12, "A204", 30, True, "A"),
    13: Room(13, "B106", 24, False, None),
}


def find_room(room_id: int) -> Room | None:
    return ROOMS.get(room_id)
