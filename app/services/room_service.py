from app.repositories.room_repository import Room, find_room


def get_room(room_id: int) -> Room | None:
    return find_room(room_id)
