"""
AI Time & Task Management Assistant
Main Flask Application Entry Point
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS
import os

db = SQLAlchemy()
login_manager = LoginManager()

def create_app():
    app = Flask(__name__)

    # ── Configuration ──────────────────────────────────────────────
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get(
        'DATABASE_URL', 'sqlite:///ai_task_manager.db'
    )
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # ── Extensions ─────────────────────────────────────────────────
    db.init_app(app)
    CORS(app)

    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'

    # ── Register Blueprints ────────────────────────────────────────
    from routes.auth     import auth_bp
    from routes.tasks    import tasks_bp
    from routes.ai_engine import ai_bp
    from routes.dashboard import dashboard_bp

    app.register_blueprint(auth_bp,      url_prefix='/auth')
    app.register_blueprint(tasks_bp,     url_prefix='/api/tasks')
    app.register_blueprint(ai_bp,        url_prefix='/api/ai')
    app.register_blueprint(dashboard_bp, url_prefix='/')

    # ── Create Tables ──────────────────────────────────────────────
    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
