# Deploy On PythonAnywhere (Free)

This project is ready to run as a Flask web app on PythonAnywhere.

## 1. Create account and open Bash console

Sign in at PythonAnywhere, then open `Consoles` -> `Bash`.

## 2. Clone and install

Run these commands (replace `<username>` with your PythonAnywhere username):

```bash
mkvirtualenv --python=/usr/bin/python3.13 portfolioenv
workon portfolioenv
git clone https://github.com/manish-1994/portfolio.git
cd portfolio
pip install -r requirements.txt
```

## 3. Create web app

1. Go to `Web` -> `Add a new web app`.
2. Choose `Manual configuration`.
3. Choose Python `3.13` (or the latest available).

## 4. Configure virtualenv and static files

In the web app settings:

- Virtualenv path:
  `/home/<username>/.virtualenvs/portfolioenv`
- Static files mapping:
  - URL: `/static/`
  - Directory: `/home/<username>/portfolio/static/`

## 5. Configure WSGI file

Open your PythonAnywhere WSGI file and replace its contents with:

```python
import os
import sys
from pathlib import Path

PROJECT_ROOT = Path("/home/<username>/portfolio")
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

os.environ["FLASK_SECRET_KEY"] = "use-a-long-random-secret"
os.environ["ADMIN_PASSWORD"] = "use-a-strong-admin-password"

from app import app as application
```

## 6. Reload app

Click `Reload` in the Web tab.

Your site will be live at:

`https://<username>.pythonanywhere.com/`

## Notes

- Your admin content changes and resume uploads will persist on PythonAnywhere storage.
- If you change code later:
  - `cd ~/portfolio && git pull`
  - `workon portfolioenv && pip install -r requirements.txt` (if dependencies changed)
  - Reload the web app.
