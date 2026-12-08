def test_unregister_removes_all_entries_and_allows_signup_again(client, activity_data):
    activity_data["Chess Club"]["participants"].append("student@example.com")
    url = "/activities/Chess%20Club/signup"

    response = client.delete(url, params={"email": "student@example.com"})

    assert response.status_code == 200
    assert response.json() == {"message": "Unregistered student@example.com from Chess Club"}
    assert client.get("/activities").json()["Chess Club"]["participants"] == ["other@example.com"]
    assert client.post(url, params={"email": "student@example.com"}).status_code == 200


def test_unregister_rejects_unknown_activity_or_participant(client):
    response = client.delete(
        "/activities/Unknown/signup", params={"email": "student@example.com"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"

    response = client.delete(
        "/activities/Chess%20Club/signup", params={"email": "missing@example.com"}
    )
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert client.get("/activities").json()["Chess Club"]["participants"] == [
        "student@example.com",
        "other@example.com",
    ]


def test_unregister_requires_email(client):
    assert client.delete("/activities/Chess%20Club/signup").status_code == 422
