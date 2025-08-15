"""Thin wrapper around the Twilio client for placing outbound calls."""
from twilio.rest import Client

from config import Config


class TwilioService:
    def __init__(self):
        self.client = Client(Config.TWILIO_ACCOUNT_SID, Config.TWILIO_AUTH_TOKEN)

    def place_call(self, to_number):
        """Start an outbound call to a candidate, pointed at our /voice webhook."""
        return self.client.calls.create(
            url=f"{Config.NGROK_URL}/voice",
            to=to_number,
            from_=Config.TWILIO_PHONE_NUMBER,
            status_callback=f"{Config.NGROK_URL}/call_status",
            status_callback_event=["completed", "failed", "busy", "no-answer"],
            status_callback_method="POST",
        )
