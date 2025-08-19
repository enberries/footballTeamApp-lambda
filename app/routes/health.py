import os
from flask import Blueprint, jsonify, current_app

bp = Blueprint("health", __name__)

@bp.get("/api/health")
def health():
    return jsonify({
        "status": "ok",
        "env": current_app.config.get("ENV"),
        "version": current_app.config.get("APP_VERSION"),
        "db_configured": bool(current_app.config.get("DATABASE_URL"))
    }), 200
