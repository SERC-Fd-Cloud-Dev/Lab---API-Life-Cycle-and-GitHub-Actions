def test_room_12_keeps_the_client_contract(client):
    response = client.get("/api/v1/rooms/12")
    assert response.status_code == 200
    assert response.headers["content-type"].split(";")[0] == "application/json"
    assert response.json() == {
        "id": 12,
        "room": "A204",
        "capacity": 30,
        "available": True,
    }
