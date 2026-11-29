"""
Tests for the POST /activities/{activity_name}/unregister endpoint.

Tests successful unregister, error cases (404, 400), and participant list updates.
"""

from fastapi.testclient import TestClient


def test_unregister_successful(client):
    """
    Test successful unregister from an activity.
    
    AAA Pattern:
    - Arrange: Prepare email that's already registered (from fixtures)
    - Act: Make POST request to unregister
    - Assert: Verify 200 response and success message
    """
    # Arrange
    email = "michael@mergington.edu"  # Already signed up for Chess Club
    activity_name = "Chess Club"

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert "unregistered" in response.json()["message"].lower()
    assert email in response.json()["message"]


def test_unregister_removes_participant_from_activity(client):
    """
    Test that unregister removes the participant from the activity's list.
    
    AAA Pattern:
    - Arrange: Prepare an email that's registered, verify initial count
    - Act: Make unregister POST request
    - Assert: Verify participant is removed from activity
    """
    # Arrange
    email = "michael@mergington.edu"
    activity_name = "Chess Club"
    
    initial_activities = client.get("/activities").json()
    initial_count = len(initial_activities[activity_name]["participants"])
    assert email in initial_activities[activity_name]["participants"]

    # Act
    client.post(f"/activities/{activity_name}/unregister", params={"email": email})

    # Assert
    updated_activities = client.get("/activities").json()
    assert email not in updated_activities[activity_name]["participants"]
    assert len(updated_activities[activity_name]["participants"]) == initial_count - 1


def test_unregister_nonexistent_activity_returns_404(client):
    """
    Test that unregistering from a non-existent activity returns 404.
    
    AAA Pattern:
    - Arrange: Prepare email and non-existent activity name
    - Act: Make POST request to unregister from non-existent activity
    - Assert: Verify 404 response with appropriate error message
    """
    # Arrange
    email = "student@mergington.edu"
    activity_name = "Nonexistent Activity"

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_unregister_not_registered_returns_400(client):
    """
    Test that unregistering when not registered returns 400.
    
    AAA Pattern:
    - Arrange: Prepare an email that's NOT registered for an activity
    - Act: Try to unregister from activity where not registered
    - Assert: Verify 400 response with appropriate error message
    """
    # Arrange
    email = "student@mergington.edu"  # Not registered
    activity_name = "Soccer Team"  # Empty participants list

    # Act
    response = client.post(
        f"/activities/{activity_name}/unregister",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    assert "not registered" in response.json()["detail"].lower()
