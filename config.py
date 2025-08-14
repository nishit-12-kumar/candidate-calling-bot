"""
Centralized application configuration.
All environment variables are read here, once, so nothing else in the
codebase calls os.getenv() directly.
"""
import os
from dotenv import load_dotenv

load_dotenv("candidate_calling_bot.env")


class Config:
    # Google Sheets
    GOOGLE_SHEETS_CREDENTIALS_FILE = os.getenv("GOOGLE_SHEETS_CREDENTIALS_FILE", "credentials.json")
    SPREADSHEET_ID = os.getenv("SPREADSHEET_ID")

    # Twilio
    TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
    MY_PHONE_NUMBER = os.getenv("MY_PHONE_NUMBER")

    # Ngrok / public URL
    NGROK_URL = os.getenv("NGROK_URL")

    # Flask
    FLASK_SECRET_KEY = os.getenv("FLASK_SECRET_KEY", "dev")
    FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
    FLASK_PORT = int(os.getenv("FLASK_PORT", 5000))
    RECORDINGS_PATH = os.getenv("RECORDINGS_PATH", "./recordings")

    @classmethod
    def validate(cls):
        """Return a list of missing required settings (empty list = OK)."""
        required = {
            "TWILIO_ACCOUNT_SID": cls.TWILIO_ACCOUNT_SID,
            "TWILIO_AUTH_TOKEN": cls.TWILIO_AUTH_TOKEN,
            "TWILIO_PHONE_NUMBER": cls.TWILIO_PHONE_NUMBER,
            "NGROK_URL": cls.NGROK_URL,
            "SPREADSHEET_ID": cls.SPREADSHEET_ID,
        }
        return [name for name, value in required.items() if not value]
