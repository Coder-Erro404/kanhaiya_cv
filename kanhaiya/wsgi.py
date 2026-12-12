"""
WSGI config for kanhaiya project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/1.11/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kanhaiya.settings')
os.environ.setdefault('DJANGO_DEBUG', 'False')
os.environ.setdefault(
    'DJANGO_ALLOWED_HOSTS',
    'kanhaiya.pythonanywhere.com',
)
os.environ.setdefault(
    'DJANGO_CSRF_TRUSTED_ORIGINS',
    'https://kanhaiya.pythonanywhere.com',
)
os.environ.setdefault(
    'DJANGO_STATIC_ROOT',
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'staticfiles'),
)
os.environ.setdefault(
    'DJANGO_MEDIA_ROOT',
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'media'),
)

application = get_wsgi_application()

app = application
