# Portfolio Flask App

A recruiter-focused personal portfolio built with Flask, Jinja templates, and organized static assets.

## Project Structure

- `app.py` - Flask app and portfolio content data
- `templates/base.html` - shared layout
- `templates/index.html` - portfolio page template
- `static/css/styles.css` - styling system and responsive design
- `static/js/script.js` - reveal animations, active nav state, and tilt interaction
- `requirements.txt` - Python dependencies

## Run Locally

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Customize

Update your profile content, project links, and contact details directly in `app.py`.

## Free Hosting

Use PythonAnywhere free hosting with the deployment guide in:

- `DEPLOY_PYTHONANYWHERE.md`
