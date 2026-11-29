"""
Tests for the GET /activities endpoint.

Tests retrieval of all activities and response structure validation.
"""

from fastapi.testclient import TestClient


def test_get_activities_returns_dict(client):
    """
    Test that GET /activities returns a dictionary of activities.
    
    AAA Pattern:
    - Arrange: Use client fixture
    - Act: Make GET request to /activities
    - Assert: Verify response is 200 OK and contains dict
    """
    # Arrange
    # (client is already arranged by fixture)

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert isinstance(response.json(), dict)


def test_get_activities_contains_expected_activities(client):
    """
    Test that GET /activities returns all expected activities.
    
    AAA Pattern:
    - Arrange: Use client fixture
    - Act: Make GET request to /activities
    - Assert: Verify response contains all 9 activities
    """
    # Arrange
    expected_activities = [
        "Chess Club",
        "Programming Class",
        "Gym Class",
        "Soccer Team",
        "Basketball Team",
        "Art Club",
        "Drama Club",
        "Debate Team",
        "Science Olympiad"
    ]

    # Act
    response = client.get("/activities")
    activities = response.json()

    # Assert
    for activity in expected_activities:
        assert activity in activities


def test_get_activities_has_required_fields(client):
    """
    Test that each activity has the required fields.
    
    AAA Pattern:
    - Arrange: Use client fixture and define required fields
    - Act: Make GET request to /activities
    - Assert: Verify each activity has all required fields
    """
    # Arrange
    required_fields = {"description", "schedule", "max_participants", "participants"}

    # Act
    response = client.get("/activities")
    activities = response.json()

    # Assert
    for activity_name, activity_data in activities.items():
        assert isinstance(activity_data, dict)
        assert required_fields.issubset(activity_data.keys()), \
            f"Activity '{activity_name}' missing required fields"


def test_get_activities_response_has_correct_data_types(client):
    """
    Test that activity fields have correct data types.
    
    AAA Pattern:
    - Arrange: Use client fixture
    - Act: Make GET request to /activities
    - Assert: Verify correct data types for all fields
    """
    # Arrange
    # (client is already arranged by fixture)

    # Act
    response = client.get("/activities")
    activities = response.json()

    # Assert
    for activity_name, activity_data in activities.items():
        assert isinstance(activity_name, str)
        assert isinstance(activity_data["description"], str)
        assert isinstance(activity_data["schedule"], str)
        assert isinstance(activity_data["max_participants"], int)
        assert isinstance(activity_data["participants"], list)
        for participant in activity_data["participants"]:
            assert isinstance(participant, str)
