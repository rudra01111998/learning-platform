"""Production settings.

Set DJANGO_SECRET_KEY, DJANGO_ALLOWED_HOSTS and DATABASE_URL in the hosting
environment. Review HTTPS, cookie, backup and monitoring settings before launch.
"""
from .base import *  # noqa: F403,F401

DEBUG = False
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
