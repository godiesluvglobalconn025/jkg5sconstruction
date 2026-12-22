"""
WSGI config for jkg5s_project project.

Exposes ``application`` and ``app`` (for Vercel serverless Python runtime).
"""

import os
from pathlib import Path
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'jkg5s_project.settings')

application = get_wsgi_application()

# If running on Vercel without an external DATABASE_URL, initialize /tmp/db.sqlite3 on cold start
if os.environ.get('VERCEL') and not os.environ.get('DATABASE_URL'):
    tmp_db = Path('/tmp/db.sqlite3')
    if not tmp_db.exists():
        from django.core.management import call_command
        call_command('migrate', interactive=False, verbosity=0)

app = application
