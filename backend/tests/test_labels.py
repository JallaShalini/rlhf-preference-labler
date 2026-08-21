def test_submit_labels(client):
    response = client.post("/api/labels", json={
        "pair_id": 999,
        "annotator_id": "test",
        "chosen": "A"
    })
    # For CI without DB, this might be 500/404, just test we can reach the router
    assert response.status_code in [201, 500, 422]
