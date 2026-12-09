# Kanhaiya CV Portfolio

A Django portfolio website for presenting a professional profile, skills, work experience, education, and selected projects. The site includes an admin area for managing portfolio content and a downloadable CV generated as a PDF.

## Requirements

- Python 3.10 or newer
- pip

Project dependencies are listed in `requirements.txt` (including Django, Pillow, WhiteNoise, and ReportLab).

## Run locally

From the project root, create and activate a virtual environment, install dependencies, initialize the database, and start Django:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

Then, on any platform:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open <http://127.0.0.1:8000/> to view the portfolio. Sign in at <http://127.0.0.1:8000/admin/> to add and edit content.

## Portfolio content

Create a `PortfolioProfile` in the admin first. The homepage uses it for the hero, contact details, about section, and section headings. Add `Highlight`, `SkillCategory`, `Experience`, and `Education` records to populate the corresponding sections. Add projects using the Projects admin; each project can include an image, description, content, technology stack, GitHub URL, and demo URL. Image and PDF uploads are limited to 10 MB.

The profile model allows one portfolio profile. The homepage also offers an uploaded PDF CV when `cv_file` is set. The **Download CV** link generates a PDF from the profile, highlights, skills, experience, projects, and education.

## Routes

| Path | Description |
| --- | --- |
| `/` | Portfolio homepage |
| `/projects/` | Project list |
| `/projects/<project_id>/` | Project details |
| `/cv/download/` | Download generated CV PDF |
| `/admin/` | Django administration |

## Files and storage

- `kanhaiya/` contains Django project settings and root URL configuration.
- `kanhaiya_app/` contains models, views, admin configuration, migrations, and static CSS.
- `templates/` contains the site templates.
- `db.sqlite3` is the local development database and is excluded from Git.
- Uploaded media is stored under `media/` locally and is excluded from Git.

For a production deployment, set these environment variables in the hosting platform (do not commit them):

- `DJANGO_DEBUG=False`
- `DJANGO_SECRET_KEY` to a newly generated, private key
- `DJANGO_ALLOWED_HOSTS` to a comma-separated list of the site's hostnames
- `DJANGO_DB_ENGINE`, `DJANGO_DB_NAME`, and, where required, `DJANGO_DB_USER`, `DJANGO_DB_PASSWORD`, `DJANGO_DB_HOST`, and `DJANGO_DB_PORT` for the production database
- `DJANGO_MEDIA_ROOT` to persistent upload storage
- `DJANGO_STATIC_ROOT` to the deployment's collected static directory

Production mode redirects HTTP to HTTPS by default and uses secure session and CSRF cookies. Set `DJANGO_SECURE_SSL_REDIRECT=False` only when HTTPS redirection is handled by a trusted proxy that Django cannot detect. HSTS applies to the current hostname; configure `DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS=True` and `DJANGO_SECURE_HSTS_PRELOAD=True` only when every affected hostname is HTTPS-only and the domain is eligible for preload. Run `python manage.py migrate` and `python manage.py collectstatic --noinput` during deployment. WhiteNoise serves the collected static files.
