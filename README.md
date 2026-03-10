# practical4-cc-py

A simple Flask e-commerce demo app with a product catalog, shopping cart, and checkout — ready to deploy on [Render](https://render.com).

## Project structure

```
myapp/
├── app.py            # Flask application
├── requirements.txt  # Python dependencies
├── Procfile          # Render/gunicorn start command
├── templates/
│   └── index.html    # Jinja2 template (shop + cart views)
└── static/
    └── style.css     # Responsive stylesheet
```

## Run locally

```bash
cd myapp
pip install -r requirements.txt
python app.py          # development server on http://localhost:5000
# or
gunicorn app:app       # production-style
```

## Deploy to Render

1. Push this repository to GitHub.
2. Create a new **Web Service** on Render and connect the repo.
3. Set the following in the Render dashboard:

| Setting | Value |
|---|---|
| **Root Directory** | `myapp` |
| **Build Command** | `pip install -r requirements.txt` |
| **Start Command** | `gunicorn app:app` |

4. Optionally add an environment variable `SECRET_KEY` with a long random value.
5. Click **Deploy** — Render will install dependencies and start the app.