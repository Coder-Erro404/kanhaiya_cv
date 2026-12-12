"""
WSGI config for kanhaiya project.

It exposes the WSGI callable as a module-level variable named ``application``.
"""

import os
import sys


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kanhaiya.settings')
os.environ.setdefault('DJANGO_DEBUG', 'False')
os.environ.setdefault('DJANGO_ALLOWED_HOSTS', 'kanhaiya.pythonanywhere.com')
os.environ.setdefault(
    'DJANGO_CSRF_TRUSTED_ORIGINS',
    'https://kanhaiya.pythonanywhere.com',
)
os.environ.setdefault('DJANGO_STATIC_ROOT', os.path.join(PROJECT_ROOT, 'staticfiles'))
os.environ.setdefault('DJANGO_MEDIA_ROOT', os.path.join(PROJECT_ROOT, 'media'))

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
