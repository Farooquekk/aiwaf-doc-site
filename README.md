# AIWAF Website

The official website for AIWAF, an open-source AI-based web application firewall. It includes documentation, release notes, a blog, and community pages for the project.

**Demo recording:** [Watch on Google Drive](https://drive.google.com/file/d/1eRFaDX1HtC3eHkrl3f6spcKf41rX_Ejz/view?usp=drive_link)

## About

AIWAF inspects incoming HTTP traffic with a hybrid machine learning pipeline and blocks malicious requests before they reach your application. This repository is the project website.

## What's on the site

- Home page with the attack types AIWAF blocks and its 12-layer defense pipeline
- Versions page comparing v1 (Python middleware), v2 (Docker reverse proxy) and the planned v3
- Documentation: quickstart, Docker deployment (v2), Flask and FastAPI guides (v1), configuration reference and attack coverage
- Blog with Markdown posts and tag filtering
- Sign up and sign in with email verification and GitHub login
- Profile page for signed-in users
- Waitlist and contact forms
- Light and dark theme, responsive down to phone width

## Tech stack

| Area | Tools |
| --- | --- |
| Backend | Python 3.12, Django 6.0, django-allauth, python-decouple, mistune |
| Database | SQLite (development), PostgreSQL (production) |
| Frontend | HTML, CSS, vanilla JavaScript, Alpine.js, GSAP with ScrollTrigger |
| Fonts | Inter, JetBrains Mono |
| Serving | Gunicorn, Nginx, WhiteNoise |
| Email | Gmail SMTP |
| Testing | Playwright |

## Getting started

You need Python 3.12 or newer and Git.

```bash
git clone https://github.com/Farooquekk/aiwaf-doc-site.git
cd ai_based_waf_site

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS and Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py seed_blog     # optional, adds two sample posts
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000.

In development, emails are printed in the terminal instead of being sent. That includes the verification link you get after signing up, so copy it from there.

## Configuration

Production reads its settings from a `.env` file in the project root.

| Variable | Description |
| --- | --- |
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Keep this `False` in production |
| `ALLOWED_HOSTS` | Comma separated list of hostnames |
| `CSRF_TRUSTED_ORIGINS` | Full origins, for example `https://example.com` |
| `DATABASE_URL` | PostgreSQL connection string |
| `EMAIL_HOST_USER` | Gmail address used to send mail |
| `EMAIL_HOST_PASSWORD` | Gmail app password |
| `GITHUB_CLIENT_ID` | GitHub OAuth app client ID |
| `GITHUB_CLIENT_SECRET` | GitHub OAuth app client secret |

Set `DJANGO_SETTINGS_MODULE=config.settings.production` when running under Gunicorn.

## Project structure

```
ai_based_waf_site/
├── apps/
│   ├── core/        home, demo, roadmap, community
│   ├── docs/        documentation pages
│   ├── versions/    release listing and comparison
│   ├── blog/        posts and tags
│   └── accounts/    profile, waitlist, contact messages
├── config/
│   └── settings/    base, development, production
├── static/          CSS and JavaScript
├── templates/
├── manage.py
└── requirements.txt
```

## Deployment

The site runs behind Gunicorn and Nginx with PostgreSQL. Run `python manage.py collectstatic` before starting it, and use the production settings module.

## Author

Farooque Sajjad, Software Engineering, Mehran University of Engineering and Technology, Jamshoro.

## License

MIT
