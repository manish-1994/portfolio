from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    portfolio = {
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
    return render_template("index.html", portfolio=portfolio)


if __name__ == "__main__":
    app.run(debug=True)
