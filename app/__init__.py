import os
import logging
from flask import Flask, jsonify
from flask_cors import CORS

from .config import load_config
from .db import init_engine, remove_scoped_session
from .routes.health import bp as health_bp

def create_app(env_name: str = "production") -> Flask:
    app = Flask(__name__)

    # Config
    cfg = load_config(env_name)
    app.config.update(cfg)

    # CORS
    CORS(app, resources={r"/api/*": {"origins": app.config.get("CORS_ORIGINS", "*")}})

    # Logging (basic)
    logging.basicConfig(level=logging.INFO)

    # DB init (if DATABASE_URL is present)
    db_url = app.config.get("DATABASE_URL")
    if db_url:
        init_engine(db_url)

    # Blueprints
    app.register_blueprint(health_bp)

    # Error handlers (minimal JSON shape)
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Not found"}), 404

    @app.errorhandler(500)
    def internal_err(e):
        return jsonify({"error": "Internal server error"}), 500

    # Session cleanup per request (no-op if DB not configured)
    @app.teardown_appcontext
    def _shutdown_session(exception=None):
        remove_scoped_session()

    return app
