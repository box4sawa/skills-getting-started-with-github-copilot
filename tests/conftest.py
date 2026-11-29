"""
Pytest configuration and fixtures for the Mergington High School API tests.

Provides fixtures for FastAPI app instance, test client, and isolated activities data.
"""

import pytest
from copy import deepcopy
from fastapi.testclient import TestClient
from src.app import app, activities as app_activities


@pytest.fixture
def client(sample_activities):
    """
    Provide a TestClient instance with an isolated copy of activities data.
    
    Each test gets a fresh TestClient with a reset copy of activities data
    to ensure test isolation.
    """
    # Reset the app's activities to the sample data
    app_activities.clear()
    app_activities.update(deepcopy(sample_activities))
    
    return TestClient(app)


@pytest.fixture
def sample_activities():
    """
    Provide sample activities data for test assertions.
    
    This matches the structure defined in the app.
    """
    return {
        "Chess Club": {
            "description": "Learn strategies and compete in chess tournaments",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
        },
        "Programming Class": {
            "description": "Learn programming fundamentals and build software projects",
            "schedule": "Tuesdays and Thursdays, 3:30 PM - 4:30 PM",
            "max_participants": 20,
            "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
        },
        "Gym Class": {
            "description": "Physical education and sports activities",
            "schedule": "Mondays, Wednesdays, Fridays, 2:00 PM - 3:00 PM",
            "max_participants": 30,
            "participants": ["john@mergington.edu", "olivia@mergington.edu"]
        },
        "Soccer Team": {
            "description": "Practice soccer skills and compete in team matches",
            "schedule": "Tuesdays and Thursdays, 4:00 PM - 5:30 PM",
            "max_participants": 22,
            "participants": []
        },
        "Basketball Team": {
            "description": "Develop basketball skills and participate in games",
            "schedule": "Mondays and Wednesdays, 3:30 PM - 5:00 PM",
            "max_participants": 15,
            "participants": []
        },
        "Art Club": {
            "description": "Explore painting, drawing, and other visual arts",
            "schedule": "Wednesday, 3:30 PM - 5:00 PM",
            "max_participants": 18,
            "participants": []
        },
        "Drama Club": {
            "description": "Learn acting techniques and perform stage productions",
            "schedule": "Thursdays, 3:30 PM - 5:30 PM",
            "max_participants": 25,
            "participants": []
        },
        "Debate Team": {
            "description": "Build public speaking skills and compete in debates",
            "schedule": "Mondays, 3:30 PM - 5:00 PM",
            "max_participants": 16,
            "participants": []
        },
        "Science Olympiad": {
            "description": "Prepare for science competitions and hands-on challenges",
            "schedule": "Fridays, 3:30 PM - 5:30 PM",
            "max_participants": 20,
            "participants": []
        }
    }

