from flask import Flask

from config import Config


def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.secret_key = Config.FLASK_SECRET_KEY

    from src.routes.dashboard import dashboard_bp
    from src.routes.calls import calls_bp
    from src.routes.voice import voice_bp

    app.register_blueprint(dashboard_bp)
    app.register_blueprint(calls_bp)
    app.register_blueprint(voice_bp)

    return app
