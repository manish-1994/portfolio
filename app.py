import json
import os
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, session, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-secret-key")

DATA_DIR = Path("data")
PORTFOLIO_FILE = DATA_DIR / "portfolio.json"
RESUME_UPLOAD_PATH = Path("static/docs/updated_resume.pdf")
ALLOWED_UPLOAD_EXTENSIONS = {".pdf"}

DEFAULT_PORTFOLIO = {
    "name": "Manish Paramguru",
    "role": "Recruitment Coordinator | US Staffing Operations",
    "headline": "Operationally strong recruitment coordinator focused on speed, accuracy, and candidate experience.",
    "intro": (
        "Recruitment Coordinator with 3.4+ years of experience supporting US staffing "
        "workflows across VMS and ATS platforms. I coordinate recruiters, clients, "
        "vendors, and candidates to keep submissions, interviews, onboarding, and "
        "timesheet activities fully aligned and on schedule."
    ),
    "availability": "Open to Recruitment Coordination and Staffing Operations roles",
    "stats": [
        {"value": "3.4+", "label": "Years of Experience"},
        {"value": "4", "label": "VMS Platforms Managed"},
        {"value": "3-4", "label": "Vendors Managed Daily"},
    ],
    "about": (
        "Specialized in end-to-end recruitment coordination with strong process control, "
        "stakeholder communication, and platform fluency across enterprise staffing workflows."
    ),
    "highlights": [
        "Coordinate with recruiters and assigned clients for daily hiring operations",
        "Maintain real-time updates for submissions, interviews, and candidate status",
        "Track timesheets and support dispute-resolution workflows",
        "Handle pre- and post-onboarding communication with candidates",
    ],
    "tools": ["SAP Fieldglass", "Magnit", "Beeline", "Workday", "JobDiva"],
    "skills": [
        {
            "title": "Recruitment Coordination",
            "description": "End-to-end support for requisition flow, interview scheduling, and candidate communication.",
        },
        {
            "title": "VMS Administration",
            "description": "Hands-on management of SAP Fieldglass, Magnit, Beeline, and Workday workflows.",
        },
        {
            "title": "ATS and Tracking",
            "description": "JobDiva updates, candidate record quality, and hiring manager information tracking.",
        },
        {
            "title": "Vendor and Stakeholder Management",
            "description": "Consistent coordination with vendors, internal teams, and client stakeholders.",
        },
    ],
    "workflow": [
        {
            "step": "01",
            "title": "Intake and Alignment",
            "description": "Align requirements with recruiters and client teams, then prepare coordinated execution.",
        },
        {
            "step": "02",
            "title": "Submission and Tracking",
            "description": "Track submissions and status changes in real time across ATS and VMS systems.",
        },
        {
            "step": "03",
            "title": "Interview and Follow-Up",
            "description": "Schedule interviews, send reminders, and manage communication loops with candidates.",
        },
        {
            "step": "04",
            "title": "Onboarding and Timesheets",
            "description": "Support onboarding communication and monitor timesheet and issue resolution flow.",
        },
    ],
    "impact": [
        {
            "type": "Delivery",
            "title": "High-Volume Coordination",
            "description": "Sustained daily recruitment coordination across clients, recruiters, and vendor partners.",
        },
        {
            "type": "Operations",
            "title": "Timesheet and Compliance Support",
            "description": "Supported billing timesheet workflows and helped maintain process continuity.",
        },
        {
            "type": "Communication",
            "title": "Candidate Experience Management",
            "description": "Managed candidate interactions before and after onboarding for a smooth experience.",
        },
    ],
    "timeline": [
        {
            "period": "Aug 2021 - Present",
            "title": "Recruitment Coordinator, Akraya Inc. (San Francisco)",
            "description": "Recruitment coordination, VMS updates, scheduling, onboarding communication, and stakeholder follow-ups.",
        },
        {
            "period": "Mar 2021 - Jun 2021",
            "title": "US IT Recruiter, Axelon Services Corporation (New York)",
            "description": "Supported candidate sourcing for enterprise clients including AT&T, Citizens Bank, and Abbott.",
        },
        {
            "period": "May 2020",
            "title": "B.Tech, Computer Science Engineering",
            "description": "National Institute of Science and Technology, Odisha, India (GPA: 6.04).",
        },
    ],
    "languages": ["English", "Hindi", "Odia", "Telugu"],
    "contact": {
        "email": "paramguru94@gmail.com",
        "phone": "+91-8249894947",
        "location": "Brahmapur, Odisha",
        "linkedin": "#",
        "resume_url": "docs/manish_resume.pdf",
    },
}


def load_portfolio():
    if PORTFOLIO_FILE.exists():
        try:
            with PORTFOLIO_FILE.open("r", encoding="utf-8") as file_handle:
                return json.load(file_handle)
        except json.JSONDecodeError:
            pass
    return json.loads(json.dumps(DEFAULT_PORTFOLIO))


def save_portfolio(portfolio):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with PORTFOLIO_FILE.open("w", encoding="utf-8") as file_handle:
        json.dump(portfolio, file_handle, indent=2)


def allowed_upload(filename):
    extension = Path(filename).suffix.lower()
    return extension in ALLOWED_UPLOAD_EXTENSIONS


def is_admin():
    return session.get("is_admin", False)


@app.route("/")
def home():
    portfolio = load_portfolio()
    return render_template("index.html", portfolio=portfolio)


@app.route("/admin", methods=["GET", "POST"])
def admin():
    portfolio = load_portfolio()
    admin_password = os.getenv("ADMIN_PASSWORD", "admin123")

    if request.method == "POST":
        action = request.form.get("action")

        if action == "login":
            if request.form.get("password") == admin_password:
                session["is_admin"] = True
                flash("Logged in successfully.", "success")
            else:
                flash("Invalid admin password.", "error")
            return redirect(url_for("admin"))

        if not is_admin():
            flash("Login required.", "error")
            return redirect(url_for("admin"))

        if action == "save_content":
            raw_json = request.form.get("portfolio_json", "").strip()
            if not raw_json:
                flash("Portfolio JSON cannot be empty.", "error")
                return redirect(url_for("admin"))
            try:
                updated_portfolio = json.loads(raw_json)
            except json.JSONDecodeError as exc:
                flash(f"Invalid JSON: {exc}", "error")
                return redirect(url_for("admin"))

            save_portfolio(updated_portfolio)
            flash("Portfolio content updated.", "success")
            return redirect(url_for("admin"))

        if action == "upload_resume":
            file = request.files.get("resume_file")
            if not file or not file.filename:
                flash("Please choose a resume PDF file.", "error")
                return redirect(url_for("admin"))

            if not allowed_upload(file.filename):
                flash("Only PDF files are allowed.", "error")
                return redirect(url_for("admin"))

            filename = secure_filename(file.filename)
            if not filename.lower().endswith(".pdf"):
                flash("Only PDF files are allowed.", "error")
                return redirect(url_for("admin"))

            RESUME_UPLOAD_PATH.parent.mkdir(parents=True, exist_ok=True)
            file.save(RESUME_UPLOAD_PATH)

            contact = portfolio.get("contact", {})
            contact["resume_url"] = str(RESUME_UPLOAD_PATH).replace("\\", "/").replace("static/", "", 1)
            portfolio["contact"] = contact
            save_portfolio(portfolio)
            flash("Resume uploaded and linked on website.", "success")
            return redirect(url_for("admin"))

    return render_template(
        "admin.html",
        portfolio=portfolio,
        portfolio_json=json.dumps(portfolio, indent=2),
        logged_in=is_admin(),
    )


@app.route("/admin/logout", methods=["POST"])
def admin_logout():
    session.pop("is_admin", None)
    flash("Logged out.", "success")
    return redirect(url_for("admin"))


if __name__ == "__main__":
    app.run(debug=True)
