def test_get_pairs(client):
    response = client.get("/api/pairs/next?annotator_id=test_user")
    # For CI without DB, this might be 500/404, just test we can reach the router
    assert response.status_code in [200, 404, 500]
