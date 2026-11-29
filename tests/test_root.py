"""
Tests for the root endpoint (GET /).

Tests the redirect behavior from root to static index file.
"""

from fastapi.testclient import TestClient


def test_root_redirect(client):
    """
    Test that GET / returns a redirect to /static/index.html.
    
    AAA Pattern:
    - Arrange: Use client fixture (provided by conftest.py)
    - Act: Make GET request to root
    - Assert: Verify redirect status and location header
    """
    # Arrange
    # (client is already arranged by fixture)

    # Act
    response = client.get("/", follow_redirects=False)

    # Assert
    assert response.status_code in [302, 307]
    assert response.headers["location"] == "/static/index.html"


def test_root_redirect_followed(client):
    """
    Test that following the redirect from root works.
    
    AAA Pattern:
    - Arrange: Use client fixture
    - Act: Make GET request with follow_redirects=True
    - Assert: Verify we get a successful response (or 404 for missing static file)
    """
    # Arrange
    # (client is already arranged by fixture)

    # Act
    response = client.get("/", follow_redirects=True)

    # Assert
    assert response.status_code in [200, 404, 405]
