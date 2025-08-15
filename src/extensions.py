"""
Shared service singletons. Instantiated once here so every blueprint uses
the same authenticated Sheets/Twilio clients instead of re-connecting
per request.
"""
from src.services.sheets_service import SheetsService
from src.services.twilio_service import TwilioService

sheets = SheetsService()
twilio = TwilioService()
