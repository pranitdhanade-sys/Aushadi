"""
WSGI config for Aushadi store.
"""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aushadi_store.settings')
application = get_wsgi_application()
