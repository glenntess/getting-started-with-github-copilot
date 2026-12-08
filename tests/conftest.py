from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def activity_data():
    data = {
        "Chess Club": {
            "description": "Play chess",
            "schedule": "Fridays",
            "max_participants": 12,
            "participants": ["student@example.com", "other@example.com"],
        }
    }
    with patch.dict(activities, data, clear=True):
        yield data


@pytest.fixture
def client(activity_data):
    with TestClient(app) as test_client:
        yield test_client
