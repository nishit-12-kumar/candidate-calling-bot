from flask import Blueprint, render_template

from src.extensions import sheets

dashboard_bp = Blueprint("dashboard", __name__)


@dashboard_bp.route("/", methods=["GET"])
def home():
    """Show candidate list."""
    return render_template("candidates.html", candidates=sheets.get_all_candidates())
