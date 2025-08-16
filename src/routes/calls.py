from flask import Blueprint, request

from config import Config
from src.extensions import sheets, twilio

calls_bp = Blueprint("calls", __name__)


@calls_bp.route("/start_call", methods=["POST"])
def start_call():
    """Initiate calls to selected candidates."""
    missing = Config.validate()
    if missing:
        return f"Missing configuration: {', '.join(missing)}", 500

    phones = request.form.getlist("phones")
    if not phones:
        return "No candidates selected", 400

    for phone in phones:
        sheets.update_call_status(phone, "Pending")
        twilio.place_call(phone)

    return f"Started calls to: {', '.join(phones)}"


@calls_bp.route("/call_status", methods=["POST"])
def call_status():
    """Update call status in sheet based on Twilio's callback."""
    status_map = {
        "completed": "Completed",
        "failed": "Error",
        "busy": "Error",
        "no-answer": "Error",
    }
    phone = request.values.get("To")
    tw_status = request.values.get("CallStatus")
    sheets.update_call_status(phone, status_map.get(tw_status, "Pending"))
    return "", 204
