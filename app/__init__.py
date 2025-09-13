# Import Python's built-in 'os' module -> used here to environment variables
import os

# Import Flask and helper functions from the flask library
from flask import Flask, jsonify

# Import SQLAlchemy extention (ORM) to manage database connection
from flask_sqlalchemy import SQLAlchemy

# Create a SQLAlchemy instance (we'll bind it later to the app in create_app)
db = SQLAlchemy()


# Factory function that creates and configures the Flask app
# test_config in an optional dictionnary -> lets us override configs in tests
def create_app(test_config: dict | None = None):
    # Initialize the Flask application object
    app = Flask(__name__)

    # Load default configuration values into the app
    app.config.from_mapping(
        # Database connection string:
        # - First try to read from environment variable DATABASE_URL
        # - If not set, fall back to "postgresql+psycopg://blog:blog@db:5432/blog"
        # which is the default when running the docker compose
        SQLALCHEMY_DATABASE_URI=os.getenv(
            "DATABASE_URL",
            "postgresql+psycopg://blog:blog@db:5432/blog", # docker default
        ),

        # Disable modification trackning in SQLAlchemy (saves memory)
        SQLALCHEMY_TRACK_MODIFICATAIONS=False,

        # Disable test mode by default
        TESTING=False,
    )

    # If a test_config dictionary was provided (e.g. by pytest)
    # override the default configuration with it
    if test_config:
        app.config.update(test_config)

    # Bind the SQLAlchemy instance (db) to this Flask app
    db.init_app(app)

    # Import and register the blueprint container API routes
    from .routes import bp as api_bp
    app.register_blueprint(api_bp)

    # Define a simple helthcheck endpoint
    # This one is not inside the blueprint so it is available
    # even if the blue print is always broken
    @app.get("/health")
    def health():
        # Return JSON {"status": "ok"} with HTTP status code 200
        return jsonify({"status": "ok"}), 200

    # Return the fully configured app instance
    return app
