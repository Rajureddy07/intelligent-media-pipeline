from flask import Flask

from config import Config
from database.db import db
from database.models import Image, AnalysisResult
from routes.upload import upload_bp
from routes.status import status_bp
from routes.result import result_bp


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)

    # Load configuration
    app.config.from_object(Config)

    # Initialize database
    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(upload_bp, url_prefix="/api")
    app.register_blueprint(status_bp, url_prefix="/api")
    app.register_blueprint(result_bp, url_prefix="/api")


    # Create database tables
    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return {
            "project": "Intelligent Media Processing Pipeline",
            "status": "Running",
            "version": "1.0.0"
        }

    return app


# Create the application
app = create_app()


if __name__ == "__main__":
    app.run(debug=True)