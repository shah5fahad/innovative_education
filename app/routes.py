from flask import Blueprint, render_template, request, flash, redirect, url_for

main = Blueprint("main", __name__)

PROGRAMMES = [
    {
        "eyebrow": "MYP · GRADES 1–5",
        "title": "MYP (Grades 1–5)",
        "description": "Build strong foundations, develop critical thinking and explore interdisciplinary learning.",
        "tag": "Foundation"
    },
    {
        "eyebrow": "IBDP · YEAR 1–2",
        "title": "IBDP (Year 1–2)",
        "description": "Expert support for Higher Level and Standard Level subjects with a focus on confidence and exam readiness.",
        "tag": "Advanced"
    },
]

SUBJECTS = [
    ("⚛", "Physics", "MYP & IBDP", "Sciences"),
    ("♧", "Chemistry", "MYP & IBDP", "Sciences"),
    ("❧", "Biology", "MYP & IBDP", "Sciences"),
    ("▥", "Business Management", "IBDP", "Business"),
    ("♧", "Psychology", "IBDP", "Humanities"),
    ("⬡", "Design Technology", "MYP & IBDP", "Arts & Design"),
    ("◎", "ESS", "IBDP", "Sciences"),
    ("文", "English", "MYP & IBDP", "Languages"),
    ("＋", "Mathematics", "MYP & IBDP", "Sciences"),
]

TUTORS = [
    {"name": "Pratyush Gupta", "role": "Founder & CEO", "subjects": "Physics · Chemistry · Biology", "initials": "PG"},
    {"name": "Ishika Manchanda", "role": "Co-Founder & Chief Academic Strategist", "subjects": "Economics · Individuals & Societies", "initials": "IM"},
    {"name": "Naina", "role": "IB Educator", "subjects": "Biology · Psychology", "initials": "N"},
]

@main.route("/")
def home():
    return render_template("pages/home.html", subjects=SUBJECTS[:8])

@main.route("/programmes")
def programmes():
    return render_template("pages/programmes.html", programmes=PROGRAMMES)

@main.route("/subjects")
def subjects():
    return render_template("pages/subjects.html", subjects=SUBJECTS)

@main.route("/tutors")
def tutors():
    return render_template("pages/tutors.html", tutors=TUTORS)

@main.route("/ai-learning")
def ai_learning():
    return render_template("pages/ai_learning.html")

@main.route("/about")
def about():
    return render_template("pages/about.html")

@main.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        phone = request.form.get("phone", "").strip()
        grade = request.form.get("grade", "").strip()
        curriculum = request.form.get("curriculum", "").strip()
        subject = request.form.get("subject", "").strip()
        schedule = request.form.get("schedule", "").strip()

        if not name or not email or not phone:
            flash("Please complete your name, email and WhatsApp number.", "error")
        else:
            # Replace this with email/CRM integration when deploying.
            print("Consultation request:", {
                "name": name, "email": email, "phone": phone,
                "grade": grade, "curriculum": curriculum,
                "subject": subject, "schedule": schedule
            })
            flash("Thank you! Your consultation request has been received.", "success")
            return redirect(url_for("main.contact"))

    return render_template("pages/contact.html")
