# Camille Contemprato | Developer Portfolio

A responsive, dual-theme portfolio built with Flask and Jinja2 (Deep Navy dark mode by default with a Soft Mist-Blue light theme toggle). All content lives in one Python data file, so updating projects or experience never requires editing HTML.

**Live site:** https://camille-portfolio.onrender.com

> The site is hosted on Render's free plan. If it hasn't had visitors for a while, the first load can take 30–50 seconds while the server wakes up.

## Features

- **Single-source content:** Profile details, skills, experience, and project case studies live in `data.py`
- **Dual-theme system:** Deep Navy dark theme default with a Soft Mist-Blue light theme toggle persisted via `localStorage`
- **Interactive project showcase:** Client-side category filtering (*Web Development* vs. *Enterprise & Data*) and dynamic slug routing (`/project/<project_id>`)
- **Multi-photo project carousels:** Automatic cover thumbnails on project cards and Bootstrap 5 image carousels with captions on detail pages
- **Production hygiene:** Dedicated `404.html` and `500.html` templates, `/health` check route, and environment-based secrets

## Tech stack

| Area | Tools |
| --- | --- |
| Backend | Python, Flask, Werkzeug |
| Frontend | HTML5, Jinja2, Bootstrap 5, CSS3, Vanilla JS |
| Config | python-dotenv |
| Deployment | Gunicorn, Render, GitHub |

## Project structure

```text
portfolio/
├── main.py                  # Flask app, routes, health check, error handlers
├── data.py                  # All site content (profile, skills, projects, experience)
├── requirements.txt         # Pinned dependencies
├── .env.example             # Template for environment variables
├── static/
│   ├── css/style.css        # CSS custom properties & dual-theme layout styles
│   └── images/projects/     # Project screenshots
└── templates/
    ├── base.html            # Shared layout: navbar, theme toggle, footer
    ├── index.html           # Home page with Option 1 split hero & filterable grid
    ├── project.html         # Project detail page with multi-photo carousel
    ├── 404.html             # Not found error page
    └── 500.html             # Server error page

## Run locally

```bash
git clone https://github.com/xXxNyxXxxx/portfolio.git
cd portfolio
python -m venv .venv
source .venv/Scripts/activate      # Git Bash on Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
cp .env.example .env               # then set SECRET_KEY in .env
python main.py
```

Open http://127.0.0.1:5000. Generate a secret key with:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Set `FLASK_DEBUG=1` in your local `.env` for development. Leave it unset in production.

## Add a project

Append a dictionary to `PROJECTS` in `data.py`:

```python
{
    "id": "my-project",            # becomes /project/my-project
    "title": "My Project",
    "summary": "One line shown on the card.",
    "description": "A short paragraph for the detail page.",
    "highlights": ["What I did", "Another point"],
    "tech": ["Python", "Flask"],
    "github": None,                # or a URL
    "live": None,                  # or a URL
    "featured": True,              # show on the home page
}
```

No HTML changes are needed.

## Deployment

Deployed on Render as a web service connected to this repository:

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn main:app`
- Environment variable: `SECRET_KEY`

Pushing to `main` triggers an automatic redeploy.

## Contact

- Email: millecontemprato02@gmail.com
- LinkedIn: https://linkedin.com/in/camille-contemprato
- GitHub: https://github.com/xXxNyxXxxx