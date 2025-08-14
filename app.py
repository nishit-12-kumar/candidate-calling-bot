"""
Entry point. Run with: python app.py
"""
from config import Config
from src.app_factory import create_app

app = create_app()

if __name__ == "__main__":
    app.run(host=Config.FLASK_HOST, port=Config.FLASK_PORT, debug=True)
