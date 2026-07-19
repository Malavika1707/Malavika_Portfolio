"""
WSGI file for PythonAnywhere deployment.

On PythonAnywhere:
1. Open the "Web" tab.
2. Click the WSGI configuration file link (looks like /var/www/malavikakv_pythonanywhere_com_wsgi.py).
3. Delete everything in that file and paste the contents of THIS file.
4. Save it. Then click "Reload" on the Web tab.

This file is NOT used when running locally. It only exists as a copy-paste
template for the PythonAnywhere WSGI config.
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# Adjust this if your PythonAnywhere username is different.
PROJECT_ROOT = '/home/malavikakv/MPortfolio'

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

load_dotenv(Path(PROJECT_ROOT) / '.env')

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')

from django.core.wsgi import get_wsgi_application  # noqa: E402

application = get_wsgi_application()
