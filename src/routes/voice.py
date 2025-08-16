from flask import Blueprint, request
from twilio.twiml.voice_response import VoiceResponse, Gather

from config import Config
from src.constants import QUESTIONS
from src.extensions import sheets

voice_bp = Blueprint("voice", __name__)


def ask_question(index):
    """Return Twilio response for a given question index."""
    resp = VoiceResponse()
    gather = Gather(
        input="speech", action=f"/gather?q={index}",
        method="POST", language="en-IN",
        timeout=10, speech_timeout="auto",
    )
    gather.say(QUESTIONS[index], voice="Polly.Raveena")
    resp.append(gather)
    return str(resp)


def goodbye():
    """End the call politely."""
    resp = VoiceResponse()
    resp.say("Thank you for answering all the questions. Goodbye!")
    resp.hangup()
    return str(resp)


@voice_bp.route("/voice", methods=["GET", "POST"])
def voice():
    """Start with first question."""
    return ask_question(0)


@voice_bp.route("/gather", methods=["POST"])
def gather():
    """Save answer and ask next question."""
    idx = int(request.args.get("q", 0))
    answer = request.values.get("SpeechResult", "")

    try:
        sheets.update_candidate_answer(Config.MY_PHONE_NUMBER, idx, answer)
    except Exception as e:
        print(f"Error saving to Google Sheets: {e}")

    return ask_question(idx + 1) if idx + 1 < len(QUESTIONS) else goodbye()
