"""
Tests for the POST /activities/{activity_name}/signup endpoint.

Tests successful signup, error cases (404, 400), and participant list updates.
"""

from fastapi.testclient import TestClient


def test_signup_successful(client):
    """
    Test successful signup for an activity.
    
    AAA Pattern:
    - Arrange: Prepare email and activity name
    - Act: Make POST request to signup
    - Assert: Verify 200 response and success message
    """
    # Arrange
    email = "new_student@mergington.edu"
    activity_name = "Soccer Team"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 200
    assert "Signed up" in response.json()["message"]
    assert email in response.json()["message"]


def test_signup_adds_participant_to_activity(client):
    """
    Test that signup adds the participant to the activity's participant list.
    
    AAA Pattern:
    - Arrange: Prepare email and activity name, get initial participants
    - Act: Make signup POST request
    - Assert: Verify participant appears in /activities response
    """
    # Arrange
    email = "new_student@mergington.edu"
    activity_name = "Soccer Team"
    
    initial_activities = client.get("/activities").json()
    initial_count = len(initial_activities[activity_name]["participants"])

    # Act
    client.post(f"/activities/{activity_name}/signup", params={"email": email})

    # Assert
    updated_activities = client.get("/activities").json()
    assert email in updated_activities[activity_name]["participants"]
    assert len(updated_activities[activity_name]["participants"]) == initial_count + 1


def test_signup_nonexistent_activity_returns_404(client):
    """
    Test that signing up for a non-existent activity returns 404.
    
    AAA Pattern:
    - Arrange: Prepare email and non-existent activity name
    - Act: Make POST request to signup for non-existent activity
    - Assert: Verify 404 response with appropriate error message
    """
    # Arrange
    email = "student@mergington.edu"
    activity_name = "Nonexistent Activity"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()


def test_signup_duplicate_returns_400(client):
    """
    Test that signing up twice for the same activity returns 400.
    
    AAA Pattern:
    - Arrange: Prepare an email that's already registered (from fixtures)
    - Act: Try to sign up the same email again
    - Assert: Verify 400 response with appropriate error message
    """
    # Arrange
    email = "michael@mergington.edu"  # Already signed up for Chess Club
    activity_name = "Chess Club"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email}
    )

    # Assert
    assert response.status_code == 400
    assert "already signed up" in response.json()["detail"].lower()
