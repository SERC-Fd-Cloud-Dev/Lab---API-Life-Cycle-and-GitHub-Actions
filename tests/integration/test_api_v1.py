def test_missing_room(client):
    response = client.get("/api/v1/rooms/999")
    assert response.status_code == 404
