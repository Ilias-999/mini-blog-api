# Import pytest for testing utilities
import pytest

# Import the application factory function from your app package
from app import create_app

# ------------------
# Fixtures
# ------------------

# Define a pytest fixture that sets up a Flask app for testing
@pytest.fixture()
def app():
    # Create the Flask app instance using the factory
    # Override configuration to:
    # - Enable TESTING mode (Flask catches exceptions insted of crashing)
    # - Use an in-memory SQLite DB (fast + temporary, no external DB needed)
    return create_app({
        "TESTING": True,
        "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
    })


# Another fixture -> gives us a test client to simulate HTTP requests
@pytest.fixture()
def client(app):
    # app.test_client() returns a special client object
    # It can make requests to the app (like GET/POST) without starting a server
    return app.test_client()


# -----------------
# Actual test case
# ----------------

# Test the /health endpoint
def test_health(client):
    # Use the client fixture to make a GET request to /health
    resp = client.get("/health")

    # Check that the response status code is 200 (OK)
    assert resp.status_code == 200

    # Check that the response JSON matches exactly {""}
    assert resp.get_json() == {"status": "ok"}

