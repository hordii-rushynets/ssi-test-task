import os
import sys

import pytest

# Add the app directory to Python path for both Docker and local environments
if os.path.exists('/app'):  # Docker environment
    sys.path.insert(0, '/app')
else:  # Local environment
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from fastapi.testclient import TestClient


class TestTimeEntriesIntegration:
    """Integration tests for TimeEntries CRUD operations."""

    @pytest.fixture(autouse=True)
    def setup_client(self, app_with_overrides):
        """Setup test client for each test."""
        self.client = TestClient(app_with_overrides)

    def test_end_to_end_flow(self):
        """Test complete CRUD flow for time entries."""
        # Create
        create_payload = {"project_name": "Proj", "description": "desc", "hours": 1.0}
        response = self.client.post("/api/v1/time-entries", json=create_payload)
        assert response.status_code == 201
        entry = response.json()

        # Read
        response = self.client.get(f"/api/v1/time-entries/{entry['id']}")
        assert response.status_code == 200
        assert response.json()["project_name"] == "Proj"

        # Patch
        response = self.client.patch(f"/api/v1/time-entries/{entry['id']}", json={"description": "changed"})
        assert response.status_code == 200
        assert response.json()["description"] == "changed"

        # List
        response = self.client.get("/api/v1/time-entries")
        assert response.status_code == 200
        assert len(response.json()) >= 1

        # Delete
        response = self.client.delete(f"/api/v1/time-entries/{entry['id']}")
        assert response.status_code == 204

    def test_multiple_time_entries_workflow(self):
        """Test workflow with multiple time entries."""
        # Create multiple entries
        entries = []
        for i in range(3):
            payload = {"project_name": f"Project{i}", "description": f"Description{i}", "hours": float(i + 1)}
            response = self.client.post("/api/v1/time-entries", json=payload)
            assert response.status_code == 201
            entries.append(response.json())

        # List all entries
        response = self.client.get("/api/v1/time-entries")
        assert response.status_code == 200
        assert len(response.json()) == 3

        # Update one entry
        entry_id = entries[0]["id"]
        response = self.client.patch(f"/api/v1/time-entries/{entry_id}", json={"hours": 5.0})
        assert response.status_code == 200
        assert response.json()["hours"] == 5.0

        # Delete one entry
        response = self.client.delete(f"/api/v1/time-entries/{entry_id}")
        assert response.status_code == 204

        # Verify deletion
        response = self.client.get("/api/v1/time-entries")
        assert response.status_code == 200
        assert len(response.json()) == 2

    @pytest.mark.parametrize("project_name,hours,description", [
        ("Project A", 1.5, "Description A"),
        ("Project B", 2.0, "Description B"),
        ("Project C", 0.5, None),
    ])
    def test_create_time_entry_variations(self, project_name, hours, description):
        """Test creating time entries with different data variations."""
        payload = {"project_name": project_name, "description": description, "hours": hours}
        response = self.client.post("/api/v1/time-entries", json=payload)
        
        assert response.status_code == 201
        data = response.json()
        assert data["project_name"] == project_name
        assert data["hours"] == hours
        assert data["description"] == description

    def test_concurrent_operations(self):
        """Test concurrent operations on time entries."""
        # Create initial entry
        payload = {"project_name": "Concurrent Test", "description": "Test", "hours": 1.0}
        response = self.client.post("/api/v1/time-entries", json=payload)
        assert response.status_code == 201
        entry_id = response.json()["id"]

        # Perform multiple operations
        operations = [
            {"type": "patch", "data": {"description": "Updated 1"}},
            {"type": "patch", "data": {"hours": 2.0}},
            {"type": "patch", "data": {"project_name": "Updated Project"}},
        ]

        for op in operations:
            if op["type"] == "patch":
                response = self.client.patch(f"/api/v1/time-entries/{entry_id}", json=op["data"])
                assert response.status_code == 200

        # Verify final state
        response = self.client.get(f"/api/v1/time-entries/{entry_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["project_name"] == "Updated Project"
        assert data["hours"] == 2.0
        assert data["description"] == "Updated 1"

    def test_error_handling_flow(self):
        """Test error handling in the complete flow."""
        # Test getting non-existent entry
        response = self.client.get("/api/v1/time-entries/99999")
        assert response.status_code == 404

        # Test patching non-existent entry
        response = self.client.patch("/api/v1/time-entries/99999", json={"hours": 1.0})
        assert response.status_code == 404

        # Test deleting non-existent entry
        response = self.client.delete("/api/v1/time-entries/99999")
        assert response.status_code == 404

        # Test creating with invalid data
        invalid_payload = {"project_name": "Test", "hours": -1.0}
        response = self.client.post("/api/v1/time-entries", json=invalid_payload)
        assert response.status_code == 422


