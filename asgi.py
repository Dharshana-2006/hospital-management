"""ASGI config for hms_project (not required for this project, kept for completeness)."""
import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hms_project.settings')
application = get_asgi_application()
