# Jawad Store (Django + Bootstrap)
## VS Code mein chalayein (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed
    python manage.py createsuperuser
    python manage.py runserver
Store: http://127.0.0.1:8000  |  Admin: http://127.0.0.1:8000/admin

## Render par live
1. Yeh folder GitHub repo mein push karein.
2. Render: New > PostgreSQL banayein aur Internal Database URL copy karein.
3. New > Web Service, repo select karein.
   - Build Command: bash build.sh
   - Start Command: gunicorn config.wsgi
4. Environment variables: DATABASE_URL, SECRET_KEY (lambi random string), ADMIN_USER, ADMIN_PASSWORD, PYTHON_VERSION=3.12.8
