from app.services.room_service import get_room


def test_fixture_and_missing_room():
    assert get_room(12).room_number == "A204"
    assert get_room(999) is None
