import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from src.app import activities, app


class UnregisterTests(unittest.TestCase):
    def setUp(self):
        self.activities = patch.dict(
            activities,
            {"Chess Club": {"participants": ["student@example.com", "other@example.com", "student@example.com"]}},
            clear=True,
        )
        self.activities.start()
        self.addCleanup(self.activities.stop)
        self.client = TestClient(app)

    def test_unregister_removes_all_entries_and_allows_signup_again(self):
        url = "/activities/Chess%20Club/signup"
        response = self.client.delete(url, params={"email": "student@example.com"})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(activities["Chess Club"]["participants"], ["other@example.com"])
        self.assertEqual(self.client.post(url, params={"email": "student@example.com"}).status_code, 200)

    def test_unknown_activity_or_participant_is_rejected(self):
        response = self.client.delete("/activities/Unknown/signup", params={"email": "student@example.com"})
        self.assertEqual(response.status_code, 404)
        response = self.client.delete("/activities/Chess%20Club/signup", params={"email": "missing@example.com"})
        self.assertEqual(response.status_code, 404)
        self.assertEqual(activities["Chess Club"]["participants"].count("student@example.com"), 2)

    def test_email_is_required(self):
        self.assertEqual(self.client.delete("/activities/Chess%20Club/signup").status_code, 422)


if __name__ == "__main__":
    unittest.main()
