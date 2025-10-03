import os
import sys

import pytest

# Add the app directory to Python path for both Docker and local environments
if os.path.exists('/app'):  # Docker environment
    sys.path.insert(0, '/app')
else:  # Local environment
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))

from helpers.test_helpers import random_string


class TestTimeEntryRoutes:
    """Unit tests for TimeEntry API routes."""

    def test_create_and_get(self, client):
        """Test creating and retrieving a time entry via API."""
        payload = {"project_name": random_string("p"), "description": None, "hours": 1.25}
        response = client.post("/api/v1/time-entries", json=payload)
        assert response.status_code == 201, response.text
        data = response.json()
        entry_id = data["id"]

        response = client.get(f"/api/v1/time-entries/{entry_id}")
        assert response.status_code == 200
        assert response.json()["project_name"] == payload["project_name"]

    def test_patch_update(self, client):
        """Test PATCH update of a time entry via API."""
        payload = {"project_name": "X", "description": "d", "hours": 2.0}
        response = client.post("/api/v1/time-entries", json=payload)
        entry_id = response.json()["id"]

        response = client.patch(f"/api/v1/time-entries/{entry_id}", json={"hours": 3.5})
        assert response.status_code == 200
        assert response.json()["hours"] == 3.5

    def test_list_and_delete(self, client):
        """Test listing and deleting time entries via API."""
        client.post("/api/v1/time-entries", json={"project_name": "A", "description": None, "hours": 1.0})
        client.post("/api/v1/time-entries", json={"project_name": "B", "description": None, "hours": 2.0})

        response = client.get("/api/v1/time-entries")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

        entry_id = response.json()[0]["id"]
        response = client.delete(f"/api/v1/time-entries/{entry_id}")
        assert response.status_code == 204

    @pytest.mark.parametrize("endpoint,method,expected_status", [
        ("/api/v1/time-entries/99999", "get", 404),
        ("/api/v1/time-entries/99999", "delete", 404),
    ])
    def test_nonexistent_time_entry_operations(self, client, endpoint, method, expected_status):
        """Test operations on non-existent time entries return 404."""
        if method == "get":
            response = client.get(endpoint)
        elif method == "delete":
            response = client.delete(endpoint)

        assert response.status_code == expected_status

    def test_patch_nonexistent_time_entry(self, client):
        """Test patching a non-existent time entry returns 404."""
        response = client.patch("/api/v1/time-entries/99999", json={"hours": 1.0})
        assert response.status_code == 404

    @pytest.mark.parametrize("invalid_payload,expected_status", [
        ({"project_name": "Test", "description": None, "hours": -1.0}, 422),  # Negative hours
        ({"description": "Test", "hours": 1.0}, 422),  # Missing required field
        ({"project_name": "Test", "hours": 0.0}, 422),  # Zero hours
    ])
    def test_create_time_entry_validation(self, client, invalid_payload, expected_status):
        """Test validation of time entry creation with various invalid inputs."""
        response = client.post("/api/v1/time-entries", json=invalid_payload)
        assert response.status_code == expected_status

    def test_list_time_entries_pagination(self, client):
        """Test pagination in list endpoint."""
        # Create 5 entries
        for i in range(5):
            client.post("/api/v1/time-entries", json={"project_name": f"Proj{i}", "description": None, "hours": 1.0})

        # Test pagination
        response = client.get("/api/v1/time-entries?skip=0&limit=2")
        assert response.status_code == 200
        assert len(response.json()) == 2

        response = client.get("/api/v1/time-entries?skip=2&limit=2")
        assert response.status_code == 200
        assert len(response.json()) == 2

    @pytest.mark.parametrize("update_data", [
        {"project_name": "Updated Project"},
        {"description": "Updated Description"},
        {"hours": 5.5},
        {"project_name": "New Name", "description": "New Desc", "hours": 3.0},
    ])
    def test_patch_various_fields(self, client, update_data):
        """Test PATCH updates with various field combinations."""
        # Create initial entry
        payload = {"project_name": "Original", "description": "Original", "hours": 1.0}
        response = client.post("/api/v1/time-entries", json=payload)
        entry_id = response.json()["id"]

        # Update with test data
        response = client.patch(f"/api/v1/time-entries/{entry_id}", json=update_data)
        assert response.status_code == 200

        # Verify update
        response = client.get(f"/api/v1/time-entries/{entry_id}")
        assert response.status_code == 200
        data = response.json()

        for key, value in update_data.items():
            assert data[key] == value

    def test_create_time_entry_with_all_fields(self, client):
        """Test creating time entry with all fields populated."""
        payload = {
            "project_name": "Complete Project",
            "description": "Complete description with details",
            "hours": 2.5
        }
        response = client.post("/api/v1/time-entries", json=payload)

        assert response.status_code == 201
        data = response.json()
        assert data["project_name"] == payload["project_name"]
        assert data["description"] == payload["description"]
        assert data["hours"] == payload["hours"]
        assert "id" in data
        assert "created_at" in data
        assert "updated_at" in data

    def test_list_empty_time_entries(self, client):
        """Test listing when no time entries exist."""
        # Note: This test may not be truly empty due to other tests creating data
        # We'll just verify the endpoint works and returns a list
        response = client.get("/api/v1/time-entries")
        assert response.status_code == 200
        assert isinstance(response.json(), list)

    @pytest.mark.parametrize("query_params", [
        "?skip=0&limit=10",
        "?skip=5&limit=5",
        "?limit=1",
        "?skip=10",
    ])
    def test_list_with_query_parameters(self, client, query_params):
        """Test list endpoint with various query parameters."""
        # Create some test data
        for i in range(3):
            client.post("/api/v1/time-entries", json={"project_name": f"Test{i}", "hours": 1.0})

        response = client.get(f"/api/v1/time-entries{query_params}")
        assert response.status_code == 200
        assert isinstance(response.json(), list)


