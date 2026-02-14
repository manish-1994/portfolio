import os
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Set secure defaults only if environment variables are not already configured.
os.environ.setdefault("FLASK_SECRET_KEY", "replace-with-a-strong-secret")
os.environ.setdefault("ADMIN_PASSWORD", "replace-with-a-strong-password")

from app import app as application

