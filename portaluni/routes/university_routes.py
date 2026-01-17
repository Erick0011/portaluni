from flask import Blueprint, render_template
from portaluni.models import University

university_bp = Blueprint("university", __name__, url_prefix="/university")


@university_bp.route("/<int:id>")
def university_detail(id):
    university = University.query.get_or_404(id)
    return render_template("university.html", university=university)
