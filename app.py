"""Portfolio website of George Kourtis — built with Flask + Jinja2.

Run it:
    python app.py
then open http://127.0.0.1:5000
"""

from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, abort, flash, redirect, render_template, request, url_for

from data import PROJECTS, SITE, SKILL_GROUPS, TIMELINE

BASE_DIR = Path(__file__).resolve().parent
MESSAGES_FILE = BASE_DIR / "data" / "messages.json"

app = Flask(__name__)
# Only used to sign the flash-message cookie; replace if you ever deploy.
app.config["SECRET_KEY"] = "portfolio-dev-key-change-me"


@app.context_processor
def inject_globals():
    return {"site": SITE, "current_year": datetime.now().year}


@app.get("/")
def index():
    featured = [p for p in PROJECTS if p["featured"]]
    return render_template(
        "index.html",
        featured=featured,
        skill_groups=SKILL_GROUPS,
        timeline=TIMELINE,
    )


@app.get("/projects")
def projects():
    real = [p for p in PROJECTS if p["kind"] == "real"]
    course = [p for p in PROJECTS if p["kind"] == "course"]
    return render_template("projects.html", real=real, course=course)


@app.get("/projects/<slug>")
def project_detail(slug: str):
    project = next((p for p in PROJECTS if p["slug"] == slug), None)
    if project is None:
        abort(404)
    others = [p for p in PROJECTS if p["slug"] != slug and p["kind"] == project["kind"]][:3]
    return render_template("project.html", project=project, others=others)


@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        # Honeypot: hidden field that only bots fill in.
        if request.form.get("website"):
            return redirect(url_for("contact"))

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if not name or not email or not message:
            flash("Please fill in every field before sending.", "error")
        else:
            _save_message(
                {
                    "name": name,
                    "email": email,
                    "message": message,
                    "received": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                }
            )
            flash("Message received — thank you! I read everything that lands here.", "success")
            return redirect(url_for("contact"))

    return render_template("contact.html")


def _save_message(entry: dict) -> None:
    """Append a contact-form entry to data/messages.json (no external services)."""
    MESSAGES_FILE.parent.mkdir(exist_ok=True)
    messages: list[dict] = []
    if MESSAGES_FILE.exists():
        try:
            messages = json.loads(MESSAGES_FILE.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            messages = []
    messages.append(entry)
    MESSAGES_FILE.write_text(
        json.dumps(messages, indent=2, ensure_ascii=False), encoding="utf-8"
    )


@app.errorhandler(404)
def not_found(_error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
