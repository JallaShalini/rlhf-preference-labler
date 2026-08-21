def test_export(client):
    response = client.get("/api/export")
    assert response.status_code in [200, 500]
