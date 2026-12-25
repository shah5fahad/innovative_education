# Innovative Education — Flask Website

A responsive multi-page education website based on the supplied design references.

## Technology
- Python 3.10+
- Flask
- Jinja2 templates
- HTML5, CSS3, JavaScript and jQuery

## Pages
- `/` — Home
- `/programmes` — Programmes
- `/subjects` — Subjects with category filters
- `/tutors` — Our tutors
- `/ai-learning` — AI learning platform
- `/about` — About
- `/contact` — Consultation enquiry form

## Run locally

### 1. Create and activate a virtual environment

Windows PowerShell:
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Windows CMD:
```bat
python -m venv venv
venv\Scripts\activate
```

Linux / macOS:
```bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Start Flask
```bash
python run.py
```

Open http://127.0.0.1:5000

## Contact form
The contact form validates required fields and prints the submitted enquiry to the Flask console. Connect it to an email provider, database, or CRM before production deployment.

## Project structure
```text
innovative_education_flask/
├── app/
│   ├── __init__.py
│   ├── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   └── pages/
│   └── static/
│       ├── css/style.css
│       ├── js/main.js
│       └── images/hero-learning.webp
├── config.py
├── requirements.txt
└── run.py
```

## Production notes
- Set a strong `SECRET_KEY` environment variable.
- Disable Flask debug mode.
- Add CSRF protection (for example, Flask-WTF) to public forms.
- Persist consultation enquiries in a database and/or send notification emails.
- Replace placeholder tutor initials with approved tutor photographs.
- Update contact details, social links and business information before launch.
